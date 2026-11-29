"""PanHalo P1 (revision 2 design) - the assembly: every part in its assembled, locked position (3.0 mm glass, nominal).

    python3 assembly.py            builds every module and lists the parts with their masses and owners

Each module returns (list of lib.Part, dict of derived numbers). The two engineers add parts to THEIR modules only:
  lower lid:  lid_glass, lid_rim, lid_hub_nut, lid_cartridge, lid_basket, lid_tools (tools are not in the lid: variants)
  upper lid:  puck_drum, puck_top, puck_fan, puck_head, harness (the six-wire cable, two supply wires, the pack's wires)
  boards:     boards (head board M-E01 and fan board M-E02 from their released STEP files, placed by their outline notes)
Brief 10.12 (simplification) removed the Hall board, the probe boards, the magnets, the thermostat, the drum cable, the
hat variants, the second wheel, the PEEK and 1.5 mm nozzle rings, the soft seat ring and the dome gauge.

Sub-assemblies (Part.asm_with) used by the sweeps of checks.py:
  'glass' (dome)   'rim' (seat ring, top ring, S1, S2, rim screws)   'rim-tube' (edge tube S3)
  'hub' (hub, G1, S7)   'nut' (nut, G2, G6, lock screw)
  'cartridge' (cap, pads, cord S5)   'ring' (floating nozzle ring)   'carbon' (plug, G8)   'frame' (frame, pack, G7)
  'basket' (basket, mesh)
  'drum' (lower drum, guard, inlet sleeve, seal ring, column screws and sleeves M-S01)
  'drum-top' (drum top with neck)  'fan' (hat, motor, cup, clamp ring, wheel, fan board, pad, head cable, supply wires)
  'head' (shell, layers, pack and its wires, floor spacers M-S02)  'head-board' (head board, top ring, button cap, M2 screws)
"""
import importlib
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from params import P  # noqa: E402

MODULES = ["lid_glass", "lid_rim", "lid_hub_nut", "lid_cartridge", "lid_basket", "lid_tools",
           "puck_drum", "puck_top", "puck_fan", "puck_head", "harness", "boards"]
OWNER = {m: ("lid" if m.startswith("lid_") else "board" if m == "boards" else "puck") for m in MODULES}


def build(verbose=True, only=None):
    parts, derived, pending = [], {}, []
    t0 = time.time()
    for m in MODULES:
        if only and m not in only:
            continue
        if not os.path.exists(os.path.join(HERE, m + ".py")):
            pending.append(m)
            continue
        t = time.time()
        mod = importlib.import_module(m)
        ps, D = mod.build(P)
        for p in ps:
            p.notes = (p.notes + " " if p.notes else "") + "[module %s]" % m
            assert p.shape is not None and p.shape.isValid(), "%s %s: invalid shape" % (p.pn, p.name)
        parts += ps
        derived[m] = D
        if verbose:
            print("  %-14s %2d parts  %5.1f s" % (m, len(ps), time.time() - t))
    if verbose:
        print("  built %d parts in %.1f s; modules pending: %s" % (len(parts), time.time() - t0, ", ".join(pending) or "none"))
    return parts, derived, pending


def key(p):
    return "%s:%s" % (p.pn, p.name)


def find(parts, ref):
    """ref = 'M-H01', 'BP-50:motor' (pn:name) or 'with:<sub-assembly>'."""
    if ref.startswith("with:"):
        return [p for p in parts if p.asm_with == ref[5:]]
    if ":" in ref:
        pn, nm = ref.split(":", 1)
        return [p for p in parts if p.pn == pn and p.name == nm]
    return [p for p in parts if p.pn == ref]


NOT_DRAWN = [   # what the model does not draw, with its mass (est.) [arch 7.4]
    ("upper lid", "consumables", "sealant beads, foil tape under the head floor, polyimide tape, thread grease (est.)", 4.0),
    ("lower lid", "consumables", "RTV108 beads, DOWSIL 748 in the frame, PTFE grease, paint marks (est.)", 6.0),
]


def mass_budget(parts):
    """Mass of the whole lid from the model: every part's CAD volume x density (or a bought part's mass), plus the few
    things the model does not draw (NOT_DRAWN, est.). Returns (rows, total with 3.0 mm glass, total with 4.0 mm glass)."""
    import params
    rows = []
    for p in parts:
        if p.pn.startswith("KO-"):
            continue
        half = "lower lid" if p.group == "lid" else "upper lid"
        rows.append((half, p.pn, p.name, round(p.mass(), 2), None, "model"))
    for half, pn, name, g in NOT_DRAWN:
        rows.append((half, pn, name, g, g, "estimate (not drawn)"))
    total = sum(r[3] for r in rows)
    lidN = params.load_lid_numbers()["NUM"]
    lower3 = lidN["glass.mass_t3.0"] + sum(g for _, _, g in lidN["mass.table"])
    t4 = total + (lidN["mass.lower_lid_t4.0"] - lower3)         # the 4.0 mm glass's extra mass (the lid numbers file)
    return rows, total, t4


if __name__ == "__main__":
    parts, D, pending = build()
    for p in parts:
        print("  %-8s %-24s %-6s %-9s %-9s %7.1f g" % (p.pn, p.name, p.group, p.owner, p.level, p.mass()))
    rows, total, t4 = mass_budget(parts)
    print("  mass of the whole lid (model + %.0f g not drawn): %.0f g with 3.0 mm glass, %.0f g with 4.0 mm glass" % (sum(g for *_, g in NOT_DRAWN), total, t4))
