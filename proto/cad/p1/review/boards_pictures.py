"""r4 boards package: before / after pictures of the two boards and the head with its cap removed (review/r4_png/boards_*.png).

    python3 review/boards_pictures.py
"""
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

import boards  # noqa: E402
import part_style  # noqa: E402
import renders_simple as R  # noqa: E402
from params import P  # noqa: E402
from review.r4_tools import PNG, build, picture  # noqa: E402


def main():
    out = []
    # before: the r3 boards = the released STEP as one lump in one colour
    r3_head = boards.load_step("P1_M-E01_head-board", boards.T_E01)
    r3_fan = boards.load_step("P1_M-E02_fan-board", boards.T_E02)
    zh, zf = P["hb"]["z"][1], P["fb"]["z"][1]
    out.append(picture([(r3_head, part_style.colour_of_pn("M-E01"))], os.path.join(PNG, "boards_before_head_top.png"), 55, -90,
                       "r3 head board as exported: the released STEP in one colour, unplaced parts shown", centre=(0, 0, zh), half_w=42))
    out.append(picture([(r3_head, part_style.colour_of_pn("M-E01"))], os.path.join(PNG, "boards_before_head_under.png"), -55, -90,
                       "r3 head board from below: one colour, the unplaced buzzer and PH socket J1 shown", centre=(0, 0, zh - 2), half_w=42, below=True))
    out.append(picture([(r3_fan, part_style.colour_of_pn("M-E02"))], os.path.join(PNG, "boards_before_fan_top.png"), 55, -90,
                       "r3 fan board as exported: one colour, unplaced J6 and converters shown", centre=(0, 0, zf), half_w=29))
    head, fan = boards.head_board(), boards.fan_board()
    out.append(picture(R.part_items(head), os.path.join(PNG, "boards_after_head_top.png"), 55, -90,
                       "r4 head board, top: black mask, LEDs with white / amber / red lenses, switch, chips, tan capacitors", centre=(0, 0, zh), half_w=42))
    out.append(picture(R.part_items(head), os.path.join(PNG, "boards_after_head_top_close.png"), 50, -60,
                       "r4 head board, top, close-up: switch SW1, chips, resistors, capacitors, LED ring", centre=(8, 8, zh), half_w=16))
    out.append(picture(R.part_items(head), os.path.join(PNG, "boards_after_head_under.png"), -55, -90,
                       "r4 head board from below: radio module (can on black carrier), WAGO terminals, USB-C, PicoBlade socket", centre=(0, 0, zh - 2), half_w=42, below=True))
    out.append(picture(R.part_items(head), os.path.join(PNG, "boards_after_head_usb_close.png"), -35, 70,
                       "r4 head board, USB-C side from below: silver shell, black tongue, WAGO J2 / J3, diode D20", centre=(0, 30, zh - 2), half_w=16, below=True))
    out.append(picture(R.part_items(fan), os.path.join(PNG, "boards_after_fan_top.png"), 55, -90,
                       "r4 fan board, top: green mask, WAGO J1-J3, PicoBlade J4 / J5, inductor L1, driver U1", centre=(0, 0, zf), half_w=29))
    out.append(picture(R.part_items(fan), os.path.join(PNG, "boards_after_fan_under.png"), -60, -90,
                       "r4 fan board from below: bare ENIG ring (on the hat's thermal pad), hole pads, small parts on the outer ring", centre=(0, 0, zf - 1), half_w=29, below=True))
    # the head with the cap removed, as the founder would look at the STEP
    ps, _ = build(["puck_head", "puck_top"])
    keep = [p for p in ps if p.pn not in ("M-G02", "M-G07") and "cap" not in p.name and p.shape is not None]
    its = [it for p in keep for it in R.part_items(p) if it[0].BoundingBox().zmax > 40]
    its += R.part_items(head)
    out.append(picture(its, os.path.join(PNG, "boards_head_cap_removed.png"), 35, -60,
                       "Head with its cap (and USB cover) removed: the head board in true colours on the head base", centre=(0, 0, zh - 2), half_w=48))
    for o in out:
        print(o)


def fixes():
    """Pictures of the corrections after the independent check (proto/docs/r4/boards_check.md findings 1 to 5)."""
    from review.r4_tools import section_items
    out = []
    head, fan = boards.head_board(), boards.fan_board()
    zh, zf = P["hb"]["z"][1], P["fb"]["z"][1]
    hi, fi = R.part_items(head), R.part_items(fan)
    out.append(picture(hi, os.path.join(PNG, "boards_fix1_head_top_gold.png"), 70, -90,
                       "Finding 1: head board top, bare gold on every mask opening not under a placed part (test points, unplaced footprints)", centre=(0, 0, zh), half_w=40))
    out.append(picture(hi, os.path.join(PNG, "boards_fix1_head_under_gold.png"), -70, -90,
                       "Finding 1: head board underside, gold pads of the unplaced buzzer, PH socket J1, accelerometer, test points", centre=(0, 0, zh - 2), half_w=40, below=True))
    out.append(picture(fi, os.path.join(PNG, "boards_fix1_fan_top_gold.png"), 70, -90,
                       "Finding 1: fan board top, gold pads of the unplaced converters U5 / U6, J6 and test points", centre=(0, 0, zf), half_w=27))
    out.append(picture(fi, os.path.join(PNG, "boards_fix1_fan_under_gold.png"), -70, -90,
                       "Finding 1: fan board underside, bare ring, hole pads and the unplaced parts' pads", centre=(0, 0, zf - 1), half_w=27, below=True))
    out.append(picture(hi, os.path.join(PNG, "boards_fix3_head_Q4_Q13_turn.png"), 89, -90,
                       "Finding 3: head board top seen from above, SC-70 transistors with the lone lead on pad 3's side (Q4-Q13)", centre=(8, -2, zh), half_w=14))
    out.append(picture(fi, os.path.join(PNG, "boards_fix3_fan_U3_turn.png"), 89, -90,
                       "Finding 3: fan board top from above, U3 (HSOIC-8) with its two lead rows along x, as its pads", centre=(-18.7, -8.5, zf), half_w=6))
    out.append(picture(hi, os.path.join(PNG, "boards_fix4_usb_J4.png"), -20, 90,
                       "Finding 4: USB-C J4 from the port side, below: shell stakes inside the 8.94 shell width", centre=(0, 34, zh - 2.5), half_w=8, below=True))
    ps, _ = build(["harness"])
    cable = [p for p in ps if p.pn == "BP-54" and "head" in p.name]
    its = section_items([head] + cable, cut_y=-28.0, keep="back")
    sec = []
    for p_ in [head] + cable:
        sec += [(x.intersect(__import__("lib").box(-400, 400, -28.0, 400, -200, 200)), c) for x, c in R.part_items(p_)
                if x.BoundingBox().ymax > -28.0 and x.BoundingBox().ymin < -28.0 and x.BoundingBox().xmin > 0]
    out.append(picture([(x, c) for x, c in sec if x.Volume() > 1e-6], os.path.join(PNG, "boards_fix5_J5_section.png"), 0, -90,
                       "Finding 5: section y -28 through J5 (vertical PicoBlade, under the head board) and the r3 head-cable plug", centre=(8.6, -28, 48.0), half_w=6))
    hb_ = __import__("review.r4_tools", fromlist=["build"]).build(["puck_head"])[0]
    cap = [p for p in hb_ if p.pn in ("M-G02", "M-G06", "M-G03")]
    sec = []
    for p_ in [head] + cap:
        for x, c in (R.part_items(p_) if p_ is head else [(p_.shape, R.colour(p_))]):
            bb = x.BoundingBox()
            if bb.ymax > 22.7 and bb.ymin < 22.7:
                y_ = x.intersect(__import__("lib").box(-400, 400, 22.7, 400, -200, 200))
                if y_.Volume() > 1e-6:
                    sec.append((y_, c))
    out.append(picture(sec, os.path.join(PNG, "boards_fix2_L1_section.png"), 0, -90,
                       "Finding 2: section y 22.7 through L1 (1.20 tall) under the r3 cap: contact, open for the head package", centre=(-10.5, 22.7, 52.5), half_w=7))
    for o in out:
        print(o)


if __name__ == "__main__":
    if sys.argv[1:] == ["fixes"]:
        fixes()
    else:
        main()
