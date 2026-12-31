"""Clash check: common volume of every pair of parts whose boxes meet. python3 check.py <folder written by model.py>"""
import os, pickle, sys
from multiprocessing import Pool
import cadquery as cq
D = sys.argv[1]
P = pickle.load(open(os.path.join(D, "parts.pkl"), "rb"))
S = [cq.Shape.importBrep(os.path.join(D, "b%02d.brep" % i)) for i in range(len(P))]


def one(ij):
    i, j = ij
    try:
        c = S[i].intersect(S[j])
        v = c.Volume()
        b = c.BoundingBox() if v > 1e-3 else None
        return i, j, v, b and [round(q, 1) for q in (b.xmin, b.xmax, b.ymin, b.ymax, b.zmin, b.zmax)]
    except Exception as e:  # noqa
        return i, j, -1, str(e)[:60]


def meet(a, b):
    return all(getattr(a, k + "min") < getattr(b, k + "max") - 1e-3 and getattr(b, k + "min") < getattr(a, k + "max") - 1e-3 for k in "xyz")


if __name__ == "__main__":
    B = [s.BoundingBox() for s in S]
    bp = [n[1].startswith("Board parts") for n in P]
    todo = [(i, j) for i in range(len(S)) for j in range(i + 1, len(S)) if meet(B[i], B[j]) and not (bp[i] and bp[j])]
    with Pool(8) as p:
        for i, j, v, b in p.imap_unordered(one, todo, chunksize=2):
            if abs(v) > 0.02:
                print("%8.2f mm3  %s | %s  %s" % (v, P[i][1], P[j][1], b))
    print(len(todo), "pairs looked at; mass g:", round(sum(s.Volume() * r / 1000 for s, r in zip(S, [q[4] or 0 for q in P]))))
    z = max(b.zmax for b in B); print("top z %.2f, above a 10 in pan rim %.2f" % (z, z + 73))
    for q, s in zip(P, S):
        if not q[1].startswith("Board parts") and len(s.Solids()) > 1: print("solids", q[1], len(s.Solids()))
