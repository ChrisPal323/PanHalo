"""PanHalo P1 - the assembly: every part of P1 with Module B, in its locked position.

    python3 assembly.py            builds every module and lists the parts with their masses

Each part module (lid_dome_rim, lid_hub_cart, lid_basket, puck_drum_b, puck_top, puck_head) returns a list
of lib.Part records. The two engineers add parts to their own modules; nothing here needs to change except
the MODULES list when a new module is added. Sub-assemblies for the sweeps are named by Part.asm_with:
  'cartridge' (chimney, carbon, magnets, cap, frame, pack) - plus the basket, mesh and retainer when it goes in
  'drum'      (everything that lifts off with the drum)
"""
import importlib
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from params import PARAMS, derive  # noqa: E402

MODULES = ["lid_dome_rim", "lid_hub_cart", "lid_basket", "puck_drum_b", "puck_top", "puck_head"]
LID_MODULES = {"lid_dome_rim", "lid_hub_cart", "lid_basket"}

# groups for the mass budget (rule 8: reported part by part)
BUDGET_GROUPS = [
    ("dome", "Dome (machined PC)", ["M-D01"]),
    ("rim", "Rim stack (rings, silicone, gaskets, hardware)", ["M-D02", "M-D03", "M-D04", "M-D05", "SR-01", "SR-02", "SR-03", "BP-16/18/19", "BP-16/19/29"]),
    ("hub", "Hub, clamp nut, G1, G2", ["M-H01", "M-H02", "SR-04", "SR-05"]),
    ("cartridge", "Cartridge (cap, chimney, frame, carbon, pack, magnets)", ["M-C01", "M-C03", "M-C04", "BP-06", "BP-05", "BP-11"]),
    ("basket", "Basket, mesh, retainer", ["M-K01", "BP-28", "M-K02"]),
    ("drum", "Module B drum (lower drum, drum top + neck, guard, seals, blower, plate, sensors)",
     ["M-FB01", "M-FB04", "SR-06", "M-F01", "BP-01", "BP-42", "M-E03", "BP-12", "BP-04", "M-T01", "M-T02", "BP-30"]),
    ("power", "Power board and its screws", ["M-E02", "BP-17:power-board-screws"]),
    ("head", "Grip head (shell, ring, caps, head board, battery, cable, screws)", ["M-G01", "M-G04", "M-G02", "M-G03", "M-E01", "BP-03", "SR-07", "BP-35", "BP-16:head-screws"]),
]


def build(P=None, verbose=True, only=None):
    P = P or PARAMS
    parts = []
    t0 = time.time()
    for m in MODULES:
        if only and m not in only:
            continue
        t = time.time()
        mod = importlib.import_module(m)
        ps, _ = mod.build(P)
        for p in ps:
            p.notes = (p.notes + " " if p.notes else "") + "[module %s]" % m
            assert p.shape is not None and p.shape.isValid(), "%s %s: invalid shape" % (p.pn, p.name)
        parts += ps
        if verbose:
            print("  %-14s %2d parts  %5.1f s" % (m, len(ps), time.time() - t))
    if verbose:
        print("  built %d parts in %.1f s" % (len(parts), time.time() - t0))
    return parts, derive(P)


def key(p):
    return p.pn + ":" + p.name


def find(parts, ref):
    """ref = 'M-D01' or 'BP-16:head-screws' (pn:name)."""
    if ":" in ref:
        pn, nm = ref.split(":", 1)
        return [p for p in parts if p.pn == pn and p.name == nm]
    return [p for p in parts if p.pn == ref]


def not_modelled(P):
    """Mass of items not drawn (g, estimates), so the budget is complete."""
    return [
        ("wires in the drum (blower leads, tab cable) and probe lead spare", P["m_wires_drum"]),
        ("screws, nuts and washers outside the rim: drum top x5, guard ring, tab peg, plate hooks spare, head board x4", P["m_screw_misc"]),
        ("cartridge small parts: O-ring cord, chimney and frame gaskets, 6 x M3 screws", 4.0),
        ("cell probe (in the head), foil tape, polyimide sheet, cable ties", 4.0),
        ("light-ring dividers, exhaust-probe clip, grommet", 1.5),
    ]


def mass_budget(parts, P):
    rows = []
    used = set()
    for gk, label, refs in BUDGET_GROUPS:
        items = []
        for ref in refs:
            for p in find(parts, ref):
                items.append((p.pn, p.name, round(p.mass(), 1), "CAD volume" if p.fixed_mass is None else "fixed (bought / estimate)"))
                used.add(key(p))
        rows.append(dict(group=gk, label=label, items=items, mass=round(sum(i[2] for i in items), 1)))
    left = [p for p in parts if key(p) not in used]
    if left:
        rows.append(dict(group="other", label="Other drawn parts", items=[(p.pn, p.name, round(p.mass(), 1), "") for p in left],
                         mass=round(sum(p.mass() for p in left), 1)))
    nm = not_modelled(P)
    rows.append(dict(group="not_drawn", label="Not drawn (estimates)", items=[("-", n, m, "estimate") for n, m in nm], mass=round(sum(m for _, m in nm), 1)))
    total = round(sum(r["mass"] for r in rows), 1)
    return rows, total


if __name__ == "__main__":
    parts, D = build()
    rows, total = mass_budget(parts, PARAMS)
    for r in rows:
        print("%-10s %-70s %8.1f g" % (r["group"], r["label"][:70], r["mass"]))
    print("TOTAL %.1f g (target 1,300)" % total)
