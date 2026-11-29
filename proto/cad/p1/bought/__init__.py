"""PanHalo P1 - models of the bought parts that take space, at their researched sizes.

Each model is a function that returns a CadQuery solid (or compound) in the part's LOCAL frame, written in its
docstring together with its source line. Where the research gives a spread, the function draws the WORST case
(largest envelope) unless worst=False. Every dimension used is registered in DIMS with its tolerance and status,
so that export.py can write out/bought_report.txt and out/unconfirmed.txt.

Status words: 'datasheet' (seen in a maker's sheet or listing), 'standard' (ISO / maker standard size),
'est.' (estimate), 'UNCONFIRMED' (nobody has checked: on the founder's list; worst case modelled), 'measure'
(a gate measurement decides it: G1 motors, G2 packs, arrival checks).

Modules: motor (BP-50, BP-51), battery (BP-52, BP-53), connectors (WAGO 2060, PicoBlade, JST PH, USB-C, switch,
module, ready-made cables with plugs bent at their smallest radius), hardware (screws, nuts, washers, spacers,
shims, set screw, magnets, thermostat), soft (silicone sheets and tubes as cut, sponge, aerogel, thermal pad,
carbon, pleat pack, mesh).
"""
DIMS = {}      # part -> {dimension: (value, tolerance or range, status, source)}


def dim(part, name, value, tol, status, source):
    DIMS.setdefault(part, {})[name] = (value, tol, status, source)
    return value


def report():
    L = ["BOUGHT PARTS: dimensions used by the CAD (worst case modelled where a spread is given)", ""]
    for part, d in DIMS.items():
        L.append(part)
        for k, (v, t, s, src) in d.items():
            L.append("    %-44s %-22s tol %-18s %-12s %s" % (k, v, t, s, src))
    return "\n".join(L)


def unconfirmed():
    out = []
    for part, d in DIMS.items():
        for k, (v, t, s, src) in d.items():
            if s.lower().startswith(("unconfirmed", "est", "measure")):
                out.append("%s: %s = %s (%s; %s) [%s]" % (part, k, v, t, s, src))
    return out


def load_all():
    """Import every model module so that DIMS is complete."""
    from . import motor, battery, connectors, hardware, soft  # noqa: F401
    return DIMS
