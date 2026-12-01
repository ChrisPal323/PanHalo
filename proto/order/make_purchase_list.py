"""P1 purchase list, release r4 (1 Dec 2026): writes PURCHASE_LIST.md and purchase_list.csv from one table, so the two always agree
and the totals are recomputed.

    python3 proto/order/make_purchase_list.py

Fastener lines (5a to 5l) take their counts, packs and how each number was confirmed from proto/cad/p1/out/fasteners_r4.csv (made by
the integration engineer's `python3 part_list.py --fasteners` from the model). Every other line's evidence is in
proto/research/R11_purchase_links.md (lines kept from the R11 list), R12 (filter, carbon) and R13 (fasteners), and the searches of
1 Dec 2026 (named in the line). No shop page could be opened from the machine that wrote this list: every line says so.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.join(os.path.dirname(HERE), "cad", "p1")
SRCH = "search result only (1 Dec 2026); page not opened"
R11 = "search result only (R11, 30 Nov); page not opened"

FAST = {r["mcmaster_pn"]: r for r in csv.DictReader(open(os.path.join(P1, "out", "fasteners_r4.csv"))) if r["mcmaster_pn"] != "none"}


def mc(pn):
    return "https://www.mcmaster.com/%s/" % pn


def fl(no, pn, what, usd_pack, key, check, packs=None, buy_note=""):
    """A McMaster line from out/fasteners_r4.csv."""
    f = FAST[pn]
    use = int(f["qty_one_lid"])
    extra = f["extra"] if f["extra"] not in ("0", "") else ""
    pack = f["pack_size"]
    n_packs = packs if packs is not None else (int(f["packs_to_buy"]) if f["packs_to_buy"].isdigit() else 1)
    need = "%d%s" % (use, (" + " + extra.split(":")[0] + " for the practice block M-X10") if extra else "")
    buy = "%d pack%s of %s%s" % (n_packs, "s" if n_packs > 1 else "", pack, buy_note)
    return dict(no=no, part="**McMaster-Carr %s**: %s (%s; %s)" % (pn, what, f["where_used"], key), need=need, buy=buy,
                usd=usd_pack * n_packs, est=True, main="[McMaster-Carr %s](%s), pack of %s" % (pn, mc(pn), pack),
                conf="%s (from `cad/p1/out/fasteners_r4.csv`); price not seen (est.)" % f["confirmed"], alt="none (one supplier, brief 10.18 item 4)",
                check=check, url=mc(pn), alt_url="", spec=f["description"])


L = []
# ---------------------------------------------------------------------------------------------------------------- order first
L.append(dict(no="1", part="**Fan motor: FlyFishRC Flash 2004, 1800KV** (26.0 mm across, 16.5 mm long, 4 x M2 base on 12 x 12, 1.5 mm shaft, 12N14P, three 22 AWG leads 150 mm). NOT the 2900KV. The Amazon four-pack is line 1b (a different motor)",
              need="1", buy="2", usd=44, est=False,
              main="[Pyrodrone, FlyFishRC Flash 2004 Brushless FPV Drone Motor - 1800KV, SKU E1-12149](https://pyrodrone.com/products/flyfishrc-flash-2004-brushless-fpv-drone-motor-1800kv), USD 21.99 each, ships from California",
              conf=R11 + ' ("in stock", USD 21.99)', alt="[Banggood USA, product 1993177](https://usa.banggood.com/FlyFishRC-Flash-2004-1800KV-6S-or-2900KV-4S-Brushless-Motor-1_5mm-Shaft-for-3_5-Inch-4-Inch-Long-Range-5-Inch-Lightweight-FPV-Racing-Drone-p-1993177.html), about USD 15.29: **the page sells both KVs, choose 1800KV**",
              check="Label says 2004 and 1800KV; bell about 26 mm on the ruler; shaft spins freely; meter: the 3 lead pairs read the same low ohms; then the ruler check of the order guide (gate M)",
              url="https://pyrodrone.com/products/flyfishrc-flash-2004-brushless-fpv-drone-motor-1800kv", alt_url="https://usa.banggood.com/FlyFishRC-Flash-2004-1800KV-6S-or-2900KV-4S-Brushless-Motor-1_5mm-Shaft-for-3_5-Inch-4-Inch-Long-Range-5-Inch-Lightweight-FPV-Racing-Drone-p-1993177.html",
              spec="FlyFishRC Flash 2004 1800KV"))
L.append(dict(no="1b", part="**OPTION instead of line 1 (brief 10.25): the Amazon four-pack \"2004 Plus 1800KV\" (LANNRC / SparkHobby), option \"4pcs 2004 1800kv\"**. Cheaper, but a DIFFERENT motor: 25.7 x 15.5 mm, about 1.0 mm shorter than the Flash 2004; its listings disagree about the shaft",
              need="1", buy="1 four-pack (only if you choose it)", usd=38, est=True,
              main="[Amazon ASIN B0D266RKY6](https://www.amazon.com/dp/B0D266RKY6), about USD 38 for four (the founder's search)",
              conf=R11 + ": the ASIN is the most likely match of the founder's description, UNCONFIRMED; send the lead the link you saw (brief 10.25 item 3)",
              alt="none", check="**Use it only if all three ruler checks pass** (order guide, gate M): (a) the shaft end out of the bell is 1.5 mm thick; (b) the bell face has two threaded M2 holes 5 mm apart; (c) the base has four M2 holes on a 12 mm square. Then fit 1.0 mm of M2 washers (line 8) between base and hat and M2 x 5 base screws (line 6b)",
              url="https://www.amazon.com/dp/B0D266RKY6", alt_url="", spec="2004 Plus 1800KV 4-pack (different motor)", optional=True))
OLD = {}


def keep(no, **over):
    d = dict(OLD[no])
    d.update(over)
    L.append(d)


def load_old():
    """Lines kept from the R11 list (30 Nov): md cells and csv fields of the current files (read before they are rewritten)."""
    md = open(os.path.join(HERE, "PURCHASE_LIST.md")).read().split("\n")
    rows = {r["no"]: r for r in csv.DictReader(open(os.path.join(HERE, "purchase_list.csv")))}
    for l in md:
        if not l.startswith("| ") or l.startswith("| #") or l.startswith("| |"):
            continue
        c = [x.strip() for x in l.strip().strip("|").split(" | ")]
        if len(c) != 8 or c[0] not in rows:
            continue
        r = rows[c[0]]
        need, buy = (c[2].split(" / ") + [""])[:2]
        OLD[c[0]] = dict(no=c[0], part=c[1], need=need, buy=buy.replace("**", ""), usd=float(r["usd_line_est"]), est="est" in c[3],
                         main=c[4], conf=c[5], alt=c[6], check=c[7], url=r["exact_url"], alt_url=r["alt_url"], spec=r["part_number_or_spec"])


if os.path.exists(os.path.join(HERE, "purchase_list.csv")) and "no,part,part_number_or_spec" in open(os.path.join(HERE, "purchase_list.csv")).read(200):
    load_old()


def build():
    keep("2")
    keep("3")
    keep("3b")
    keep("4")
    # ------------------------------------------------------------------------------------------------ fasteners (McMaster-Carr)
    L.append(fl("5a", "92125A128", "M3 x 8 flat head, 18-8 stainless, head 6.0 x 1.7", 10, "key 2.0", "Head flat, 90 deg; 8 mm overall on the ruler; runs into a top-ring boss by hand"))
    L.append(fl("5b", "92855A309", "M3 x 8 low-profile socket head, 18-8 stainless, head 5.5 x 2.0", 12, "key 2.0", "Head clearly lower than line 5c's (2 mm against 3 mm)"))
    L.append(fl("5c", "91292A112", "M3 x 8 socket head cap screw, 18-8 stainless, head 5.5 x 3.0", 10, "key 2.5", "8 mm under the head on the ruler"))
    L.append(fl("5d", "92095A177", "M3 x 5 button head, 18-8 stainless (brief 10.45 item 2)", 9, "key 2.0", "Rounded head; 5 mm under the head"))
    L.append(fl("5e", "93475A210", "M3 flat washer 3.2 x 7 x 0.5, 18-8 stainless", 5, "no key", "7 mm across; an M3 screw passes"))
    L.append(fl("5f", "92125A052", "M2 x 6 flat head, 18-8 stainless", 10, "key 1.3", "Head flat, about 4 mm across; 6 mm overall"))
    L.append(fl("5g", "94459A130", "M3 brass heat-set insert, 4.3 mm long, for a 4.0 mm hole", 16, "insert tip 92160A227", "Brass, knurled; about 4.3 mm long; sits on a 4.0 hole of the practice block without dropping in"))
    L.append(fl("5h", "94459A120", "M2 brass heat-set insert, 4.0 mm long, for a 3.3 mm hole (pack size UNCONFIRMED)", 16, "insert tip 92160A311", "Brass, knurled; about 4 mm long"))
    f = FAST["85015A46"]
    L.append(dict(no="5i", part="**McMaster-Carr 85015A46**: ball-nose spring plunger M4 x 0.7, 9 mm long, 18-8, slotted (BP-72, twist-lock detent and down-stop; flat screwdriver; guide step U12). **Take the black-oxide body if the page offers the same size in it** (the ball stays bright): the plungers' ends can be glimpsed through the air gap from a few degrees below its level (brief 10.48 item 9)",
                  need="3", buy="3 pieces, or 1 pack if sold in packs (pack size UNCONFIRMED)", usd=24, est=True, main="[McMaster-Carr 85015A46](%s)" % mc("85015A46"),
                  conf="McMaster M4 plunger table row in a search result (R13); force, travel, length and the slotted end UNCONFIRMED (brief 10.32 item 6, 10.33): **read the page before the printed parts are paid for** (VERIFICATION.md)",
                  alt="none (the twist-lock's force is designed round it)", check="M4 thread, about 9 mm long, slot at one end, ball at the other springs back when pressed on the table",
                  url=mc("85015A46"), alt_url="", spec="ball-nose spring plunger M4 x 0.7 x 9, 18-8"))
    L.append(dict(no="5j", part="**McMaster-Carr 92160A227**: heat-set insert installation tip for M3 x 0.5 inserts, 1/4 in shank (brief 10.23 item 1)",
                  need="1", buy="1", usd=22, est=True, main="[McMaster-Carr 92160A227](%s)" % mc("92160A227"),
                  conf="McMaster table row in a search result (R13 1.4); price not seen (est.). **Not needed if you buy the Preciva kit of line 31's alternate** (it has its own M3 tip)",
                  alt="the M3 tip of the line 31 alternate kit", check="Shank 6.35 mm (1/4 in) on the ruler; fits the iron's tip socket", url=mc("92160A227"), alt_url="", spec="insert tip M3, 1/4 in shank"))
    L.append(dict(no="5k", part="**McMaster-Carr 92160A311**: heat-set insert installation tip for 2-56 and M2 inserts, 1/4 in shank, plug (brief 10.23 item 1)",
                  need="1", buy="1", usd=22, est=True, main="[McMaster-Carr 92160A311](%s)" % mc("92160A311"),
                  conf="McMaster table row in a search result (R13 1.4); price not seen (est.). Not needed with the line 31 alternate kit (it has an M2 tip)",
                  alt="the M2 tip of the line 31 alternate kit", check="As line 5j", url=mc("92160A311"), alt_url="", spec="insert tip M2, 1/4 in shank"))
    # ---------------------------------------------------------------------------------------- the two stated exceptions (10.23 item 4)
    L.append(dict(no="6a", part="**Exception 1 to the one-supplier rule (brief 10.23 item 4): M3 x 6 dog-point set screw, ISO 4028, A2** (the clamp nut's lock, BP-50(lid); 1.5 mm key). No McMaster number confirmed",
                  need="1", buy="10", usd=4, est=True, main="[Accu SSD-M3-6-A2](https://accu-components.com/us/dog-point-set-screws/5161-SSD-M3-6-A2)",
                  conf="search result only (earlier job, 28 Nov: seen in stock); page not opened; price not seen (est.)", alt="any M3 x 6 dog-point (extended point) set screw, ISO 4028 / DIN 915, A2",
                  check="A plain pin about 2 mm across on one end; 6 mm long", url="https://accu-components.com/us/dog-point-set-screws/5161-SSD-M3-6-A2", alt_url="", spec="M3 x 6 ISO 4028 A2"))
    L.append(dict(no="6b", part="**Exception 2 (brief 10.23 item 4, 10.45 item 2): M2 x 4 countersunk socket, ISO 10642, A2**: four into the motor base and three through the wheel's clamp ring (seven used, the same screw). Use the motor's own screws for the base if they are M2 x 4 countersunk. **With the four-pack (line 1b): M2 x 5 for the base** (Accu SSK-M2-5-A2)",
                  need="7", buy="20 (Accu sells singles; est.)", usd=8, est=True, main="[Accu SSK-M2-4-A2, M2 x 4 socket countersunk ISO 10642 A2](https://accu-components.com/us/countersunk-socket-head-screws/5404-SSK-M2-4-A2)",
                  conf=SRCH + "; the result shows 90 deg head, 4.7 mm head, 1.3 mm socket for this family; price not seen (est.)",
                  alt="[Accu SSK-M2-5-A2 (M2 x 5, for the four-pack only)](https://accu-components.com/us/countersunk-socket-head-screws/5405-SSK-M2-5-A2)",
                  check="4 mm overall on the ruler; flat 90 deg head; the 1.3 mm key fits", url="https://accu-components.com/us/countersunk-socket-head-screws/5404-SSK-M2-4-A2",
                  alt_url="https://accu-components.com/us/countersunk-socket-head-screws/5405-SSK-M2-5-A2", spec="M2 x 4 ISO 10642 A2"))
    L.append(dict(no="6c", part="**Exception 2, continued: M2 x 3 countersunk socket, A2** (two into the motor's bell face through the hub cup). The motor's own screws first, if they are M2 x 3 countersunk",
                  need="2", buy="10", usd=6, est=True, main="[Aspen Fasteners M2-0.4 x 3 mm DIN 7991 / ISO 10642 flat head socket cap screw, A2](https://www.aspenfasteners.com/m2-0-4-x-3mm-din-7991-iso-10642-metric-flat-head-socket-cap-screws-a2-stainless-steel/)",
                  conf=SRCH + " (head 4.0 mm, 90 deg); price not seen (est.). Accu's own M2 x 3 countersunk page (SSK-M2-3-A2) was not found today",
                  alt="the motor's supplied screws (if M2 x 3 countersunk)", check="3 mm overall; flat head", url="https://www.aspenfasteners.com/m2-0-4-x-3mm-din-7991-iso-10642-metric-flat-head-socket-cap-screws-a2-stainless-steel/", alt_url="", spec="M2 x 3 DIN 7991 A2"))
    L.append(dict(
        no="8", part="**McMaster-Carr 98689A110**: M2 washer, 18-8 stainless, 2.2 x 4.5, about 0.3 thick (est.): **only** as shims if the wheel rubs (brief 10.12 item 4), or 1.0 mm stacks (three or four per screw) under the four-pack motor of line 1b",
        need="0 (12 with line 1b)", buy="1 pack of 100", usd=5, est=True, main="[McMaster-Carr 98689A110](%s), pack of 100" % mc("98689A110"),
        conf="McMaster text in a search result (R13 2.7); thickness est.; pack 100 from `bought/fasteners.py`; price not seen (est.). No McMaster M2 shim of 0.1 / 0.2 mm was found (R13)",
        alt="none", check="An M2 screw passes; stack four and read the height on the ruler (about 1.2 mm)", url=mc("98689A110"), alt_url="", spec="M2 washer 2.2 x 4.5 18-8"))
    # ---------------------------------------------------------------------------------------------------------- silicone
    keep("9")
    keep("10", part="**Silicone sheet 1/32 in (0.8 mm)**, translucent, 12 x 12 in (nut gasket G2, centring band G6, and the cartridge lips G11: four lips from one sheet)",
         need="1", buy="2", usd=30.0)
    keep("11", part="**Silicone sheet 1/16 in (1.6 mm)**, 60A, FDA, 12 x 12 in (glass seat gasket S2; the hub gasket G1 is black, line 11b)",
         alt="(none today: R11's alternate Zoro BULK-RS-S60-51 (G6260064) shows an **adhesive back and red** in today's search result: do not use it)", alt_url="")
    L.append(dict(no="11b", part="**Black silicone sheet 1/16 in (1.6 mm)**, plain back (no adhesive), 12 x 12 in, 200 C or more: the hub gasket G1 (brief 10.32 item 4; it lies on the glass outside the dome, away from food)",
                  need="1 ring", buy="1", usd=17, est=False, main="[Zoro Select silicone rubber sheet, black, 1/16 in, 50A, non-adhesive, mfr 2950B-1/16A (G714761768)](https://www.zoro.com/zoro-select-rubber-sheet-silicone-blk-2950b-116a/i/G714761768), USD 17.19",
                  conf=SRCH + ". 50A (the ruling says 60A: softer, est. no matter for a gasket clamped metal on metal); +400 F (204 C) from a second listing of the same number (Raptor Supplies); size 12 x 12 in from that listing, not from Zoro's: check it on the page",
                  alt="[McMaster-Carr 8525T41](https://www.mcmaster.com/8525T41/), high-temperature silicone 1/16 x 12 x 12 in, 60A, -80 to 450 F: **its colour was not in the search result: buy it only if the page says black**",
                  check="Black all through (cut a corner); no adhesive face; 1.6 mm (between 1/16 marks on the ruler)", url="https://www.zoro.com/zoro-select-rubber-sheet-silicone-blk-2950b-116a/i/G714761768",
                  alt_url="https://www.mcmaster.com/8525T41/", spec="black silicone 1/16 in, 12 x 12 in, non-adhesive"))
    L.append(dict(no="12", part="**Pan silicone S1: opaque RED silicone sheet 2 mm, 500 x 500 mm, 200 C or more, TWO sheets** (ring 326 mm across, bonded over the twelve rim screws; the second sheet is the spare ring for when the rim is opened; brief 10.30 item 1)",
                  need="1 ring", buy="2 sheets", usd=50, est=True,
                  main="[Amazon SOFIALXC silicone rubber sheet, red, 500 x 500 x 2 mm, -60 to 250 C, B0812YRSVZ](https://www.amazon.com/dp/B0812YRSVZ): **select red, 500 x 500, 2 mm; quantity 2**",
                  conf=R11 + "; price not seen (est. USD 25 each). **Not stated food grade.** No opaque food-grade sheet of this size at a sensible price was found (1 Dec search): brief 10.30 item 1 accepts a red high-temperature sheet without a food statement for P1 (the food cooked under P1 is not eaten)",
                  alt="Food grade, if you prefer it: [Zoro Select silicone sheet 50A, 36 x 36 in x 2 mm, red, FDA 21 CFR 177.2600, 500 F, BULK-RS-S50FDA-436 (G302585776)](https://www.zoro.com/zoro-select-silicone-sheet-50a-36x36x2mm-red-bulk-rs-s50fda-436/i/G302585776): one sheet gives four rings; price not seen today (R11 saw USD 246.99 for a 36 x 36 in Zoro sheet)",
                  check="Lay each on a printed page: the print must not show through (opaque); flat, 2 mm, a 350 mm circle fits",
                  url="https://www.amazon.com/dp/B0812YRSVZ", alt_url="https://www.zoro.com/zoro-select-silicone-sheet-50a-36x36x2mm-red-bulk-rs-s50fda-436/i/G302585776", spec="red opaque silicone 2 mm 500 x 500, two sheets"))
    keep("13", part="**Silicone sponge 1/8 in (3.2 mm)**: closed cell, 12 x 12 in, plain back, 200 C or more (the four pilaster pads BP-42)")
    keep("14")
    keep("15")
    keep("16")
    keep("17", part="**Stainless wire cloth**: 304, 40 x 40 mesh, wire 0.010 in (0.25 mm), 12 x 12 in (basket sleeve, two layers; offcuts give the eight cloth discs dia 64 of three cartridges, BP-06)")
    # ---------------------------------------------------------------------------------------------------- filter and carbon
    L.append(dict(no="18", part="**Filter media (first build, brief 10.24 item 1): 3M Filtrete MPR 1900 (MERV 13), 16 x 25 x 1 in furnace filter**; 3M lists polypropylene fibres (one listing of another size says polyester; R12): no listing says \"no glass fibre\" in words, so the lighter test of `guide/FILTER_CARTRIDGE.md` 3.2 proves it on the bench before the first cartridge; the pleated media is cut out with scissors. Charged media: cooking oil discharges it (then about a quarter to a third of the finest smoke is caught, est.)",
                  need="2 filters for 3 cartridges", buy="1 four-pack", usd=96, est=False,
                  main="[Staples, Filtrete High Performance Air Filter 16 x 25 x 1, 4-pack, 1900 MPR (product 24592649)](https://www.staples.com/filtrete-high-performance-air-filter-16-x-25-x-1-4-pack-1900-mpr/product_24592649), USD 95.79 (R12)",
                  conf="search result only (R12, 30 Nov); page not opened. Single filters were seen at USD 27 to 35 in a 1 Dec search (Walmart, Target, Lowe's; titles not all shown): two singles are enough",
                  alt="[Walmart Filtrete MPR 1900 16 x 25 x 1 (ip 55588972)](https://www.walmart.com/ip/55588972) (R12; pack size not shown)",
                  check="Label says 1900 MPR / MERV 13; the media is white or cream fibre, no glitter of glass; oven check of one pleated sample before use (FILTER_CARTRIDGE.md: 110 C for 1 h, no shrinking)",
                  url="https://www.staples.com/filtrete-high-performance-air-filter-16-x-25-x-1-4-pack-1900-mpr/product_24592649", alt_url="https://www.walmart.com/ip/55588972", spec="Filtrete MPR 1900 16x25x1"))
    L.append(dict(no="18b", part="**Filter media (product grade, brief 10.24 item 2): Fibertex Pleatex E-Flow 100S35NP0** (polyester with a nanofibre layer, glass-free by the maker's statement, about 11 Pa at 5.3 cm/s): a SAMPLE request, sent the day you order. Not needed to build the first lid. Gate before it is used hot: 24 h at 120 C in the oven",
                  need="a sample", buy="1 sample request", usd=0, est=True, main="Fibertex Nonwovens, sample request by e-mail to fibertex@fibertex.com; [data sheet (E-Flow HVAC media)](https://fibertex.com/sites/fibertex.com/files/2025-03/E-flow_HVAC%20filter%20media_0225_high.pdf)",
                  conf="maker's data sheet quoted in a search result (R12); not opened from here; price of a sample unknown (est. free)",
                  alt="Ahlstrom Flow2Save F2S-PM170 or F2S-PM180 (filtration@ahlstrom.com; [sell sheet](https://exhibitors.filtech.de/media/ahlstrom_flow2save_sell_sheet_web.pdf)). Not Ahlstrom Trinitex (glass core)",
                  check="The maker's statement of what it is made of comes with it (no glass fibre)", url="https://fibertex.com/sites/fibertex.com/files/2025-03/E-flow_HVAC%20filter%20media_0225_high.pdf",
                  alt_url="https://exhibitors.filtech.de/media/ahlstrom_flow2save_sell_sheet_web.pdf", spec="Fibertex Pleatex E-Flow 100S35NP0 sample", optional=True))
    L.append(dict(no="19", part="**Carbon, stop-gap only (brief 10.34 item 5 b): cut-to-fit activated-carbon pad**, polyester, about 3 mm, one disc dia 65.5 per cartridge until the honeycomb (line 19b) arrives. With it the smell is caught for under an hour (est.)",
                  need="3 discs", buy="1 pack", usd=15, est=True,
                  main="[Zoro All-Filters cut-to-fit carbon pad pre-filter roll, 2 pack, CP-6005 (G208375440)](https://zoro.com/all-filters-cut-to-fit-carbon-pad-pre-filter-roll-for-air-purifier-furnace-filters-air-conditioner-filters-2pk-cp-6005/i/G208375440)",
                  conf=SRCH + "; thickness and fibre not in the result (est. polyester, 2 to 5 mm); price not seen (est.)",
                  alt="GreenR3 cut-to-fit carbon pad 16 x 48 x 1/8 in (R12: a mirror of an Amazon listing; ASIN not seen)",
                  check="Black pad, no loose dust when cut with scissors; about 3 mm on the ruler", url="https://zoro.com/all-filters-cut-to-fit-carbon-pad-pre-filter-roll-for-air-purifier-furnace-filters-air-conditioner-filters-2pk-cp-6005/i/G208375440",
                  alt_url="", spec="cut-to-fit carbon pad"))
    L.append(dict(no="19b", part="**Carbon (brief 10.34 item 5 b): mineral-bonded honeycomb activated carbon, discs dia 64.0 x 15.5 mm (-0.3/+0) cut by the maker**, about 1.5 mm cells; closed on both faces by the 40-mesh cloth discs (line 17). A sample request, sent the day you order",
                  need="1 per cartridge", buy="4 discs (3 cartridges + 1 spare)", usd=40, est=True,
                  main="KLC International, [honeycomb activated carbon](https://www.klcintl.com/air-purification-materials-honeycomb-activated-carbon-particles) (they list 100 x 100 x 20 mm blocks): ask for four discs dia 64.0 x 15.5, mineral binder, and the binder's name in writing",
                  conf="search result only (R12); page not opened; cut size, binder and delivery time UNCONFIRMED; price est.", alt="any mineral-bonded (not polymer-bonded) honeycomb carbon block cut to dia 64.0 x 15.5; no pellets, no carbon-fibre felt (brief 10.24 item 3)",
                  check="Disc 64 mm across, 15.5 mm thick on the ruler; cells open (light through them); no crumbs when tapped on paper",
                  url="https://www.klcintl.com/air-purification-materials-honeycomb-activated-carbon-particles", alt_url="", spec="honeycomb carbon disc 64.0 x 15.5, mineral binder"))
    keep("20")
    L.append(dict(no="20b", part="**Black silicone: Momentive RTV103 black, 2.8 oz (82.8 ml) tube**, acetoxy, the same family as line 20 (brief 10.49 item 2): a dot over the end of the clamp nut's lock screw at guide step L12, so that it cannot be seen through the glass, and the touch under the three plunger plugs at step U15",
                  need="2 dots and 3 touches", buy="1", usd=9, est=False,
                  main="[TestEquity, Momentive RTV103 2.8 oz (product 425-428-RTV103-2-8oz)](https://www.testequity.com/product/425-428-RTV103-2-8oz), about USD 8.71",
                  conf=SRCH + "; -60 to 204 C and black from the listings; McMaster's listing of RTV103 names FDA 21 CFR 177.2600",
                  alt="[Hisco, Momentive RTV103 black 2.8 oz (item 11885-21101)](https://www.hisco.com/Product/11885-21101), about USD 8.93",
                  check="Tube says RTV103 and black; nozzle not dried shut",
                  url="https://www.testequity.com/product/425-428-RTV103-2-8oz", alt_url="https://www.hisco.com/Product/11885-21101", spec="Momentive RTV103 black 2.8 oz"))
    keep("21", part="**Neutral silicone (pleat pack potting and beads, near boards and filter): DOWSIL 748 non-corrosive, 90 ml tube** (brief 10.24 item 4; about 12 ml per cartridge, est.)", buy="2", usd=36.0)
    keep("22")
    keep("23")
    keep("24", part="**Closed-cell silicone sponge 1/32 in (0.8 mm)**, 200 C or more, 12 x 12 in (one 53 mm disc under the battery, BP-56). Replaces the aerogel sheet (brief 10.16 item 1)")
    keep("25")
    keep("26")
    keep("27")
    keep("28")
    # --------------------------------------------------------------------------------------------------------- home printing
    keep("29", part="**TPU 95A filament, black, 1.75 mm, 1 kg**: the button M-G03 (home print is the first way, brief 10.31 item 3) and the USB-C cover M-G07 if you print it (or order both from PCBWay 3D printing, FDM TPU: their order sheets)",
         need="about 0.01 kg")
    L.append(dict(no="30", part="**PETG filament, plain WHITE (opaque), 1.75 mm, 1 kg**: the light tray M-G06 and the three window segments M-G08, home prints (brief 10.31 item 8). Not PLA (the head reaches about 64 C)",
                  need="about 0.01 kg", buy="1 spool", usd=19, est=False,
                  main="[Staples, Polymaker PETG filament 1.75 mm, 1 kg, white, PB05002 (product 24795083)](https://www.staples.com/polymaker-petg-filament-1-75mm-1kg-white-pb05002/product_24795083), USD 18.99",
                  conf=SRCH + "; stock not seen. No Amazon page came up in the search",
                  alt="[Walmart, Creality PETG 1.75 mm 1 kg, white (ip 5295006122)](https://www.walmart.com/ip/5295006122)",
                  check="Label PETG, white, 1.75 mm (or your printer's diameter); a printed 1.2 mm wall glows evenly in front of a phone torch (the bench test)",
                  url="https://www.staples.com/polymaker-petg-filament-1-75mm-1kg-white-pb05002/product_24795083", alt_url="https://www.walmart.com/ip/5295006122", spec="white PETG 1.75 mm 1 kg"))
    # ---------------------------------------------------------------------------------------------------------------- tools
    L.append(dict(no="31", part="**ONLY IF YOU DO NOT OWN ONE: plain 40 W soldering iron that takes a 1/4 in shank tip** (for the heat-set insert tips 5j and 5k; brief 10.18 item 3, 10.23 item 1)",
                  need="1", buy="1", usd=30, est=True,
                  main="[Zoro, Weller corded soldering iron kit 40 W, SP40NKUS (G205297837)](https://zoro.com/weller-corded-soldering-iron-kit-40-w-sp40nkus/i/G205297837)",
                  conf=SRCH + "; price not seen (est.). That 1/4 in insert tips fit this iron is a sellers' statement (R13 1.4), UNCONFIRMED: Weller says to use Weller tips only",
                  alt="[Amazon Preciva heat-set insert tip set with soldering iron, B0DX76CVSX](https://www.amazon.com/dp/B0DX76CVSX) (iron + M2 to M8 insert tips: then lines 5j and 5k are not needed; R11: check that an iron and a US plug are in the box)",
                  check="Iron heats; a McMaster tip (6.35 mm shank) goes into its tip socket and is held by the set screw",
                  url="https://zoro.com/weller-corded-soldering-iron-kit-40-w-sp40nkus/i/G205297837", alt_url="https://www.amazon.com/dp/B0DX76CVSX", spec="40 W iron, 1/4 in tip socket", optional=True))
    L.append(dict(no="32", part="**Metric hex key set with 1.3, 1.5, 2.0 and 2.5 mm keys** (1.3: M2 flat heads and the head's pinhole release, brief 10.35 item 4; 1.5: set screw; 2.0: rim and column screws; 2.5: collar screws). Skip it if you own those four sizes",
                  need="1 set", buy="1", usd=28, est=True,
                  main="[Lowe's, TEKTON metric hex key set, 15 pieces (item 5015632911)](https://www.lowes.com/pd/TEKTON-Assorted-Metric-15-Pieces-Hex-Key-Set/5015632911)",
                  conf=SRCH + ": the result says the set starts at 1.3 mm (1.3 to 10 mm, flat ends); **that 1.3 mm is in it is UNCONFIRMED: read the size list on the page**; about USD 28 at another seller (est.)",
                  alt="Bondhus 10-piece L-key set 1.3 to 10 mm, part BD00009 (seen at RS Australia only; a US seller not found)",
                  check="Four keys marked or measured 1.3, 1.5, 2.0, 2.5 mm; the 1.3 key fits an M2 flat head (line 5f)",
                  url="https://www.lowes.com/pd/TEKTON-Assorted-Metric-15-Pieces-Hex-Key-Set/5015632911", alt_url="", spec="metric hex keys 1.3-10 mm"))


HEAD = """# P1 purchase list: one lid (release r4, 1 December 2026)

Follows brief 10.21, 10.23 to 10.25 and the r4 design (release r4: `../docs/r4/RELEASE_r4.md`). Only what you buy for one lid and
three filter cartridges. Not on this list: everything that is ordered made (the boards from JLCPCB or PCBWay; the printed, machined and sheet parts from PCBWay, brief 10.50; the turned steel sleeves and
spacers, the practice block M-X10) and the glass dome (`glass_dome/`). Charger: **any 5 V USB-C phone charger and USB-C cable** you
already have. This file and `purchase_list.csv` are written together by `make_purchase_list.py`; the screw counts come from the model
(`../cad/p1/out/fasteners_r4.csv`). Evidence: `../research/R11_purchase_links.md` (links), `R12_food_safe_filter.md` (filter, carbon),
`R13_fasteners_inserts.md` (screws, inserts, tips).

**Read this first: how the links were checked.** Every main link is the exact product page (Amazon `/dp/<ASIN>`, the shop's item page,
the distributor's page for the exact part number, or `https://www.mcmaster.com/<part number>/`). But **no shop page could be opened from
the machine that wrote this list.** Each line was confirmed from **search-engine results only** (title, address, item number, and where
shown price, pack and stock words), which can be days old. The column "Confirmed" says exactly what was seen. **Before you pay, open
each main link and compare title, size or variant, pack size and price with the line** (`../VERIFICATION.md`, "check before you pay").
If a main link is dead or out of stock, use the alternate. Nothing on this list is called confirmed that was only seen in a search result.

**The fan motor (brief 10.25).** The design stays on the genuine **FlyFishRC Flash 2004 1800KV** (line 1, two pieces from Pyrodrone,
USA). The four-pack that an Amazon search shows first (about USD 38 for four) is very probably a different maker's "2004 Plus 1800KV"
(LANNRC / SparkHobby): same class of motor, about 1.0 mm shorter, shaft listed differently. It is line **1b, a stated option**: buy it
instead of line 1 only if you accept three ruler checks on arrival (order guide, gate M) and fitting 1.0 mm of M2 washers (line 8) and
M2 x 5 base screws (line 6b). The lead would like the link of the four-pack you saw.

**Screws (brief 10.18, 10.23):** one supplier, McMaster-Carr, one line per part number (lines 5a to 5k and 8), with the number one lid
uses, the pack and the number of packs. **Two stated exceptions** (brief 10.23 item 4, 10.45 item 2), because no McMaster number was
confirmed for them: the M3 x 6 dog-point set screw of the clamp nut (line 6a, Accu) and the short M2 countersunk screws of the motor and
the wheel's clamp ring (lines 6b and 6c; the motor's own screws first where they fit). Assortment kits, nuts and black screws are no
longer used.

Columns: **Need / buy** = how many the lid uses / how many to buy. **USD** = this line's cost; "(est.)" where the price was not seen.
**Confirmed** = how the line was checked.

@@TABLE@@

@@TOTALS@@

**Order first:** lines 1 (or 1b), 2 and 3 (motor, battery, cable); send the sample requests 18b and 19b the same day. Do the line 3 meter
check before the boards are ordered. The battery ships by ground only.

**Removed since the r3 / 30 November list (r4 no longer uses them):** line 7 (M2 countersunk kit with nuts), line 7b (four black M2 x 8
screws of the r3 head cap: the r4 cap has no screws), the M3 assortment kit and its nuts (line 5 of r3), the shim-washer set of r3 line 8
(now McMaster 98689A110), the aerogel sheet (replaced by line 24), the transparent pan sheet of line 12 (now opaque red, two sheets), the
MERV 13 / glass-fibre media of r3 (line 18 is glass-free), the "light ring material" placeholder (line 30 is now white PETG). Old list:
`old/PURCHASE_LIST.md`.

**Changed on 1 December (release r4):** lines 5a to 5k, 6a to 6c and 8 written from the model's fastener table (the fan-board screws are
92095A177 with washers 93475A210, brief 10.45 item 2); lines 11b (black G1 sheet), 12 (red, two sheets), 18, 18b, 19, 19b, 30, 31, 32
new or rewritten with today's searches; line 10 buys two sheets (cartridge lips); line 21 buys two tubes (cartridge potting); line 11's
alternate withdrawn (it is adhesive-backed). Lines 2 to 4, 9, 13 to 17, 20, 22 to 28 are the R11 lines of 30 November, unchanged.
"""


def money(x):
    return "%d" % round(x)


def write():
    build()
    head = HEAD
    T = ["| # | Part: what to match | Need / **buy** | USD | Main link (exact page) | Confirmed | Alternate (exact page) | Check when it arrives |",
         "|---|---|---|---|---|---|---|---|"]
    for d in L:
        T.append("| %s | %s | %s / **%s** | %s%s | %s | %s | %s | %s |" % (d["no"], d["part"], d["need"], d["buy"], money(d["usd"]), " (est.)" if d["est"] else "",
                                                                       d["main"], d["conf"], d["alt"], d["check"]))
    req = sum(d["usd"] for d in L if not d.get("optional"))
    opt = {d["no"]: d["usd"] for d in L if d.get("optional")}
    T.append("| | **Total (estimate)** | | **%s** (every line but %s) | | | | |" % (money(req), ", ".join(sorted(opt))))
    tot = ["**Totals (recomputed by `make_purchase_list.py`, USD, estimates):** %s for one lid with three cartridges' materials (every line "
           "except the options); + %s if you have no soldering iron (line 31); line 1b (four-pack, %s) would replace line 1 (%s); samples "
           "18b and 19b's discs are requests (19b est. %s is counted). McMaster-Carr lines 5a to 5k and 8: %s together (est.)." % (
               money(req), money(opt.get("31", 0)), money(opt.get("1b", 0)), money(L[0]["usd"]), money([d for d in L if d["no"] == "19b"][0]["usd"]),
               money(sum(d["usd"] for d in L if d["no"].startswith("5") or d["no"] == "8")))]
    md = head.replace("@@TABLE@@", "\n".join(T)).replace("@@TOTALS@@", "\n".join(tot))
    open(os.path.join(HERE, "PURCHASE_LIST.md"), "w").write(md)
    cols = ["no", "part", "part_number_or_spec", "needed", "buy", "usd_line_est", "price_is_estimate", "optional", "exact_url", "confirmed_how", "alternate", "alt_url", "check_on_arrival"]
    with open(os.path.join(HERE, "purchase_list.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for d in L:
            w.writerow([d["no"], d["part"].replace("**", ""), d["spec"], d["need"], d["buy"], money(d["usd"]), "yes" if d["est"] else "no",
                        "yes" if d.get("optional") else "no", d["url"], d["conf"].replace("**", ""), d["alt"].replace("**", ""), d["alt_url"], d["check"].replace("**", "")])
        w.writerow(["total", "every line but the options (%s)" % ", ".join(sorted(opt)), "", "", "", money(req), "yes", "", "", "", "", "", ""])
    print("purchase list: %d lines, required total USD %s (est.), options %s" % (len(L), money(req), opt))


if __name__ == "__main__":
    write()
