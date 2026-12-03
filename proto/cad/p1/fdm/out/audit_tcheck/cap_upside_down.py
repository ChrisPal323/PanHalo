"""T-check: with the lower lid upside down (gravity towards the dome, lid +z), can the cartridge cap leave its dips and turn back?
Cap BREP (assembled, locked) lifted dz along lid +z, then turned back (clockwise seen from above in the lid frame = negative angle);
overlap with the nut and the hub. Also: how far the cap can lift before it meets nut, hub or dome."""
import sys
sys.path.insert(0, '/home/user/PanHalo/proto/cad/p1')
import cadquery as cq
from lib import common_volume, min_distance
B = '/home/user/PanHalo/proto/cad/p1/fdm/out/brep/'
L = lambda n: cq.importers.importBrep(B + n + '.brep').val()
cap, nut, hub, dome = L('M-C01_cartridge-cap'), L('M-H02_clamp-nut'), L('M-H01_hub'), L('M-D01_dome')
print('seated: cap-nut %.3f  cap-hub %.3f  cap-dome %.3f' % (min_distance(cap, nut), min_distance(cap, hub), min_distance(cap, dome)))
for dz in (0.2, 0.4, 0.5, 0.6, 0.8, 1.0, 1.4):
    c = cap.translate(cq.Vector(0, 0, dz))
    v = [common_volume(c, s) for s in (nut, hub, dome)]
    print('lift %.1f: overlap nut %.3f hub %.3f dome %.3f mm3' % (dz, *v))
for dz in (0.0, 0.5, 0.6):
    for a in (-3, -8, -20):
        c = cap.translate(cq.Vector(0, 0, dz)).rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), a)
        print('lift %.1f turned %d deg: overlap nut %.3f hub %.3f' % (dz, a, common_volume(c, nut), common_volume(c, hub)))
