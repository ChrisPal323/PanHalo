#!/usr/bin/env python3
"""Independent review (2026-11-23): measure the geometry that was actually meshed for the coupled winner
(fix_cpl_Q4) from its mesh (boundary edges, cell zones) and compare with lead decisions 10 / 12.2 and
winner_geometry.json.  Document frame r, z in mm."""
import json, math, os, sys
import numpy as np
FIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(FIX)); sys.path.insert(0, FIX)
import phmesh

case = sys.argv[1] if len(sys.argv) > 1 else 'fix_cpl_Q4'
cdir = os.path.join(FIX, 'cases', case)
t = phmesh.Topo(os.path.join(cdir, 'mesh2d.npz'))
P = json.load(open(os.path.join(cdir, 'params.json')))
R, tg, ghole = P['gR_out'], P['t_glass'], P['g_hole']
Ri = R - tg
zc = -math.sqrt(R * R - ghole * ghole)
out = {}
out['glass_top_z_at_hole_edge_r46'] = zc + math.sqrt(R * R - 46.0 ** 2)
out['glass_top_z_at_r140'] = zc + math.sqrt(R * R - 140.0 ** 2)

def edges(nm):
    ty, st, n = t.patches[nm]
    e = t.f_edge[st:st + n]
    return t.rz[e[:, 0]] * 1e3, t.rz[e[:, 1]] * 1e3

def pts(nm):
    a, b = edges(nm)
    return np.vstack([a, b])

g = pts('glass')
dg = Ri - np.hypot(g[:, 0], g[:, 1] - zc)
out['glass_patch_r_range'] = [float(g[:, 0].min()), float(g[:, 0].max())]
out['glass_nodes_max_dev_from_inner_sphere_mm'] = float(np.abs(dg).max())
cap = pts('cap')
gap = Ri - np.hypot(cap[:, 0], cap[:, 1] - zc)
out['cap_r_max_lip_tip'] = float(cap[:, 0].max())
for rq in (60, 68, 70, 72, 73.5, 74, 75, 75.5, 76):
    sel = np.abs(cap[:, 0] - rq) < 0.26
    sel &= gap < 8.0 if rq > 70 else gap < 12
    if sel.any():
        out['cap_top_gap_normal_mm_at_r%s' % rq] = float(gap[sel].min())
# nozzle: smallest normal gap between cap nodes beyond r 73.5 and the glass
sel = (cap[:, 0] > 73.4) & (cap[:, 0] < 76.01) & (gap < 3)
out['nozzle_gap_min_max_mm_r73.5_76'] = [float(gap[sel].min()), float(gap[sel].max())]
bo = pts('basket_out')
out['drum_outer_r_range'] = [float(bo[:, 0].min()), float(bo[:, 0].max())]
out['drum_z_range'] = [float(bo[:, 1].min()), float(bo[:, 1].max())]
fb = pts('flange_bottom')
out['flange_underside_r_range'] = [float(fb[:, 0].min()), float(fb[:, 0].max())]
out['flange_underside_z_range'] = [float(fb[:, 1].min()), float(fb[:, 1].max())]
ft = pts('flange_top')
out['flange_top_z_range'] = [float(ft[:, 1].min()), float(ft[:, 1].max())]
tb = pts('tray_bottom')
out['dish_underside_r_range'] = [float(tb[:, 0].min()), float(tb[:, 0].max())]
out['dish_underside_z_range'] = [float(tb[:, 1].min()), float(tb[:, 1].max())]
tt = pts('tray_top')
out['dish_top_z_range'] = [float(tt[:, 1].min()), float(tt[:, 1].max())]
rs = pts('rim_seal')
out['rim_seal_underside_z_min'] = float(rs[:, 1].min())
pr = pts('pan_rim'); out['pan_rim_top_z'] = float(pr[:, 1].max()); out['pan_rim_r_range'] = [float(pr[:, 0].min()), float(pr[:, 0].max())]
pf = pts('pan_floor'); out['pan_floor_z'] = float(pf[:, 1].mean()); out['pan_floor_r_max'] = float(pf[:, 0].max())
ri = pts('rim_inlet'); out['seat_slit_rz'] = [float(ri[:, 0].mean()), float(ri[:, 1].min()), float(ri[:, 1].max())]
mi = pts('makeup_inlet'); out['makeup_inlet_r_range_z'] = [float(mi[:, 0].min()), float(mi[:, 0].max()), float(mi[:, 1].mean())]
ol = pts('outlet'); out['outlet_r_max_z'] = [float(ol[:, 0].max()), float(ol[:, 1].mean())]
# cell zones by reading constant/polyMesh/cellZones
txt = open(os.path.join(cdir, 'constant/polyMesh/cellZones')).read()
cr, cz = t.c_r * 1e3, t.c_z * 1e3
import re
zones = {}
for m in re.finditer(r'(\w+)\s*\{\s*type cellZone;\s*cellLabels List<label> (\d+)\s*\(\s*([\d\s]*)\)', txt):
    ids = np.array(m.group(3).split(), int)
    zones[m.group(1)] = ids
for nm, ids in zones.items():
    out['zone_%s' % nm] = dict(n=int(len(ids)), r=[float(cr[ids].min()), float(cr[ids].max())], z=[float(cz[ids].min()), float(cz[ids].max())])
# band zone: fit its outer face line and normal thickness
b = zones['band']
# distance of cell centres from the outer face line (50,-36)-(41,-43)
A, B = np.array([50.0, -36.0]), np.array([41.0, -43.0])
u = (B - A) / np.linalg.norm(B - A); n = np.array([u[1], -u[0]])
if n[0] < 0: n = -n
d = (cr[b] - A[0]) * n[0] + (cz[b] - A[1]) * n[1]
s = (cr[b] - A[0]) * u[0] + (cz[b] - A[1]) * u[1]
out['band_cells_dist_from_outer_face_mm'] = [float(d.min()), float(d.max())]
out['band_cells_along_slant_mm'] = [float(s.min()), float(s.max())]
# band thickness in cells: count cells along normal per slant bin
bins = np.linspace(s.min(), s.max(), 12)
cnt = [int(((s >= bins[i]) & (s < bins[i + 1])).sum()) for i in range(len(bins) - 1)]
out['band_cells_per_slant_bin'] = cnt
# nozzle exit resolution: cells whose centre lies between the lip tip top and the glass at r 75-76
gc = Ri - np.hypot(cr, cz - zc)
sel = (np.abs(cr - 75.5) < 0.5) & (gc > 0) & (gc < 2.0)
out['cells_in_nozzle_r75_76'] = int(sel.sum())
# approximate cells across the gap at r ~75.5 : unique gap distances
gsel = np.sort(gc[sel])
out['nozzle_cell_gap_positions_mm'] = [round(float(x), 3) for x in gsel[:40]]
out['ncell'] = int(t.ncell)
# cell sizes across the wall jet at r 90, 100, 110: normal spacing of cell centres within 8 mm of the glass
for rq in (80, 90, 100, 110):
    ang = math.atan2(rq, (zc + math.sqrt(Ri * Ri - rq * rq)) - zc)
    angc = np.arctan2(cr, cz - zc)
    sel = (np.abs(angc - ang) * Ri < 0.6) & (gc > 0) & (gc < 8.0)
    out['jet_cells_within_8mm_of_glass_at_r%d' % rq] = int(sel.sum())
    gs = np.sort(gc[sel])
    out['jet_first_cell_and_spacing_at_r%d' % rq] = [round(float(x), 3) for x in gs[:12]]
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(FIX, 'review', 'geometry_%s.json' % case), 'w'), indent=1)
