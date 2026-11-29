#!/usr/bin/env python3
"""Seed ONE fault into a COPY of a board, for the "rules canary" of jlc_fab.py (run with kpython):

    kpython seed_fault.py <copy.kicad_pcb> power_track_0p25

The fault is one that only the project's custom rules (.kicad_dru) can catch: the longest track
of a Power-class net is narrowed to 0.25 mm (above the 0.15 mm board-setup minimum, below the
0.3 mm Power-class rule). If the board has no Power-class track, a short free 0.25 mm GND track
is added in a corner. DRC on the copy must then report track_width; if it does not, the custom
rules are not being applied.
"""
import sys

import pcbnew


def main():
    path, mode = sys.argv[1], sys.argv[2]
    if mode != "power_track_0p25":
        raise SystemExit("unknown fault " + mode)
    b = pcbnew.LoadBoard(path)
    ts = [t for t in b.GetTracks() if t.GetClass() == "PCB_TRACK" and t.GetNetClassName() == "Power"]
    if ts:
        t = max(ts, key=lambda x: x.GetLength())
        t.SetWidth(pcbnew.FromMM(0.25))
        what = f"track on {t.GetNetname()} narrowed to 0.25 mm"
    else:
        bb = b.GetBoardEdgesBoundingBox()
        t = pcbnew.PCB_TRACK(b)
        x, y = bb.GetLeft() + pcbnew.FromMM(2), bb.GetTop() + pcbnew.FromMM(2)
        t.SetStart(pcbnew.VECTOR2I(x, y)); t.SetEnd(pcbnew.VECTOR2I(x + pcbnew.FromMM(2), y))
        gnd = b.FindNet("GND")
        made = ""
        if gnd is None:
            # a board with no GND net (a bare probe): add one to the copy; its name puts it in the Power class
            gnd = pcbnew.NETINFO_ITEM(b, "GND")
            b.Add(gnd)
            made = " (GND net created in the copy: the board has none)"
        t.SetWidth(pcbnew.FromMM(0.25)); t.SetLayer(pcbnew.F_Cu); t.SetNet(gnd)
        b.Add(t)
        what = "free 0.25 mm GND track added" + made
    pcbnew.SaveBoard(path, b)
    print("seeded:", what)


if __name__ == "__main__":
    main()
