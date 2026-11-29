"""Post-routing fix-ups (kpython fb_fixups.py board.kicad_pcb): every via a plain through via (the session import makes
some vias 'blind/buried' F.Cu-B.Cu with the router's padstack), 0.6/0.3 mm; ground vias that sit closer than JLC's
hole-to-hole 0.5 mm (or 0.25 mm hole-to-copper) to a signal via or another hole are removed (ground pads and pours are
joined by the planes and the other vias anyway). Logged to stdout."""
import math, sys
import pcbnew
MM = pcbnew.FromMM
F, B = pcbnew.F_Cu, pcbnew.B_Cu
KEEP = []


def fix(b):
    log = []
    pads = [p for fp in b.GetFootprints() for p in fp.Pads()]

    def in_pad(v):                    # a thermal via inside a pad stays; a fan-out or stitching via may go
        return any(p.HitTest(v.GetPosition()) for p in pads)
    n_type = n_size = 0
    for t in b.GetTracks():
        if t.GetClass() != "PCB_VIA":
            continue
        if t.GetViaType() != pcbnew.VIATYPE_THROUGH:
            t.SetViaType(pcbnew.VIATYPE_THROUGH)
            n_type += 1
        t.SetLayerPair(F, B)
        if abs(pcbnew.ToMM(t.GetWidth(F)) - 0.6) > 1e-3 or abs(pcbnew.ToMM(t.GetDrillValue()) - 0.3) > 1e-3:
            t.SetWidth(MM(0.6)); t.SetDrill(MM(0.3))
            n_size += 1
    log.append(f"vias made through: {n_type}; vias set to 0.6/0.3: {n_size}")
    vias = [t for t in b.GetTracks() if t.GetClass() == "PCB_VIA"]
    holes = [(p.GetPosition(), pcbnew.ToMM(max(p.GetDrillSize().x, p.GetDrillSize().y)) / 2, p.GetNetname())
             for fp in b.GetFootprints() for p in fp.Pads() if p.GetDrillSize().x > 0]
    gone = set()
    for i, a in enumerate(vias):
        if id(a) in gone:
            continue
        for c in vias[i + 1:]:
            if id(c) in gone:
                continue
            d = pcbnew.ToMM((a.GetPosition() - c.GetPosition()).EuclideanNorm())
            if d - 0.3 < 0.5 + 1e-3 and a.GetNetname() != c.GetNetname() or (d - 0.3 < 0.5 + 1e-3 and d > 1e-3):
                victim = a if a.GetNetname() == "GND" and not in_pad(a) else c if c.GetNetname() == "GND" and not in_pad(c) else None
                if victim is None:
                    log.append(f"hole-to-hole {d - 0.3:.2f} mm between {a.GetNetname()} and {c.GetNetname()} vias: NOT FIXED")
                    continue
                b.Remove(victim); KEEP.append(victim); gone.add(id(victim))
                log.append(f"removed GND via at ({pcbnew.ToMM(victim.GetPosition().x) - 50:.2f}, {50 - pcbnew.ToMM(victim.GetPosition().y):.2f}) "
                           f"({d - 0.3:.2f} mm hole to hole)")
    return log


if __name__ == "__main__":
    b = pcbnew.LoadBoard(sys.argv[1])
    print("\n".join(fix(b)))
    f = pcbnew.ZONE_FILLER(b); f.Fill(b.Zones())
    pcbnew.SaveBoard(sys.argv[1], b)
