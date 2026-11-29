"""Write KiCad 9 schematics (.kicad_sch) from Python, using the installed symbol
libraries. Plain Python 3; KiCad itself is not needed to write the file, only to
check it (kicad-cli sch erc).

How connections are made: every pin that is used gets a short wire stub pointing
away from the symbol body and, at the stub's end, either a net label or a power
symbol (GND, +3V3, VBUS, PWR_FLAG ...). Pins that are left open get a no-connect
flag. ERC then sees exactly the connectivity the script describes, and the
schematic is still readable by a person.

Coordinates: millimetres, schematic Y grows downwards, everything on the 1.27 mm
connection grid.
"""
from __future__ import annotations

import os
import uuid as _uuid

from .sexp import Q, dumps, find, find_all, load

GRID = 1.27
KICAD_SHARE = os.environ.get("KICAD_SHARE", "/usr/share/kicad")


def new_uuid() -> str:
    return str(_uuid.uuid4())


def snap(v: float) -> float:
    return round(round(v / GRID) * GRID, 4)


def _font(size=1.27, hide=False, justify=None):
    eff = ["effects", ["font", ["size", size, size]]]
    if justify:
        eff.append(["justify"] + justify.split())
    if hide:
        eff.append(["hide", "yes"])
    return eff


class SymbolLibs:
    """Loads .kicad_sym files by nickname and returns flattened symbols."""

    def __init__(self, extra_dirs: dict[str, str] | None = None):
        self.paths = {}
        sym_dir = os.path.join(KICAD_SHARE, "symbols")
        if os.path.isdir(sym_dir):
            for f in os.listdir(sym_dir):
                if f.endswith(".kicad_sym"):
                    self.paths[f[:-10]] = os.path.join(sym_dir, f)
        for nick, path in (extra_dirs or {}).items():
            self.paths[nick] = path
        self._cache = {}

    def _lib(self, nick):
        if nick not in self._cache:
            tree = load(self.paths[nick])
            self._cache[nick] = {str(s[1]): s for s in find_all(tree, "symbol")}
        return self._cache[nick]

    def flattened(self, lib_id: str):
        """Return the symbol as KiCad embeds it in a schematic's lib_symbols:
        named "Lib:Name", derived symbols merged into their parent."""
        nick, name = lib_id.split(":", 1)
        lib = self._lib(nick)
        sym = lib[name]
        ext = find(sym, "extends")
        if ext is None:
            body = [x for x in sym]
            parent_name = name
        else:
            parent = self.flattened(nick + ":" + str(ext[1]))
            parent_name = str(ext[1])
            # child fields replace the parent's; everything else comes from the parent
            child_props = {str(p[1]): p for p in find_all(sym, "property")}
            body = []
            for x in parent:
                if isinstance(x, list) and x and x[0] == "property":
                    key = str(x[1])
                    body.append(child_props.pop(key, x))
                else:
                    body.append(x)
            # child-only fields go after the parent's fields
            last_prop = max(i for i, x in enumerate(body) if isinstance(x, list) and x and x[0] == "property")
            for p in child_props.values():
                last_prop += 1
                body.insert(last_prop, p)
        out = ["symbol", Q(lib_id)]
        for x in body[2:]:
            if isinstance(x, list) and x and x[0] == "symbol":
                sub = str(x[1])
                base = parent_name.split(":")[-1]
                suffix = sub[len(base):] if sub.startswith(base) else sub[sub.rfind("_", 0, sub.rfind("_")):]
                x = ["symbol", Q(name + suffix)] + x[2:]
            out.append(x)
        return out

    @staticmethod
    def pins(flat_sym, unit=1, body_style=1):
        """Pins of one unit: number, name, type, connection point (symbol coords, Y up),
        angle (direction from the connection point to the body) and hidden flag."""
        res = []
        for sub in find_all(flat_sym, "symbol"):
            parts = str(sub[1]).rsplit("_", 2)
            u, b = int(parts[-2]), int(parts[-1])
            if u not in (0, unit) or b not in (0, body_style):
                continue
            for p in find_all(sub, "pin"):
                at = find(p, "at")
                nm = find(p, "name")
                num = find(p, "number")
                hidden = any(isinstance(x, list) and x[:2] == ["hide", "yes"] for x in p) or "hide" in p
                res.append(dict(number=str(num[1]), name=str(nm[1]), type=str(p[1]),
                                x=float(at[1]), y=float(at[2]), angle=int(float(at[3])) % 360,
                                hidden=hidden))
        return res

    @staticmethod
    def is_power(flat_sym):
        return find(flat_sym, "power") is not None


class Placed:
    def __init__(self, sch, lib_id, ref, at, rot, unit, flat):
        self.sch, self.lib_id, self.ref, self.at, self.rot, self.unit = sch, lib_id, ref, at, rot, unit
        self.flat = flat
        self.pins = SymbolLibs.pins(flat, unit)
        self.uuid = new_uuid()
        self.used = set()

    def pin(self, number):
        for p in self.pins:
            if p["number"] == str(number):
                return p
        raise KeyError(f"{self.ref}: no pin {number} (has {[p['number'] for p in self.pins]})")

    def pin_xy(self, number):
        """Connection point in schematic coordinates."""
        p = self.pin(number)
        x, y = p["x"], p["y"]
        r = self.rot % 360
        # rotate in symbol space (Y up), counter-clockwise, then flip Y for the sheet
        if r == 90:
            x, y = -y, x
        elif r == 180:
            x, y = -x, -y
        elif r == 270:
            x, y = y, -x
        return (round(self.at[0] + x, 4), round(self.at[1] - y, 4))

    def pin_out_dir(self, number):
        """Unit vector (sheet coords) pointing away from the body at this pin."""
        a = (self.pin(number)["angle"] + self.rot) % 360
        # A pin's angle points from its connection point towards the body (symbol
        # coords, Y up): 0 = body to the right, 90 = body above, 180 = left, 270 = below.
        # "Away from the body" is the opposite direction.
        dx, dy = {0: (-1, 0), 90: (0, -1), 180: (1, 0), 270: (0, 1)}[a]   # Y up
        return (dx, -dy)                                                # sheet, Y down

    def same_point_pins(self, number):
        xy = self.pin_xy(number)
        return [p["number"] for p in self.pins if self.pin_xy(p["number"]) == xy]


class Schematic:
    def __init__(self, project: str, title: str, rev: str = "A", date: str = "", company: str = "",
                 comments=(), paper: str = "A4", libs: SymbolLibs | None = None):
        self.project, self.title, self.rev, self.date, self.company = project, title, rev, date, company
        self.comments = list(comments)
        self.paper = paper
        self.libs = libs or SymbolLibs()
        self.uuid = new_uuid()
        self.lib_symbols = {}
        self.symbols: list[Placed] = []
        self.items = []          # wires, labels, no-connects, text
        self._pwr = 0
        self.nets = {}           # net -> list of (ref, pin)

    # ---- placing -------------------------------------------------------
    def add(self, lib_id, ref, value, at, footprint="", rot=0, unit=1, fields=None,
            in_bom=True, on_board=True, dnp=False, datasheet=None, description=None):
        flat = self.libs.flattened(lib_id)
        self.lib_symbols.setdefault(lib_id, flat)
        at = (snap(at[0]), snap(at[1]))
        s = Placed(self, lib_id, ref, at, rot, unit, flat)
        s.value = value
        s.footprint = footprint or self._prop(flat, "Footprint")
        s.datasheet = datasheet if datasheet is not None else (self._prop(flat, "Datasheet") or "~")
        s.description = description if description is not None else self._prop(flat, "Description")
        s.fields = dict(fields or {})
        s.in_bom, s.on_board, s.dnp = in_bom, on_board, dnp
        lib_in_bom = find(flat, "in_bom")
        if lib_in_bom is not None and str(lib_in_bom[1]) == "no":
            s.in_bom = False
        self.symbols.append(s)
        return s

    @staticmethod
    def _prop(flat, key):
        for p in find_all(flat, "property"):
            if str(p[1]) == key:
                return str(p[2])
        return ""

    def _power(self, lib_id, xy, rot):
        flat = self.libs.flattened(lib_id)
        self.lib_symbols.setdefault(lib_id, flat)
        self._pwr += 1
        ref = ("#FLG" if lib_id.endswith("PWR_FLAG") else "#PWR") + f"{self._pwr:02d}"
        s = Placed(self, lib_id, ref, xy, rot, 1, flat)
        s.value = self._prop(flat, "Value")
        s.footprint, s.datasheet, s.description = "", "~", self._prop(flat, "Description")
        s.fields, s.in_bom, s.on_board, s.dnp = {}, False, True, False
        s.power = True
        # move the symbol so its single pin lands exactly on xy
        px, py = s.pin_xy(s.pins[0]["number"])
        s.at = (round(s.at[0] + xy[0] - px, 4), round(s.at[1] + xy[1] - py, 4))
        assert s.pin_xy(s.pins[0]["number"]) == (round(xy[0], 4), round(xy[1], 4)), (lib_id, xy)
        self.symbols.append(s)
        return s

    # ---- connecting ----------------------------------------------------
    POWER_NETS = {"GND": "power:GND", "+3V3": "power:+3V3", "+5V": "power:+5V", "VBUS": "power:VBUS",
                  "+12V": "power:+12V", "VBAT": "power:VBAT"}

    def connect(self, sym: Placed, pin, net: str, stub: float = 2.54, flag: bool = False):
        """Wire stub from the pin, then a power symbol (for power nets) or a label."""
        pins_here = sym.same_point_pins(pin)
        for p in pins_here:
            if p in sym.used:
                raise ValueError(f"{sym.ref} pin {p} connected twice")
            sym.used.add(p)
            self.nets.setdefault(net, []).append((sym.ref, p))
        x0, y0 = sym.pin_xy(pin)
        dx, dy = sym.pin_out_dir(pin)
        x1, y1 = round(x0 + dx * stub, 4), round(y0 + dy * stub, 4)
        self.items.append(["wire", ["pts", ["xy", x0, y0], ["xy", x1, y1]],
                           ["stroke", ["width", 0], ["type", "default"]], ["uuid", Q(new_uuid())]])
        if net in self.POWER_NETS:
            # power symbols: GND points down, supplies point up
            rot = {(0, 1): 0, (0, -1): 180, (1, 0): 90, (-1, 0): 270}[(dx, dy)] if net == "GND" else \
                  {(0, -1): 0, (0, 1): 180, (1, 0): 270, (-1, 0): 90}[(dx, dy)]
            self._power(self.POWER_NETS[net], (x1, y1), rot)
        else:
            ang = {(1, 0): 0, (-1, 0): 180, (0, -1): 90, (0, 1): 270}[(dx, dy)]
            just = "left bottom" if ang in (0, 90) else "right bottom"
            self.items.append(["label", Q(net), ["at", x1, y1, ang], ["fields_autoplaced", "yes"],
                               _font(justify=just), ["uuid", Q(new_uuid())]])
        if flag:
            self.pwr_flag_at(x1, y1, (dx, dy))
        return (x1, y1)

    def pwr_flag_at(self, x, y, d):
        """PWR_FLAG on the end of a stub, offset sideways with its own short wire."""
        ox, oy = (0, -2.54) if d[1] == 0 else (2.54, 0)
        x2, y2 = round(x + ox, 4), round(y + oy, 4)
        self.items.append(["wire", ["pts", ["xy", x, y], ["xy", x2, y2]],
                           ["stroke", ["width", 0], ["type", "default"]], ["uuid", Q(new_uuid())]])
        rot = 0 if oy < 0 else 270
        self._power("power:PWR_FLAG", (x2, y2), rot)

    def no_connect(self, sym: Placed, pin):
        for p in sym.same_point_pins(pin):
            sym.used.add(p)
        x, y = sym.pin_xy(pin)
        self.items.append(["no_connect", ["at", x, y], ["uuid", Q(new_uuid())]])

    def text(self, s, at, size=1.27):
        self.items.append(["text", Q(s), ["exclude_from_sim", "no"], ["at", snap(at[0]), snap(at[1]), 0],
                           _font(size=size, justify="left bottom"), ["uuid", Q(new_uuid())]])

    def unconnected_pins(self):
        out = []
        for s in self.symbols:
            if getattr(s, "power", False):
                continue
            for p in s.pins:
                if p["number"] not in s.used:
                    out.append((s.ref, p["number"], p["name"]))
        return out

    # ---- writing -------------------------------------------------------
    def _symbol_node(self, s: Placed):
        x, y = s.at
        node = ["symbol", ["lib_id", Q(s.lib_id)], ["at", x, y, s.rot], ["unit", s.unit],
                ["exclude_from_sim", "no"], ["in_bom", "yes" if s.in_bom else "no"],
                ["on_board", "yes" if s.on_board else "no"], ["dnp", "yes" if s.dnp else "no"],
                ["fields_autoplaced", "yes"], ["uuid", Q(s.uuid)]]
        is_pwr = getattr(s, "power", False)
        # visible fields: reference above-right, value below-right of the anchor
        node.append(["property", Q("Reference"), Q(s.ref), ["at", x + 2.54, y - 3.81, 0],
                     _font(hide=is_pwr, justify="left")])
        node.append(["property", Q("Value"), Q(s.value), ["at", x + 2.54, y + 3.81 if not is_pwr else y - 3.81, 0],
                     _font(justify="left")])
        node.append(["property", Q("Footprint"), Q(s.footprint), ["at", x, y, 0], _font(hide=True)])
        node.append(["property", Q("Datasheet"), Q(s.datasheet or "~"), ["at", x, y, 0], _font(hide=True)])
        node.append(["property", Q("Description"), Q(s.description or ""), ["at", x, y, 0], _font(hide=True)])
        for k, v in s.fields.items():
            node.append(["property", Q(k), Q(str(v)), ["at", x, y, 0], _font(hide=True)])
        for p in s.pins:
            node.append(["pin", Q(p["number"]), ["uuid", Q(new_uuid())]])
        node.append(["instances", ["project", Q(self.project),
                                   ["path", Q("/" + self.uuid), ["reference", Q(s.ref)], ["unit", s.unit]]]])
        return node

    def tree(self):
        tb = ["title_block", ["title", Q(self.title)], ["date", Q(self.date)], ["rev", Q(self.rev)],
              ["company", Q(self.company)]]
        for i, c in enumerate(self.comments[:9], 1):
            tb.append(["comment", i, Q(c)])
        root = ["kicad_sch", ["version", 20250114], ["generator", Q("eeschema")], ["generator_version", Q("9.0")],
                ["uuid", Q(self.uuid)], ["paper", Q(self.paper)], tb,
                ["lib_symbols"] + list(self.lib_symbols.values())]
        root += self.items
        root += [self._symbol_node(s) for s in self.symbols]
        root.append(["sheet_instances", ["path", Q("/"), ["page", Q("1")]]])
        root.append(["embedded_fonts", "no"])
        return root

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(dumps(self.tree()) + "\n")
