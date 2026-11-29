"""Build and route a KiCad 9 board from a schematic, from Python (runs inside the
KiCad chroot: kpython ...). Steps:

  1. read the netlist that kicad-cli exports from the schematic
  2. load each footprint from the libraries, set reference, value, fields and
     the link to its schematic symbol (so DRC's schematic-parity check works)
  3. place the footprints where the caller says, draw the board outline
  4. route with Freerouting (Specctra DSN out, session in)
  5. add ground pours and fill them
  6. save; DRC is run afterwards with kicad-cli

Nothing here decides a layout: positions come from the caller. The router is the
only automatic step, and DRC judges its result.
"""
from __future__ import annotations

import math
import os
import subprocess

import pcbnew

from .sexp import find, find_all, load

SHARE = "/usr/share/kicad/footprints"
PCB_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PROJECT_LIBS = {"panhalo_p1": os.path.join(PCB_ROOT, "lib", "panhalo_p1.pretty")}
FREEROUTING = ["/usr/bin/java", "-Djava.awt.headless=true", "-jar", "/opt/freerouting/freerouting-executable.jar",
               "--gui.enabled=false", "--api_server.enabled=false", "--mcp_server.enabled=false",
               "--profile.allow_telemetry=false", "--usage_and_diagnostic_data.disable_analytics=true"]


def mm(v):
    return pcbnew.FromMM(float(v))


def pt(x, y):
    return pcbnew.VECTOR2I(mm(x), mm(y))


def read_netlist(path):
    """Components and nets from a kicadsexpr netlist (kicad-cli sch export netlist)."""
    n = load(path)
    comps = {}
    for c in find_all(find(n, "components"), "comp"):
        ref = str(find(c, "ref")[1])
        fields = {}
        fs = find(c, "fields")
        if fs:
            for f in find_all(fs, "field"):
                name = str(find(f, "name")[1]) if find(f, "name") else str(f[1])
                fields[name] = str(f[-1]) if not isinstance(f[-1], list) else ""
        sheet = find(c, "sheetpath")
        tst = find(c, "tstamps")
        comps[ref] = dict(ref=ref, value=str(find(c, "value")[1]),
                          footprint=str(find(c, "footprint")[1]) if find(c, "footprint") else "",
                          fields=fields,
                          sheet_tstamps=str(find(sheet, "tstamps")[1]) if sheet else "/",
                          uuid=str(tst[1]) if tst else "")
        props = {str(find(p, "name")[1]): str(find(p, "value")[1]) for p in find_all(c, "property")
                 if find(p, "value") is not None}
        comps[ref]["props"] = props
    nets = {}
    for net in find_all(find(n, "nets"), "net"):
        name = str(find(net, "name")[1])
        nets[name] = [(str(find(x, "ref")[1]), str(find(x, "pin")[1])) for x in find_all(net, "node")]
    return comps, nets


def load_footprint(lib_id):
    nick, name = lib_id.split(":", 1)
    path = PROJECT_LIBS.get(nick, os.path.join(SHARE, nick + ".pretty"))
    fp = pcbnew.FootprintLoad(path, name)
    if fp is None:
        raise RuntimeError(f"footprint {lib_id} not found in {path}")
    fp.SetFPID(pcbnew.LIB_ID(nick, name))
    return fp


class BoardBuilder:
    def __init__(self, pcb_path, sch_file, title="", rev="", date="", company="", thickness=1.6, layers=2):
        self.pcb_path = pcb_path
        if os.path.exists(pcb_path):
            os.remove(pcb_path)          # always rebuilt from the schematic and the placement
        self.board = pcbnew.NewBoard(pcb_path)
        self.board.SetCopperLayerCount(layers)
        self.sch_file = sch_file
        tb = self.board.GetTitleBlock()
        tb.SetTitle(title)
        tb.SetRevision(rev)
        tb.SetDate(date)
        tb.SetCompany(company)
        ds = self.board.GetDesignSettings()
        ds.SetBoardThickness(mm(thickness))
        self.fps = {}
        self.nets = {}

    # ---- parts and nets ------------------------------------------------
    def load_netlist(self, netlist_path, extra_fields=("LCSC", "MPN", "Manufacturer", "JLC_Tier", "LCSC_Status",
                                                         "JLC_Rotation")):
        comps, nets = read_netlist(netlist_path)
        for name in nets:
            ni = pcbnew.NETINFO_ITEM(self.board, name)
            self.board.Add(ni)
            self.nets[name] = ni
        for ref, c in sorted(comps.items()):
            fp = load_footprint(c["footprint"])
            fp.SetReference(ref)
            fp.SetValue(c["value"])
            path = c["sheet_tstamps"].rstrip("/") + "/" + c["uuid"]
            fp.SetPath(pcbnew.KIID_PATH(path))
            fp.SetSheetname("/")
            fp.SetSheetfile(self.sch_file)
            for k in extra_fields:
                v = c["fields"].get(k) or c["props"].get(k)
                if v:
                    fp.SetField(k, v)
                    fld = fp.GetFieldByName(k)
                    if fld:
                        fld.SetVisible(False)
                        fld.SetLayer(pcbnew.F_Fab)
            self.board.Add(fp)
            self.fps[ref] = fp
        for name, nodes in nets.items():
            for ref, pin in nodes:
                pads = [p for p in self.fps[ref].Pads() if p.GetNumber() == pin]
                if not pads:
                    raise RuntimeError(f"{ref} has no pad {pin} (net {name})")
                for p in pads:
                    p.SetNet(self.nets[name])
        return comps, nets

    def place(self, ref, x, y, rot=0.0, side="F"):
        fp = self.fps[ref]
        fp.SetPosition(pt(x, y))
        fp.SetOrientationDegrees(rot)
        if side == "B":
            fp.Flip(fp.GetPosition(), pcbnew.FLIP_DIRECTION_TOP_BOTTOM)

    def courtyard_report(self):
        """(ref, xmin, ymin, xmax, ymax) of each courtyard, and overlapping pairs."""
        boxes = {}
        for ref, fp in self.fps.items():
            cy = fp.GetCourtyard(pcbnew.F_CrtYd if fp.GetLayer() == pcbnew.F_Cu else pcbnew.B_CrtYd)
            if cy.OutlineCount() == 0:
                continue
            b = cy.BBox()
            boxes[ref] = (pcbnew.ToMM(b.GetLeft()), pcbnew.ToMM(b.GetTop()), pcbnew.ToMM(b.GetRight()), pcbnew.ToMM(b.GetBottom()))
        clash = []
        refs = sorted(boxes)
        for i, a in enumerate(refs):
            for b in refs[i + 1:]:
                A, B = boxes[a], boxes[b]
                if A[0] < B[2] and B[0] < A[2] and A[1] < B[3] and B[1] < A[3]:
                    clash.append((a, b))
        return boxes, clash

    # ---- outline, text, pours -----------------------------------------
    def outline_rect(self, x0, y0, x1, y1, r=1.0, width=0.1):
        """Rectangular outline on Edge.Cuts with corner radius r (mm)."""
        b = self.board

        def seg(a, c):
            s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_SEGMENT)
            s.SetStart(pt(*a)); s.SetEnd(pt(*c)); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(width))
            b.Add(s)

        def arc(cx, cy, start, mid, end):
            s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_ARC)
            s.SetArcGeometry(pt(*start), pt(*mid), pt(*end)); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(width))
            b.Add(s)

        k = r * (1 - math.cos(math.pi / 4))
        seg((x0 + r, y0), (x1 - r, y0)); seg((x1, y0 + r), (x1, y1 - r))
        seg((x1 - r, y1), (x0 + r, y1)); seg((x0, y1 - r), (x0, y0 + r))
        if r > 0:
            arc(0, 0, (x1 - r, y0), (x1 - k, y0 + k), (x1, y0 + r))
            arc(0, 0, (x1, y1 - r), (x1 - k, y1 - k), (x1 - r, y1))
            arc(0, 0, (x0 + r, y1), (x0 + k, y1 - k), (x0, y1 - r))
            arc(0, 0, (x0, y0 + r), (x0 + k, y0 + k), (x0 + r, y0))
        self.outline = (x0, y0, x1, y1)
        # Drill/place origin at the bottom-left corner: the fabrication script writes Gerbers,
        # drill files and the placement file all from this one origin, so they line up whatever
        # way the board house aligns them, and every coordinate in them is positive.
        self.board.GetDesignSettings().SetAuxOrigin(pt(x0, y1))

    def text(self, s, x, y, layer=pcbnew.F_SilkS, size=1.0, thick=0.15, rot=0):
        t = pcbnew.PCB_TEXT(self.board)
        t.SetText(s); t.SetPosition(pt(x, y)); t.SetLayer(layer)
        t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size))); t.SetTextThickness(mm(thick))
        t.SetTextAngleDegrees(rot)
        if layer in (pcbnew.B_SilkS, pcbnew.B_Cu):
            t.SetMirrored(True)
        self.board.Add(t)

    def pour(self, net, layer, inset=0.0, clearance=0.3, min_width=0.25, priority=0):
        x0, y0, x1, y1 = self.outline
        z = pcbnew.ZONE(self.board)
        z.SetLayer(layer)
        z.SetNet(self.nets[net])
        z.SetLocalClearance(mm(clearance))
        z.SetMinThickness(mm(min_width))
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
        z.SetThermalReliefGap(mm(0.4))
        z.SetThermalReliefSpokeWidth(mm(0.4))
        z.SetAssignedPriority(priority)
        ol = z.Outline()
        ol.NewOutline()
        for (x, y) in ((x0 + inset, y0 + inset), (x1 - inset, y0 + inset), (x1 - inset, y1 - inset), (x0 + inset, y1 - inset)):
            ol.Append(mm(x), mm(y))
        self.board.Add(z)
        return z

    def fill_zones(self):
        """Save, reload and fill. A board made with NewBoard() has no DRC engine, so the
        filler would ignore the custom rules (hole clearance, for one). LoadBoard()
        initialises the engine from <name>.kicad_dru; filling after it obeys the rules."""
        self.save()
        self.board = pcbnew.LoadBoard(self.pcb_path)
        filler = pcbnew.ZONE_FILLER(self.board)
        filler.Fill(self.board.Zones())
        self.fps = {fp.GetReference(): fp for fp in self.board.GetFootprints()}
        self.nets = {n: self.board.FindNet(n) for n in self.nets}

    def solid_zone_connection(self, ref, pad_number):
        """Connect one footprint's pads of this number to pours without thermal spokes
        (shield and heat-sink pads that have no room for two spokes)."""
        for p in self.fps[ref].Pads():
            if p.GetNumber() == pad_number:
                p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)

    def move_ref(self, ref, dx, dy, rot=None):
        """Move a footprint's reference text by (dx, dy) mm from where the library put it."""
        t = self.fps[ref].Reference()
        p = t.GetPosition()
        t.SetPosition(pcbnew.VECTOR2I(p.x + mm(dx), p.y + mm(dy)))
        if rot is not None:
            t.SetTextAngleDegrees(rot)

    def stitch_vias(self, net, points, size=0.6, drill=0.3):
        for (x, y) in points:
            v = pcbnew.PCB_VIA(self.board)
            v.SetPosition(pt(x, y)); v.SetWidth(mm(size)); v.SetDrill(mm(drill))
            v.SetViaType(pcbnew.VIATYPE_THROUGH); v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
            v.SetNet(self.nets[net])
            self.board.Add(v)

    # ---- routing -------------------------------------------------------
    def autoroute(self, workdir, passes=30, threads=1, log=None):
        """Route every unrouted connection with Freerouting. Returns the router log text."""
        os.makedirs(workdir, exist_ok=True)
        dsn = os.path.join(workdir, "board.dsn")
        ses = os.path.join(workdir, "board.ses")
        if os.path.exists(ses):
            os.remove(ses)
        if not pcbnew.ExportSpecctraDSN(self.board, dsn):
            raise RuntimeError("Specctra DSN export failed")
        env = {k: v for k, v in os.environ.items() if k.lower() != "https_proxy"}
        cmd = FREEROUTING + ["-de", dsn, "-do", ses, "-mp", str(passes), "-mt", str(threads)]
        r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=1800)
        text = r.stdout + r.stderr
        if log:
            with open(log, "w") as f:
                f.write(" ".join(cmd) + "\n\n" + text)
        if r.returncode != 0 or not os.path.exists(ses):
            raise RuntimeError("Freerouting failed:\n" + text[-3000:])
        if not pcbnew.ImportSpecctraSES(self.board, ses):
            raise RuntimeError("Specctra session import failed")
        return text

    def unrouted(self):
        self.board.BuildConnectivity()
        return self.board.GetConnectivity().GetUnconnectedCount(False)

    def save(self):
        pcbnew.SaveBoard(self.pcb_path, self.board)
