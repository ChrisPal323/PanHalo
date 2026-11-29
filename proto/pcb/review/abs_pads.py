import sys, pcbnew
b = pcbnew.LoadBoard(sys.argv[1])
for fp in b.GetFootprints():
    if fp.GetReference() in sys.argv[2:]:
        print(fp.GetReference(), fp.GetValue(), 'side', 'B' if fp.IsFlipped() else 'T', 'rot', fp.GetOrientationDegrees(),
              ' '.join(f"{p.GetNumber()}:{p.GetNetname()}@({p.GetPosition().x/1e6:.2f},{p.GetPosition().y/1e6:.2f})" for p in fp.Pads() if p.GetNumber()))
