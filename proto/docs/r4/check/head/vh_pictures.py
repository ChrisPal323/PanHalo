"""V-head pictures: the founder's views of the head on the drum top, the open USB port, sections through the new features,
close-ups of what the measurements found. Pictures go to check/head/png/."""
import os
import sys
import time

from vh_common import PNG, O, Z, V, build_retry, box

from review.r4_tools import picture  # noqa: E402
import renders_simple as RS  # noqa: E402

t0 = time.time()
parts, D = build_retry(["puck_head", "boards", "puck_top"])
keep = [p for p in parts if p.shape is not None and not p.pn.startswith("KO-") and p.name not in ("usb-cover-open",)]
cover_open = D["puck_head"]["show"]["usb-cover-open"]
print("built in %.0f s" % (time.time() - t0), flush=True)
ONLY = set(sys.argv[1:])


FALSE = {"M-G02": (0.30, 0.30, 0.34, 1), "M-G01": (0.35, 0.50, 0.75, 1), "M-G09": (0.95, 0.55, 0.15, 1), "M-G03": (0.25, 0.65, 0.35, 1),
         "M-G06": (0.95, 0.95, 0.92, 1), "M-G08": (0.85, 0.85, 0.60, 1), "M-G07": (0.60, 0.35, 0.70, 1), "BP-52": (0.90, 0.80, 0.30, 1),
         "M-G05": (0.75, 0.75, 0.78, 1), "M-T01": (0.20, 0.20, 0.22, 1)}


def its(ps, rot=0.0, cut=None, swap_cover=False, false=False):
    out = []
    for p in ps:
        s = p.shape
        if swap_cover and p.pn == "M-G07":
            s = cover_open.shape
        if rot:
            s = s.rotate(O, Z, rot)
        if cut is not None:
            try:
                s = s.intersect(cut)
                if s.Volume() < 1e-6:
                    continue
            except Exception:  # noqa
                continue
        out.append((s, FALSE.get(p.pn, RS.colour(p)) if false else RS.colour(p)))
    return out


def pic(name, items_, **kw):
    if ONLY and name not in ONLY:
        return
    path = os.path.join(PNG, "vh_%s.png" % name)
    picture(items_, path, **kw)
    print("  %s (%.0f s)" % (path, time.time() - t0), flush=True)


near = [p for p in keep if p.pn.startswith(("M-G", "M-T01", "BP-", "M-S02", "M-E01", "E1"))]
head = [p for p in keep if not p.pn.startswith(("M-T02", "M-FW", "BP-50", "BP-42", "M-E02", "BP-30"))]
back = box(-200, 200, 0.0, 200, -50, 150)
# whole head on the drum top, as the founder looks at the STEP
pic("01_above_cook", its(head), elev=35, azim=-90, title="V-head: from above, cook's side", centre=(0, 0, 42), half_w=55)
pic("02_side_cook", its(head), elev=0, azim=-90, title="V-head: level, cook's side", centre=(0, 0, 44), half_w=46)
pic("03_side_left", its(head), elev=5, azim=180, title="V-head: cook's left (bolt side)", centre=(0, 0, 44), half_w=46)
pic("04_low_left", its(head), elev=-25, azim=200, title="V-head: low angle from the cook's left, from below", centre=(0, 0, 40), half_w=46, below=True)
pic("05_below", its(head), elev=-80, azim=-90, title="V-head: from below", centre=(0, 0, 36), half_w=50, below=True)
pic("06_top", its(head), elev=88, azim=-90, title="V-head: plan from above", centre=(0, 0, 54), half_w=45)
pic("07_back_usb_closed", its(head), elev=10, azim=90, title="V-head: back, USB cover in", centre=(0, 38, 48), half_w=16)
# USB port open: straight, 30 deg below, 30 deg above, 45 deg to the side
for nm, el, az in (("08_usb_open_straight", 0, 90), ("09_usb_open_below30", -30, 90), ("10_usb_open_above30", 30, 90), ("11_usb_open_side45", 0, 45),
                   ("12_usb_open_below60_side30", -60, 60)):
    pic(nm, its(head, swap_cover=True), elev=el, azim=az, title="V-head: USB cover out, elev %d azim %d" % (el, az), centre=(0, 39, 48), half_w=9,
        below=el < 0)
# sections
sec = lambda rot: its(near, rot=rot, cut=back, false=True)  # noqa: E731
pic("13_sec_bolt", sec(0.0), elev=0, azim=-90, title="V-head: section y = 0 through the bolt (cook's left)", centre=(-36, 0, 45), half_w=8)
pic("14_sec_key54", sec(-54.5), elev=0, azim=-90, title="V-head: section through the key at 54.5 deg", centre=(37, 0, 45), half_w=7)
pic("15_sec_port", sec(-90.0), elev=0, azim=-90, title="V-head: section x = 0 through the USB port", centre=(37, 0, 48), half_w=8)
pic("16_sec_button", sec(0.0), elev=0, azim=-90, title="V-head: section y = 0 through the button", centre=(0, 0, 53), half_w=14)
pic("17_sec_button_edge", sec(-100.0), elev=0, azim=-90, title="V-head: button edge and a snap lip (100 deg)", centre=(10, 0, 53.8), half_w=3.5)
pic("18_sec_foot_edge", sec(0.0), elev=0, azim=-90, title="V-head: foot's outer edge, capillary groove, shadow line (0 deg)", centre=(38.8, 0, 39), half_w=2.5)
# the brow's back edge (sliver found by the wall test): section by the plane x = 2.12 (parts turned -90 deg: plane y = -2.12)
cutx = box(-200, 200, -2.12, 200, -50, 150)
pic("19_sec_brow_x2", its(near, rot=-90.0, cut=cutx, false=True), elev=0, azim=-90, title="V-head: shroud brow, section x = 2.12", centre=(37.6, 0, 51.0), half_w=1.2)
pic("20_sec_led_left", sec(-174.0), elev=0, azim=-90, title="V-head: section through an LED of the left group (174 deg)", centre=(37, 0, 52.6), half_w=4)
# grip close-up and the shadow line from a low angle
pic("21_grip_close", its(head), elev=0, azim=-60, title="V-head: grip grooves and the shadow line", centre=(20, -34, 45), half_w=12)
print("done in %.0f s" % (time.time() - t0))
pic("22_shadow_0deg", its(head), elev=0, azim=0, title="V-head: shadow line at 0 deg (pack end), level", centre=(40, 0, 39), half_w=8)
pic("23_shadow_180deg", its(head), elev=0, azim=180, title="V-head: shadow line at 180 deg (bolt), level", centre=(-40, 0, 39), half_w=8)
pic("24_shadow_0deg_low", its(head), elev=-8, azim=0, title="V-head: shadow line at 0 deg, 8 deg from below", centre=(40, 0, 39), half_w=8, below=True)
