"""Write one STEP per sub-assembly from the folder that model.py wrote: glass, lid (rim, gasket), cap, basket, filter, fan unit, fan. python3 steps.py <folder>"""
import os, pickle, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p1"))
sys.dont_write_bytecode = True
import cadquery as cq
import export
D = sys.argv[1]
P = pickle.load(open(os.path.join(D, "parts.pkl"), "rb"))
G = {}
for i, (no, name, col, mat, rho, grp) in enumerate(P):
    key = {"Lid": "rim_and_gasket", "Filter": "filter", "Fan unit": "fan_unit", "Turning": "fan"}[grp]
    if no == 1: key = "glass"
    if no in (4, 10): key = "cap"
    if no in (5, 6): key = "basket"
    A = G.setdefault(key, cq.Assembly(name=key))
    A.add(cq.Shape.importBrep(os.path.join(D, "b%02d.brep" % i)), name=name, color=cq.Color(*col))
for k, A in G.items():
    f = os.path.join(D, k + ".step"); export.write_assembly_step(A, f); print(k, len(A.children), os.path.getsize(f) // 1000, "kB")
