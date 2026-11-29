#!/usr/bin/env python3
"""PanHalo V2: prototype shopping lists, production BOM, cost model, tooling/NRE,
funding, consumables and price verdict (document E2_bom_cost).

Run from anywhere:
    python3 analysis/cost/cost_model.py         writes docs/cost_model.json and docs/bom_prototype.csv
    python3 analysis/cost/cost_model.py --md    also prints every table used in docs/BOM_and_cost.md
    python3 analysis/cost/cost_model.py --check checks that every table in docs/BOM_and_cost.md matches (writes nothing)

Standard library only. Nothing in this file is a quote.

Status words used for every part and price:
    web-confirmed  seen in a web-scouting report this month (P01-P04, R01, R02); report named
    recalled       from a knowledge report (K-reports) or the spec draft; not checked on the web
    unverified     an estimate or inference made for this model; treat as a placeholder
    owned          the founder already has it

Main sources: docs/V2_lead_decisions.md (binding, sections 1-9), docs/V2_design_spec.md revision D3
(parts and CAD v3 masses, section 4.1), docs/V2_design_spec_draft.md section 4 (the D1 base prices,
tooling list and cost formula), cad/out_v3/mass_table.json (D3 masses), research/K12 (cost method,
freight, fees), research/K11 (certification), research/K04, K06, K08, K10, and research/P01-P04, R01, R02.

Revision of 23 Nov 2026 (D3): lead sections 8 and 9 applied. Flat mini-pleat cartridge re-costed element
by element; basket Ø148 with a flat tray; check-skirt deleted; red LEDs, load switch and a >= 3 A pack
connector added; CAD v3 masses; prototype lists per lead 9.2, 9.6 and 9.7.
"""
import csv
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT_JSON = os.path.join(ROOT, "docs", "cost_model.json")
OUT_CSV = os.path.join(ROOT, "docs", "bom_prototype.csv")
MODEL_DATE = "2026-11-23"
# Written into docs/cost_model.json (key "revision_notes") and as the last row of docs/bom_prototype.csv.
REVISION_NOTES = [
    "2026-11-23, revision for spec D3 (lead sections 8 and 9): BOM lines are the D3 parts with CAD v3 masses (lid 1,098 g); "
    "each line = spec D1 price + lead changes (new CHANGES list, table bom_changes); rim and moulded plastics re-priced by weight.",
    "Cartridge re-costed as the flat mini-pleat disc (table cartridge_elements): $2.83 / $2.00 at 1k / 10k (was $2.50 / $1.77). "
    "Basket Ø148 with a flat tray; check-skirt deleted (LSR tool -$1k); nut posts at r 58 with a locking tab; red LEDs, load switch, "
    "3 A pack connector added; cost-down MCU step now a 24-32-pin part (-$0.60).",
    "Ex-works $49.26 / $37.90 / $33.58 at 1k / 5k / 10k (was $48.51 / $37.32 / $33.04); tooling $94,000 (was $95,000); "
    "backers to fund delivery 9,575 at $89, 7,225 at $99 (were 9,350, 7,100).",
    "Prototype lists: Delta bench blower required (G0-20); donor mini-pleat panels (G0-22, unverified) and neutral-cure potting silicone "
    "(G0-23) replace the PA hot melt (G0-14) and glue gun (G0-21); 24-pixel ring (RA-21, RB-22); XT30 pack connectors; fan-supply switch "
    "(RA-46); printed wheel and Nidec motor moved to Rev B (RB-19, RB-23); outrunner + ESC sets (RB-20, P01); taller 7530 cap (RB-21); "
    "12.5 in rim-ring mould (RB-24); optional tachometer (RB-25). Total $4,623 (was $4,218).",
    "2026-11-23, consistency and safety audit: RA-46 P-MOSFET rating raised from 3 A to 8 A continuous (it carries up to about 3.4 A "
    "with the 7530, docs/electronics.md A3 Q5); no price change. G0-22 donor panels now at least 146 x 146 mm (lead 10.2 cartridge). Lead section 10 parts (stepped basket, wider cartridge, nozzle) not yet costed.",
]

# ---------------------------------------------------------------------------------------------
# 1. PROTOTYPE SHOPPING LISTS (Gate 0, Rev A, Rev B)
# ---------------------------------------------------------------------------------------------
# Fields: id, stage, item, part, vendor, url (only where a P-report gives one), unit price USD,
# qty, part_status, price_status, source, order_first, optional, category, notes.
PROTO = []


def P(pid, stage, item, part, vendor, url, price, qty, part_status, price_status, source,
      order_first=False, optional=False, category="part", notes=""):
    PROTO.append(dict(id=pid, stage=stage, item=item, part=part, vendor=vendor, url=url,
                      unit_price=float(price), qty=qty, part_status=part_status,
                      price_status=price_status, source=source, order_first=order_first,
                      optional=optional, category=category, notes=notes))


G0, RA, RB = "Gate 0", "Rev A", "Rev B"

# ---- Gate 0: filter test rig on the bench, driven by the Delta bench blower and the founder's V1 blower
# (lead D6a, 9.7, section 7). Test cartridges are discs cut from a donor mini-pleat panel (lead 9.2).
P("G0-01", G0, "Bench suction source", "Founder's V1 blower (97x33 class per P01; 12 V, 0.25 A rated)",
  "owned", "", 0, 1, "owned", "owned", "lead D6(a); P01 s3.3",
  notes="Measure the frame and wheel and read the label first (P01). Reaches the Low and Medium cold-equivalent points, not High (spec 4.4).")
P("G0-02", G0, "Bench power supply", "0-30 V, 5 A, adjustable current limit (any brand)",
  "electronics retailer", "", 55, 1, "recalled", "recalled", "K08 s8.2 P17 ($50-60)", category="instrument",
  notes="Sets the V1 blower and the Delta (G0-20) speed by voltage.")
P("G0-03", G0, "Differential pressure sensor", "Sensirion SDP810-500Pa (I2C)", "DigiKey / Mouser", "",
  35, 2, "recalled", "recalled", "K08 P16 ($30-40); K10 C7", category="instrument",
  notes="One across the filter, one across the printed orifice (flow).")
P("G0-04", G0, "Logger microcontroller", "Seeed Studio XIAO RP2040", "Seeed / DigiKey", "",
  5.40, 1, "web-confirmed", "web-confirmed", "P03 #7 (launch price; resellers $5-13)")
P("G0-05", G0, "PM sensor, upstream and downstream", "Plantower PMS5003 (or Sensirion SPS30)",
  "Adafruit / Amazon", "", 20, 2, "recalled", "recalled", "K10 C7 ($15-55)", category="instrument",
  notes="Ratio only; cheap optical sensors mis-size oil smoke (K06, K10).")
P("G0-06", G0, "Printed rig parts", "Filament (PETG or ASA) for the 100 mm duct, flat-sheet holder, ISO orifice plate, Ø140 rings and test caps for the cut discs, a printed Ø148 basket for the path test",
  "makerspace / own printer", "", 25, 1, "recalled", "recalled", "K06 A7; spec F0, F1", notes="Cold side only.")
P("G0-07", G0, "Particulate media, D3 candidate 1", "F9/E10-low wet-laid glass-microfibre media, about 1 m2 sample",
  "Ask Hollingsworth & Vose, Lydall/Alkegen or Ahlstrom for samples; else a 'glass fibre filter media' sheet (Amazon/eBay)",
  "", 40, 1, "unverified", "recalled", "K06 A7/A8 ($15-40/m2, LOW); no P02 source",
  order_first=True, notes="Sample requests can take 2-4 weeks. Confirm it is glass, not PP electret.")
P("G0-08", G0, "Particulate media, D3 candidate 2", "E10 wet-laid glass-microfibre media, about 1 m2 sample",
  "same as G0-07", "", 40, 1, "unverified", "recalled", "K06 A7 ($15-40/m2, LOW)", order_first=True)
P("G0-09", G0, "Particulate media, D3 candidate 3 (charged H12-H13 composite)",
  "Levoit Core Mini-RF compatible 3-in-1 H13 filter, 2-pack (third party); cut for media",
  "Walmart Business",
  "https://business.walmart.com/ip/2-Pack-Core-Mini-Replacement-Filter-Compatible-with-Levoit-Core-Mini-Air-Purifier-3-in-1-H13-True-HEPA-Filter/19886202195",
  19.99, 1, "web-confirmed", "web-confirmed", "P02 #1")
P("G0-10", G0, "Carbon honeycomb sample, 200 cpsi", "Activated-carbon honeycomb block 100 x 100 x 50 mm, 200 cpsi",
  "Alibaba", "https://www.alibaba.com/product-introduction/Factory-Customized-Formaldehyde-and-Odor-Removal_1601298711166.html",
  10, 2, "web-confirmed", "web-confirmed", "P02 #7 ($3/pc at 2-499; samples about $10/piece)", order_first=True,
  notes="Ask for the CTC or iodine certificate. Two Ø66 x 22 mm plugs per block.")
P("G0-11", G0, "Carbon honeycomb sample, 300 cpsi", "Activated-carbon honeycomb block 100 x 100 x 50 mm, 300 cpsi",
  "Alibaba", "https://china.org.ru/product/1600920872265", 10, 2, "web-confirmed", "web-confirmed",
  "P02 #7 (size and cpsi options)", order_first=True)
P("G0-12", G0, "Air freight for the honeycomb parcel", "Sample courier", "seller", "", 40, 1,
  "unverified", "unverified", "estimate", category="shipping")
P("G0-13", G0, "Sealing silicone (rig joints, basket band; not for potting media)", "Momentive RTV108, clear, 1 tube", "McMaster-Carr", "",
  13, 1, "web-confirmed", "recalled", "P04 #13 (part); price $10-15 recalled",
  notes="K06 audit: RTV108 is acetoxy cure, so it is not used to pot filter media (G0-23 does that).")
P("G0-15", G0, "Smoke sources", "Incense sticks, smoke pellets, smoke pen", "hardware store", "", 15, 1,
  "recalled", "recalled", "K06 C4; K10 C7")
P("G0-16", G0, "Gravimetric scale", "0.01 g pocket scale", "Amazon", "", 20, 1, "recalled", "recalled",
  "K10 C7 ($15-30)", category="instrument")
P("G0-17", G0, "Rig wiring", "Breadboard, jumpers, 4 mm silicone tubing, USB cable", "Amazon", "", 20, 1,
  "recalled", "recalled", "K08 s8.2")
P("G0-18", G0, "Fire safety (heated-oil smoke tests start here)",
  "Kitchen fire extinguisher rated for cooking oil (Class K, or B) + fire blanket", "hardware store", "",
  60, 1, "recalled", "recalled", "K11 s13.3; spec S3", category="safety")
P("G0-19", G0, "Reference media (optional)", "VXB high-efficiency MERV 13 filter material, 23 ft2 roll",
  "VXB", "https://vxb.com/products/high-efficiency-filter-material-for-custom-cut-air", 100, 1,
  "web-confirmed", "web-confirmed", "P02 #2", optional=True,
  notes="Only if no glass media sample arrives. Spec 4.4 names MERV 15; P02 found MERV 13 only.")
P("G0-20", G0, "Bench blower for the High-speed points (required, lead 9.7)", "Delta BFB1012VH-AF00 (97x33, 486 Pa, 18 W, PWM + tach)",
  "DigiKey", "https://www.digikey.hk/en/products/detail/delta-electronics/BFB1012VH-AF00/2560696",
  35, 1, "web-confirmed", "unverified", "P01 #3 (price not seen)", category="instrument",
  notes="Required: the V1 blower cannot reach the High-speed pressure (lead 9.7). 12 V, 1.5 A: run it from the bench supply.")
P("G0-22", G0, "Donor mini-pleat panels for the test cartridges (lead 9.2)",
  "Flat mini-pleat panel filter: pleat depth 10-12 mm, pitch about 2-3 mm, face at least 146 x 146 mm (one disc per square: a Ø132 field for D3, a Ø138 field in a Ø146 frame for lead section 10), glass-fibre (HEPA/EPA-type) media preferred",
  "not scouted: P02 found no panel with these numbers; look among replacement filters for small panel-type air purifiers", "",
  25, 3, "unverified", "unverified", "lead 9.2; spec 4.4, Issue 22; P02 has no suitable panel", order_first=True,
  notes="Check pleat depth and pitch with calipers before you buy more. The media may be a charged synthetic, not glass: use the discs for fit, flow and pressure, and the glass sheets (G0-07, G0-08) for efficiency (spec 4.4).")
P("G0-23", G0, "Potting silicone for the cut discs", "Neutral-cure (alkoxy or oxime) high-temperature RTV silicone, 1 tube",
  "hardware store / McMaster-Carr", "", 15, 1, "unverified", "unverified", "spec 4.4; K06 (neutral cure for filter media); not in P04",
  notes="Check the cure type and the temperature rating on the datasheet. Cure 24-48 h, then bake 2 h at 60-70 C (K06).")

# ---- Rev A: works-like mule on a metal basting-cover dome (lead section 7; fan per lead D6b; the printed
# wheel is the Rev B fan now, lead 9.7)
P("RA-01", RA, "Dome mule", "12 in round stainless basting / melting cover (e.g. Blackstone 12 in)", "Walmart",
  "walmart.com/ip/12968711060", 18, 1, "web-confirmed", "web-confirmed", "P04 #2 ($9.50-25.97 range)")
P("RA-02", RA, "Hole saw for the 92 mm hole", "3-5/8 in (92 mm) bi-metal hole saw + arbor with pilot bit",
  "hardware store", "", 45, 1, "recalled", "recalled", "spec 4.4; K10 A2 ($20-40 + $15-25 arbor)", category="tool",
  notes="Also cuts the Rev B polycarbonate dome (low speed).")
P("RA-03", RA, "Hole saw for honeycomb plugs", "2-3/4 in (70 mm) bi-metal hole saw (leaves about a 66 mm plug; check the kerf)",
  "hardware store", "", 20, 1, "recalled", "recalled", "K06 B9 (cut a core with a hole saw)", category="tool")
P("RA-04", RA, "Rim donor and weight baseline", "Walfos universal lid, tempered glass, silicone rim, fits 10/11/12 in (ASIN B087F5ZXF8)",
  "Amazon", "amazon.com/dp/B087F5ZXF8", 20, 2, "web-confirmed", "recalled", "P04 #1 (price $15-25 recalled)",
  notes="Lead 8.4: the first prototype uses an all-silicone donor rim. Take the rim off one; keep one intact (P04). Fits 10-12 in, not 12.5 in.")
P("RA-05", RA, "In-puck fan (lead D6b)", "Same Sky CBM-7530BF-150-493-22 (12 V, PWM + tach)",
  "DigiKey (search the MPN)",
  "https://sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-150-493-22",
  23, 2, "web-confirmed", "web-confirmed (sibling)", "P01 #1 (-20 sibling SGD 29.74 = about $23; no USD listing for -22)",
  notes="If -22 is not stocked, buy -150-493-20 or -140-454-20 ($13.39, P01). Reaches Low and the 3.65 L/s Medium hot, not High (spec 4.4). "
        "Rated 70 C, below the 73-78 C exhaust over a 230 C pan (spec Issue 18): treat it as a consumable mule fan.")
P("RA-06", RA, "12 V fan rail", "Pololu U3V70F12 12 V step-up regulator (#2895)", "Pololu",
  "https://www.pololu.com/product/2895", 22.95, 1, "web-confirmed", "web-confirmed", "P03 #5",
  notes="K08 audit: check VOUT with EN low. If it is not near 0 V, fit the high-side switch RA-46 (lead 9.6). Also feeds the Rev B ESC while Rev B runs tethered.")
P("RA-07", RA, "5 V rail", "Pololu U3V70F5 5 V step-up regulator (#2891)", "Pololu",
  "https://www.pololu.com/product/2891", 21.50, 1, "web-confirmed", "recalled", "P03 #4 (price $20-23 recalled)")
P("RA-08", RA, "Charger + power path", "Adafruit bq24074 USB-C charger, PID 4755", "Adafruit",
  "https://www.adafruit.com/products/4755", 14.95, 1, "web-confirmed", "web-confirmed", "P03 #3",
  notes="Replace the fixed TS resistor with the cell NTC.")
P("RA-09", RA, "Bench cell (off the stove only)", "Samsung 35E 18650, protected button top", "18650BatteryStore",
  "https://18650batterystore.com/products/samsung-35e-protected", 11.99, 1, "web-confirmed", "web-confirmed", "P03 #1",
  category="part", notes="Rated only 60 C discharge, 45 C charge: tethered bench work only.")
P("RA-10", RA, "Lead D7 cell", "Samsung 30Q 18650 (bare)", "18650BatteryStore",
  "https://www.18650batterystore.com/products/samsung-30q", 7, 2, "web-confirmed", "unverified",
  "P03 #1b (specs); price typ. $5-8 not captured",
  notes="Use only with RA-11 + TCO + 5 A fuse; on the lid only after the dummy-cell tests pass. Never solder to the cell (K08 s8.7): "
        "it goes in the RA-13 holder. Store and carry bare cells in a plastic case, never loose.")
P("RA-11", RA, "Cell protection for the 30Q", "1S protection board, over-current trip 5-6 A or more, UV 2.8 V (not a DW01 + single-8205A board)",
  "not scouted", "", 4, 2, "unverified", "unverified", "spec 5.3.1; P03 s4 item 7",
  notes="Wire it to the holder's pins. Never solder or tab it onto the cell yourself.")
P("RA-12", RA, "Dummy cell", "Aluminium 18 x 65 mm slug with an NTC or thermocouple taped on (never a dead or discharged Li-ion cell)",
  "own / makerspace scrap", "", 5, 1, "recalled", "recalled", "K08 s8.1 stage A; K11 13.3 test 3 (auditor)")
P("RA-13", RA, "Cell holder", "Keystone 1043 18650 holder, PC pin", "DigiKey 36-1043-ND",
  "https://www.digikey.com/en/products/detail/keystone-electronics/1043/2745669", 2.90, 2,
  "web-confirmed", "web-confirmed", "P03 #2", notes="Fit of a 69-70 mm protected cell not confirmed (P03, K08).")
P("RA-14", RA, "Puck microcontroller", "Seeed Studio XIAO RP2040", "Seeed / DigiKey", "", 5.40, 1,
  "web-confirmed", "web-confirmed", "P03 #7")
P("RA-15", RA, "Exhaust NTC", "Analog Technologies ATH10K1R25 glass-bead NTC (-40 to 270 C)", "DigiKey",
  "https://www.digikey.de/en/products/detail/analog-technologies/Thermistor-ATH10K1R25/18666326", 5, 2,
  "web-confirmed", "unverified", "P03 #10 (price not captured)", notes="Use PTFE-sleeved leads in the hot path.")
P("RA-16", RA, "Cell and board NTC", "Adafruit 10 k 3950 1 % epoxy thermistor", "Adafruit / Pi Hut", "",
  4, 2, "web-confirmed", "recalled", "P03 #10 (about $4)", notes="PVC leads: keep out of the hot, greasy air.")
P("RA-17", RA, "Pack thermal cut-off", "Bourns SC72AAA resettable 72 C mini-breaker", "DigiKey",
  "https://www.digikey.ca/en/products/detail/bourns-inc/SC72AAA/9921083", 1.50, 2, "web-confirmed", "unverified",
  "P03 #11 (price not captured)")
P("RA-18", RA, "Fuse", "ATM in-line fuse holder with 3, 4 and 5 A fuses", "Amazon", "", 14, 1, "recalled", "recalled",
  "K08 s8.2 P3; K11 audit (use 5 A)")
P("RA-19", RA, "Cartridge interlock sensor", "Micropower omnipolar Hall switch, 1.65-5.5 V, open-drain, on a breakout (type as electronics.md HS1)",
  "not scouted", "", 3, 2, "unverified", "unverified", "spec 5.3.1; electronics.md A3")
P("RA-20", RA, "Interlock magnets", "K&J Magnetics N42SH disc D41SH (1/4 x 1/16 in)", "K&J Magnetics",
  "kjmagnetics.com/d41sh-neodymium-high-temp-disc-magnet", 0.32, 10, "web-confirmed", "web-confirmed", "P04 #16")
P("RA-21", RA, "Light ring (lead 9.6: 24 pixels)", "Adafruit NeoPixel ring, 24 x 5050 RGBW (65.5 mm OD)", "Adafruit",
  "https://www.adafruit.com/categories/184", 19.95, 1, "web-confirmed", "web-confirmed", "P03 #8",
  notes="8 pixels per segment; RGBW shows the white speeds, amber filter due and red faults. Cap brightness at about 10 % in firmware: "
        "24 pixels at full white can draw about 1.4 A (P03). It moves into the Rev B head while Rev B runs tethered.")
P("RA-22", RA, "Button", "Adafruit 16 mm rugged metal momentary pushbutton (PID 559)", "Adafruit",
  "https://www.adafruit.com/product/559", 6, 1, "web-confirmed", "recalled", "P03 #9 (price $5-7 recalled)")
P("RA-23", RA, "Fan power meter", "INA219 current/power breakout", "Adafruit / generic", "", 10, 1, "recalled", "recalled",
  "K08 s8.2 P8", category="instrument", notes="Needed for the constant-flow filter gauge (spec 5.3.4).")
P("RA-24", RA, "Wiring and sundries", "Silicone wire 20/22/26 AWG, XT30 pack connectors, JST-XH signal pigtails, heat-shrink, Kapton, perfboard, passives",
  "Amazon / Adafruit", "", 60, 1, "recalled", "recalled", "K08 s8.2 P13-P15",
  notes="No PVC wire near the lid. The pack connector must be rated 3 A or more: XT30, never JST-PH (lead 9.6).")
P("RA-25", RA, "Hot-side print material", "Bambu Lab PPS-CF filament, 0.75 kg (hub, nut, 7530 adapter deck; anneal)",
  "Bambu Lab / MatterHackers", "", 70, 1, "web-confirmed", "recalled", "P04 #18 (specs); price $40-90 recalled",
  notes="Not a food-contact material. Mule only.")
P("RA-26", RA, "Shell print material", "Bambu Lab PAHT-CF filament (puck shell, head, neck)", "Bambu Lab / MatterHackers", "",
  60, 1, "web-confirmed", "recalled", "P04 #18 (specs); price $40-90 recalled")
P("RA-27", RA, "Hardened nozzle (optional)", "Hardened-steel nozzle for CF filaments", "printer maker", "", 25, 1,
  "recalled", "recalled", "K10 s0 item 7", optional=True, category="tool", notes="Only if the makerspace printer lacks one.")
P("RA-28", RA, "Threaded inserts", "CNC Kitchen brass heat-set inserts, M3 standard, 100 pcs", "Prusa",
  "prusa3d.com/product/heat-set-inserts-m3-standard-100-pcs", 10.99, 1, "web-confirmed", "web-confirmed", "P04 #14")
P("RA-29", RA, "Bayonet detent", "McMaster 18-8 stainless ball-nose spring plunger, M3", "McMaster-Carr",
  "mcmaster.com/plungers/thread-size~m3", 5, 3, "web-confirmed", "recalled", "P04 #15 ($3-8 recalled)")
P("RA-30", RA, "Basket and guard blanks", "Laser-cut 0.76 mm 304: Ø148 tray disc with a 2 mm lip (lead 9.2), 11.5 mm perforated band under a plain 3 mm band (3 mm holes, 4.5 mm hex), inlet-guard disc",
  "SendCutSend", "", 45, 1, "web-confirmed", "unverified", "P04 s2 (0.76 mm thinnest 304; $39 minimum order)",
  notes="Production cup is 0.35 mm; the prototype is heavier. Join the band with RTV108 (G0-13), cure, then bake 2 h at 120-150 C before cooking under it (K09).")
P("RA-31", RA, "Flame-trap mesh", "Alcobra 304 woven wire cloth, 40 x 40 mesh, 0.010 in wire, 12 x 12 in", "Alcobra Metals",
  "alcobrametals.com/stainless/wire-cloth-mesh", 20, 1, "web-confirmed", "web-confirmed", "P04 #7 ($13.62-37.48 by size)",
  notes="0.010 in wire gives about 0.38 mm aperture; the spec's 0.18 mm wire gives 0.455 mm.")
P("RA-32", RA, "Gasket sheet", "Zoro Select FDA silicone sheet, 60A, 1/16 in x 12 x 12 in (BULK-RS-S60CLRFDA-9, Zoro item G7806539)", "Zoro",
  "", 11.65, 2, "web-confirmed", "web-confirmed",
  "P04 #8 (part BULK-RS-S60CLRFDA-9)")
P("RA-33", RA, "O-ring cord", "Zoro Select silicone round cord, 1/8 in x 5 ft, 70A", "Zoro",
  "zoro.com/zoro-select-silicone-round-cord-18-d-5-l-70a-zusa-rc-1041/i/G702586199", 4.85, 1,
  "web-confirmed", "web-confirmed", "P04 #10")
P("RA-34", RA, "Casting silicone (G1/G2 gaskets, 12.5 in rim ring)", "Smooth-On SORTA-Clear 37, 2 lb trial unit",
  "Smooth-On", "shop.smooth-on.com/sorta-clear-37", 41.29, 1, "web-confirmed", "web-confirmed", "P04 #11",
  notes="Post-cure exactly as Smooth-On specifies before any food contact. A check-skirt trial is an optional experiment only (lead 9.2).")
P("RA-35", RA, "Cartridge build consumables", "One more tube of neutral-cure potting silicone and PET scrim offcuts for four or more cut-disc cartridges", "various", "",
  20, 1, "unverified", "unverified", "spec 4.4 (cartridges x4 or more); lead 9.2")
P("RA-36", RA, "Temperature logger", "4-channel K-type thermocouple SD logger", "Amazon", "", 60, 1, "recalled", "recalled",
  "K08 ($25-90); K10 C7", category="instrument")
P("RA-37", RA, "Thermocouples", "Glass-braid K-type thermocouples, 30-36 AWG", "Amazon / Omega", "", 3, 10, "recalled", "recalled",
  "K10 C7 ($2-6 each)", category="instrument")
P("RA-38", RA, "Dome pressure sensor", "Sensirion SDP810-125Pa", "DigiKey / Mouser", "", 35, 1, "recalled", "recalled",
  "K10 C7 ($25-45)", category="instrument", notes="0.1 Pa resolution needed for -5 to -15 Pa.")
P("RA-39", RA, "Noise measurement", "miniDSP UMIK-1 USB measurement microphone + REW (free)", "miniDSP / Amazon", "",
  100, 1, "recalled", "recalled", "K10 C7 ($80-110)", category="instrument", notes="Borrow a class-2 meter if the makerspace has one.")
P("RA-40", RA, "Surface temperature", "IR thermometer", "hardware store", "", 30, 1, "recalled", "recalled", "K10 C7",
  category="instrument", notes="Put a dot of high-temperature black paint on stainless before reading.")
P("RA-41", RA, "Lithium safety", "Lithium charging bag", "Amazon", "", 10, 1, "recalled", "recalled", "K08 s8.2 P17",
  category="safety")
P("RA-42", RA, "Charging check", "USB-C in-line power meter", "Amazon", "", 15, 1, "recalled", "recalled", "K08 s8.2 P17",
  category="instrument")
P("RA-45", RA, "Air velocity (optional, lead 9.7)", "Hot-wire anemometer, Testo 405i class", "Testo / Amazon", "", 120, 1,
  "recalled", "recalled", "K10 C7 ($100-140)", optional=True, category="instrument", notes="Borrow one if you can.")
P("RA-46", RA, "Fan-supply switch (lead 9.6)", "High-side switch: logic-level P-MOSFET (at least 20 V and 8 A continuous, R_DS(on) 30 mΩ or less at V_GS -2.5 V; it carries up to about 3.4 A), small NPN or N-MOSFET gate driver and resistors, on perfboard",
  "Amazon / DigiKey (commodity; not scouted)", "", 5, 1, "unverified", "unverified", "lead 9.6; electronics.md A9 stage 1",
  notes="Makes 'off' a true off if the 12 V boost (RA-06) passes the cell voltage through with EN low. Cheap enough to fit anyway.")

# ---- Rev B: looks-like works-like unit (clear PC dome, printed puck), then glass samples (lead section 7)
P("RB-01", RB, "Clear dome (fan-on only)", "LightBulbSurplus 12013-CL clear polycarbonate dome, 12.13 in with 13.13 in flange",
  "LightBulbSurplus", "lightbulbsurplus.com/17-x-12-clear-polycarbonate-dome-lens-cover-12013-cl-flanged",
  96.61, 1, "web-confirmed", "web-confirmed", "P04 #4",
  notes="Unit 1 only. Induction/electric, fan on, pan at or below 230 C, never unattended (K10). Never use it for S2 (fan-off) or S3 (fire), never on gas.")
P("RB-02", RB, "Printed puck and head, 2 sets", "MJF PA12 dyed black: upper shell, head shell, neck, service top cap (or battery door; spec Issue 12), floating cap",
  "JLC3DP", "", 90, 2, "recalled", "recalled", "K10 C1 ($10-30 per part)", order_first=True,
  notes="Deck, cartridge cap, chimney and frame ring stay own PPS-CF prints (hot side). Add vapour smoothing if handled with oily hands.")
P("RB-03", RB, "Light guide", "Clear SLA halo light guide, three segments, sanded to opal; dividers printed or painted black", "JLC3DP / Xometry", "", 20, 2,
  "recalled", "recalled", "K10 D2 ($60-150 for 5)", order_first=True)
P("RB-04", RB, "Custom board, 5 assembled", "Ø66 4-layer board in two halves (CAD v3), JLC-assembled: BQ24075-class charger, 24-32-pin MCU, load switch in the fan supply, 12 white + 6 amber + 3 red LEDs, pack connector rated 3 A or more, 12 V boost for the ESC or the 7530",
  "JLCPCB", "", 300, 1, "recalled", "recalled", "spec 4.4; K10 D2 ($150-400 for 5)", order_first=True,
  notes="Needs the schematic and layout first; 2-3 weeks after files. Rev B runs tethered from the Rev A electronics box until it arrives (lead 9.7).")
P("RB-05", RB, "Fallback fans for the taller cap, 2 units (lead 9.7)", "Same Sky CBM-7530BF-150-493-22", "DigiKey",
  "https://sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-7530bf-150-493-22",
  23, 2, "web-confirmed", "web-confirmed (sibling)", "P01 #1",
  notes="The fallback, so Rev B never waits on the printed wheel. It cannot reach High.")
P("RB-06", RB, "Cells for 2 units", "Samsung 30Q 18650 (bare)", "18650BatteryStore",
  "https://www.18650batterystore.com/products/samsung-30q", 7, 2, "web-confirmed", "unverified", "P03 #1b")
P("RB-07", RB, "Pack protection for 2 units", "1S protection board, 5-6 A trip or more, UV 2.8 V", "not scouted", "", 4, 2,
  "unverified", "unverified", "spec 5.3.1")
P("RB-08", RB, "Pack thermal cut-off for 2 units", "Bourns SC72AAA", "DigiKey",
  "https://www.digikey.ca/en/products/detail/bourns-inc/SC72AAA/9921083", 1.50, 2, "web-confirmed", "unverified", "P03 #11")
P("RB-09", RB, "Exhaust NTC for 2 units", "Analog Technologies ATH10K1R25", "DigiKey",
  "https://www.digikey.de/en/products/detail/analog-technologies/Thermistor-ATH10K1R25/18666326", 5, 2,
  "web-confirmed", "unverified", "P03 #10")
P("RB-10", RB, "Fire cut in the motor supply", "Normally-closed bimetal thermostat, 170 C (provisional rating), 2 A DC or more",
  "not scouted", "", 4, 2, "unverified", "unverified", "spec 5.3.1 (P03 found only 65 C KSD9700 parts)",
  notes="Rating is provisional until the gas test A3.")
P("RB-11", RB, "Hall switch for 2 units", "Micropower omnipolar Hall switch, 1.65-5.5 V, open-drain", "not scouted", "", 3, 2,
  "unverified", "unverified", "spec 5.3.1; electronics.md A3")
P("RB-12", RB, "Basket, second iteration, 2 sets", "Laser-cut 0.76 mm 304 Ø148 tray with a 2 mm lip + perforated band", "SendCutSend", "", 30, 2,
  "web-confirmed", "unverified", "P04 s2")
P("RB-13", RB, "OEM cartridge samples", "Flat round mini-pleat disc: Ø132 pleat field in a Ø140 comb frame, 10 mm pleats at 2.5 mm pitch, F9/E10-low glass media, "
  "potted (PU or silicone, 140 C or more) to an ember-orange PP-GF30 cap with chimney, Ø66 x 22 mm 200 cpsi honeycomb: sample fee, about 20 pieces, air freight",
  "Round H13 + carbon disc OEMs on Alibaba / Made-in-China (P02 shows a 100 x 20 mm disc)", "", 400, 1, "unverified", "unverified",
  "P02 s2 (listing band $2.98-4.50 at MOQ 100); spec 4.4, 5.2", order_first=True,
  notes="RFQ in week 0 (spec 9.4). Ask whether the frame must be flame-retardant or metal (lead 9.8), and whether they can sample with printed or machined caps and frames.")
P("RB-14", RB, "Tempered glass samples, factory A", "Ø280 x 3.0 mm (3.2 mm for comparison only), Ø92 polished hole, R 172 (66 mm rise) or a stock high-dome form with 62-68 mm rise (lead 8.2); 5 pcs + set-up + courier",
  "Lid factory, e.g. Chaozhou Shixing (named in P04)", "", 420, 1, "unverified", "unverified",
  "spec 4.4; K10 B4; P04 s2 ($10-30 each + $100-300 set-up + courier)", order_first=True,
  notes="RFQ week 0. Ask for written confirmation of the 92 mm hole and a quote for the Ø300 / Ø100 fallback (lead D2). "
        "3.2 mm glass with the trim band is 1,134 g (spec 4.2), over the 1,100 g limit (lead 9.8).")
P("RB-15", RB, "Tempered glass samples, factory B", "Same drawing; second factory",
  "Lid factory, e.g. Fujian Master Xiao (named in P04)", "", 420, 1, "unverified", "unverified",
  "spec 4.4; K10 B4; P04 s2", order_first=True)
P("RB-16", RB, "Grease-resistant finish (optional)", "Vapour smoothing or coating of the MJF shells", "JLC3DP / US bureau", "",
  50, 1, "recalled", "recalled", "K12 3.2.1 (+$3-8 per part)", optional=True)
P("RB-17", RB, "Basket finish (optional)", "Electropolish / bead-blast lot fee", "local plater", "", 150, 1, "recalled", "recalled",
  "K10 D2 ($100-200)", optional=True)
P("RB-18", RB, "Packaging mock-up (optional)", "Retail-look box mock-up", "local print shop", "", 100, 1, "recalled", "recalled",
  "K10 D2 ($50-150)", optional=True)
# Lead 9.7: the Rev B fan is a printed 80 mm wheel on a small outrunner with a sensorless ESC (planned route);
# a taller swap-in cap (+14 mm) for the 7530 is the fallback. Lead 9.6: prototype ring 24 pixels. Lead 9.7: 12.5 in seat ring.
P("RB-19", RB, "Rev B fan wheel (lead 9.7, planned route)", "Printed 80 mm backward-curved wheel, 7 blades, high-temp SLA or MJF PA12-GF, hub to suit the RB-20 motor",
  "JLC3DP", "", 25, 3, "recalled", "recalled", "spec 5.1; K10 C1 ($10-30); spec 4.4 ($10-40)", order_first=True,
  notes="Custom print: 7-12 days door to door. Two units plus a spare. Balance each wheel.")
P("RB-20", RB, "Rev B fan drive (lead 9.7, planned route)", "Hobby 2212-class 920 KV outrunner + 30 A sensorless ESC, lot of 4 sets",
  "eBay", "", 66.86, 1, "web-confirmed", "web-confirmed", "P01 s3.6 ($66.86 for 4 sets)",
  notes="Runs from the 12 V rail; the MCU sends a servo-PWM signal. The six-step ESC whines (P01, K04): use it for flow, pressure and heat, "
        "not for the noise sign-off. A 2212 is larger than the production motor: check it fits the puck hub. No speed output (see RB-25).")
P("RB-21", RB, "Taller swap-in cap for the 7530 fallback (lead 9.7)", "MJF PA12 dyed black upper shell, 14 mm taller, takes the CBM-7530 (RB-05)",
  "JLC3DP", "", 25, 2, "recalled", "recalled", "K10 C1 ($10-30 per part)", order_first=True,
  notes="Order it with RB-02, so Rev B never waits on the wheel.")
P("RB-22", RB, "Light ring for unit 2 (lead 9.6: 24 pixels)", "Adafruit NeoPixel ring, 24 x 5050 RGBW (65.5 mm OD)", "Adafruit",
  "https://www.adafruit.com/categories/184", 19.95, 1, "web-confirmed", "web-confirmed", "P03 #8",
  notes="Unit 1 uses RA-21. Cap brightness at about 10 % in firmware.")
P("RB-23", RB, "Bench motor for the printed wheel (optional)", "Nidec 24H brushless motor with built-in driver (e.g. 24H055M020)", "eBay",
  "https://ebay.com/itm/385896755465", 16, 2, "web-confirmed", "web-confirmed", "P01 #4 ($13.49-18.81)", optional=True,
  notes="Spins a wheel on the bench with PWM and an encoder before the outrunner is fitted (spec 4.4). Buy from two sellers; confirm the pinout from the seller's photo (P01).")
P("RB-24", RB, "12.5 in seat rim ring (lead 9.7)", "Printed PETG mould for a cast silicone rim ring (cast with RA-34)",
  "own printer / makerspace", "", 20, 1, "unverified", "unverified", "lead 9.7; spec 4.4",
  notes="The donor rims (RA-04) fit 10-12 in only. Post-cure the silicone before any food contact.")
P("RB-25", RB, "Wheel speed (optional)", "Handheld optical tachometer (reflective-tape type)", "Amazon", "", 20, 1,
  "unverified", "unverified", "estimate", optional=True, category="instrument",
  notes="The hobby ESC reports no speed; rpm is needed to compare the wheel with the fan curve.")

# China-origin prototype purchases that pay import duty now that de minimis is suspended (K12 4.4).
# RB-20 (eBay) is left out: the seller's country is not known.
PROTO_CN_IDS = {"G0-10", "G0-11", "RB-02", "RB-03", "RB-04", "RB-13", "RB-14", "RB-15", "RB-16", "RB-19", "RB-21"}
PROTO_DUTY_RATE = 0.30        # unverified: mix of HTS lines, each with Section 301 on top (K12 4.3, 4.4)
PROTO_PARCEL_FEE = 20.0       # courier customs handling per parcel, K12 4.4 ($10-30)
PROTO_PARCELS = {G0: 1, RA: 0, RB: 7}   # honeycomb; RB: MJF + tall caps, wheels, PCB, cartridges, glass A, glass B, SLA


def proto_tables():
    stages = [G0, RA, RB]
    for it in PROTO:
        it["subtotal"] = round(it["unit_price"] * it["qty"], 2)
    out = {}
    for s in stages:
        items = [i for i in PROTO if i["stage"] == s]
        req = [i for i in items if not i["optional"]]
        opt = [i for i in items if i["optional"]]
        cn_value = sum(i["subtotal"] for i in req if i["id"] in PROTO_CN_IDS)
        duty = round(PROTO_DUTY_RATE * cn_value + PROTO_PARCEL_FEE * PROTO_PARCELS[s], 2)
        parts = sum(i["subtotal"] for i in req if i["category"] in ("part", "shipping"))
        instr = sum(i["subtotal"] for i in req if i["category"] in ("instrument", "tool", "safety"))
        out[s] = dict(parts=round(parts, 2), instruments_tools_safety=round(instr, 2), duty_and_handling=duty,
                      total_required=round(parts + instr + duty, 2),
                      optional=round(sum(i["subtotal"] for i in opt), 2),
                      cn_value=round(cn_value, 2),
                      order_first=[i["id"] for i in items if i["order_first"]])
    out["Overall"] = dict(
        parts=round(sum(out[s]["parts"] for s in stages), 2),
        instruments_tools_safety=round(sum(out[s]["instruments_tools_safety"] for s in stages), 2),
        duty_and_handling=round(sum(out[s]["duty_and_handling"] for s in stages), 2),
        total_required=round(sum(out[s]["total_required"] for s in stages), 2),
        optional=round(sum(out[s]["optional"] for s in stages), 2))
    return out


# ---------------------------------------------------------------------------------------------
# 2. PRODUCTION BOM (D3 parts, spec D3 section 4.1) plus 50- and 300-unit pilot routes
# ---------------------------------------------------------------------------------------------
# Each line is a D3 part with its CAD v3 mass in grams (spec D3 4.1; cad/out_v3/mass_table.json, run of
# 08:23 UTC, D3 cartridge and basket). Line numbers follow spec D3 4.1 ("2a" is the rim trim band).
# d1_1k, d1_10k: the spec D1 4.1 ex-works component price of the line the D3 part replaces (recalled;
#   K12 method). The model price of a line = its D1 price + the lead changes listed in CHANGES below.
# c50, c300: pilot routes for the D3 part (unverified estimates built from K12 6.2/3.2, K10 D2, P01-P04).
# cn50/cn300: True if bought directly from China by the founder (pays duty at the pilot stage).
BOM = [
    dict(id=1, sub="Dome", part="Dome glass Ø280 x 3.0 mm, R 172 (66 mm rise), Ø92 polished hole, graphite frit bands",
         material="Tempered soda-lime float; cut, edge, drill, frit, bend on a stock high-dome form, temper", mass=541.41,
         d1_1k=3.20, d1_10k=2.40, k12="3.50 (300 mm x 4 mm)",
         anchor="P04: stock 30 cm lids $1.1-1.3, silicone-rim lids $1.6-3.0 FOB [WEB]; custom hole not quoted",
         c50=19.0, route50="Factory sample lot: about $11 a piece on the deeper form + about $8 courier share; no frit", cn50=True,
         c300=9.5, route300="Short run: about $6.50 a piece + $3 freight; frit from a soft screen", cn300=True),
    dict(id=2, sub="Dome", part="Stepped rim, 4 seats for 10-12.5 in pans (r 126-165), platinum silicone 55A, heat-stabilised, warm grey",
         material="Compression moulded, post-cured; moulded bead for the trim band", mass=94.16, d1_1k=1.90, d1_10k=1.40,
         k12="2.70 (200 g rim)", anchor="K12 3.4: $6-10 per kg finished [LOW]",
         c50=9.9, route50="HCR compression moulding from a soft aluminium tool", cn50=True,
         c300=5.2, route300="Same soft tool", cn300=True),
    dict(id="2a", sub="Dome", part="Rim trim band, brushed 304, 0.3 mm x about 19 mm, about Ø300 (baseline; not fitted in the all-silicone fallback)",
         material="Roll-form, weld, brush; held by a rolled edge over the rim's moulded bead, no adhesive (lead 9.8)", mass=45.07,
         d1_1k=0.0, d1_10k=0.0, k12="none", anchor="K12 3.3.3: stamped 304 rings $0.90-1.90 at 1k [recalled]",
         c50=10.0, route50="Laser-cut 0.3 mm 304 shim strip, rolled, spot-welded, hand-brushed", cn50=False,
         c300=5.0, route300="Same, on a rolling fixture", cn300=False),
    dict(id=3, sub="Hub and nut", part="Hub, PPS-GF40 food-contact grade", material="Injection, slides for the external thread",
         mass=34.09, d1_1k=1.10, d1_10k=0.75, k12="2.60 for collar + clamp ring (304)", anchor="none",
         c50=35.0, route50="CNC-machined from PPS stock (food-contact grade to be confirmed)", cn50=True,
         c300=4.0, route300="Soft tool with hand-loaded thread inserts", cn300=True),
    dict(id=4, sub="Hub and nut", part="Clamp nut + 6 posts (landing on the cartridge cap at r 58) + locking tab, PPS-GF40",
         material="Injection, unscrewing core", mass=22.58, d1_1k=0.70, d1_10k=0.45, k12="(in line 3)", anchor="none",
         c50=23.0, route50="CNC-machined from PPS stock", cn50=True,
         c300=3.3, route300="Soft tool with hand-loaded thread insert", cn300=True),
    dict(id=5, sub="Hub and nut", part="Glass gaskets G1, G2, LSR 50A, 1.5-2 mm thick (lead 9.8); no check-skirt (lead 9.2)",
         material="LSR moulding", mass=10.86, d1_1k=0.45, d1_10k=0.30, k12="1.00 (gasket set)", anchor="none",
         c50=2.7, route50="Cast in printed moulds (food-safe platinum casting silicone)", cn50=False,
         c300=2.0, route300="Compression plates (soft tool)", cn300=True),
    dict(id=6, sub="Basket", part="Basket cup Ø148, 304, 0.35 mm: plain 3 mm band, perforated band about 40 % open, flat tray with a 2 mm lip, hooks onto the cap skirt",
         material="Shallow draw, pierce, trim, form hooks; bead-blast, weld, electropolish, passivate (lead 9.8)", mass=55.39,
         d1_1k=2.40, d1_10k=1.70, k12="2.90 (basket)", anchor="none",
         c50=14.5, route50="Laser-cut 0.76 mm 304 tray + perforated band, rolled and welded", cn50=False,
         c300=9.8, route300="Sheet-metal shop, same route on fixtures", cn300=False),
    dict(id=7, sub="Basket", part="Flame-trap sleeve, 2 x 40-mesh 304 (0.18 mm wire), 11.5 mm tall", material="Cut, roll, laser-weld inside the band",
         mass=8.57, d1_1k=0.70, d1_10k=0.45, k12="0.70 (mesh pad)", anchor="P04: Alcobra 40-mesh cloth $13.62-37.48 per sheet [WEB]",
         c50=3.5, route50="Cut from woven cloth, rolled, crimped", cn50=False,
         c300=1.2, route300="Same, on a fixture", cn300=False),
    dict(id=8, sub="Cartridge", part="Cartridge, fitted: flat mini-pleat disc (Ø132 field in a Ø140 comb frame, 10 mm pleats) potted to an ember-orange cap with chimney; honeycomb; LSR seals G4, G5; magnet; pouch",
         material="Filter OEM: pleat, load into the comb frame, cut round, pot to the cap skirt (PU or silicone, 140 C or more), insert honeycomb, 2K seals",
         mass=83.25, d1_1k=2.40, d1_10k=1.70, k12="1.80 each (two-cartridge line 3.60)",
         anchor="P02: round H13 + carbon discs (100 x 20 mm) listed at $2.98-4.50 at MOQ 100; honeycomb block $2 at 500+, $1 at 5k+ [WEB]",
         c50=9.5, route50="OEM sample run (MOQ about 100)", cn50=True,
         c300=5.3, route300="OEM short run with soft-tooled cap, chimney and comb frame", cn300=True),
    dict(id=9, sub="Puck", part="Puck deck + skirt + bellmouth + hooks, PBT-GF30 V-0 (PPS-GF40 if tests A3/S2 require it)", material="Injection",
         mass=25.75, d1_1k=0.90, d1_10k=0.60, k12="(6-part plastics set 4.60)", anchor="none",
         c50=8.0, route50="Own print in PPS-CF, annealed", cn50=False,
         c300=6.0, route300="Own print / print farm", cn300=False),
    dict(id=10, sub="Puck", part="Upper shell (skin, motor boss, struts, drop lip, reveal liners), PBT-GF20 V-0",
         material="Injection, VDI 24-27 texture", mass=41.22, d1_1k=0.90, d1_10k=0.60, k12="(in plastics set)", anchor="none",
         c50=16.0, route50="MJF PA12 dyed, coated (priced by volume)", cn50=True, c300=13.0, route300="MJF PA12 dyed, coated", cn300=True),
    dict(id=13, sub="Puck", part="Inlet guard (304, 0.5 mm perforated) + PET felt liners", material="Pierce; die-cut",
         mass=9.98, d1_1k=0.45, d1_10k=0.30, k12="none", anchor="none",
         c50=4.0, route50="Laser-cut sheet + hand-cut felt", cn50=False, c300=2.0, route300="Same", cn300=False),
    dict(id=14, sub="Fan", part="Fan: Ø80 backward-curved wheel + outer-rotor 5 V BLDC, balanced G2.5, rated 120 C continuous (lead 9.4)",
         material="Fan OEM, custom wheel tool", mass=31.72, d1_1k=4.50, d1_10k=3.20, k12="4.00 (75-85 mm BLDC)",
         anchor="K04: $4-7 at 1-3k [MED]; P01: catalog 7530 $9.75-10.21 at 200-600 [WEB]",
         c50=17.0, route50="Catalog Same Sky CBM-7530BF-150 in the taller cap (+14 mm, lead 9.7; P01: about $23 at 1, $14 at 200)", cn50=False,
         c300=14.0, route300="Same catalog blower at the 200-piece price (P01)", cn300=False),
    dict(id=11, sub="Grip head", part="Head shell, neck, service top cap, PBT V-0 (battery access still open, spec Issue 12)",
         material="Injection, family tool", mass=19.35, d1_1k=1.20, d1_10k=0.80, k12="(in plastics set)", anchor="none",
         c50=11.6, route50="MJF PA12 dyed, coated (priced by volume)", cn50=True, c300=8.5, route300="MJF PA12 dyed, coated", cn300=True),
    dict(id=12, sub="Grip head", part="Halo light guide, three segments with black dividers (material and flammability class open, lead 9.8) + floating cap (PBT)",
         material="Injection, polished tool", mass=4.43, d1_1k=0.50, d1_10k=0.35, k12="0.47 (light pipe)", anchor="none",
         c50=10.0, route50="Clear SLA light guide + MJF cap", cn50=False, c300=8.0, route300="Same", cn300=False),
    dict(id=15, sub="Cell pack", part="Cell pack: 18650 3.0 Ah 30Q class (75 C discharge), protection 5 A or more, 72-77 C resettable TCO, NTC, 5 A fuse, keyed latching connector rated 3 A or more (not JST-PH)",
         material="Pack house, UN 38.3 + IEC 62133-2", mass=50.0, d1_1k=3.80, d1_10k=3.00, k12="2.70 (cell + TCO, no pack)",
         anchor="K08 7.1: certified pack $3.20-5.50 (Korean/Japanese cell) [LOW-MED]",
         c50=15.5, route50="Off-the-shelf certified single-cell pack, 30Q-class, with a 3 A or larger connector, UN 38.3 + IEC 62133-2 reports on file (K11 3.2 A); TCO, NTC, fuse in the harness; not yet sourced", cn50=False,
         c300=6.7, route300="Pack house small run", cn300=True),
    dict(id=16, sub="Electronics", part="PCBA Ø66 4-layer in two halves, about 80 placements: 24-32-pin MCU, load switch in the fan supply, 12 white + 6 amber + 3 red LEDs, no accelerometer; coated, programmed, tested",
         material="SMT, conformal coat, flash, test", mass=9.0, d1_1k=6.80, d1_10k=5.00, k12="3.60 (2-layer, Chinese parts)",
         anchor="P03: BQ24075 $0.47-0.56, TPS61022 $0.86, ATtiny3217 $0.97-1.02 at 1k [WEB]; K08 7.1 $7.18 typical",
         c50=14.0, route50="JLC-assembled, Western ICs, hand-coated (12 V boost for the 7530)", cn50=True,
         c300=7.4, route300="Same board, 300-off", cn300=True),
    dict(id=17, sub="Electronics", part="Harness/FPC, glass-bead exhaust NTC, 170 C NC thermostat, Hall, grommets, screws, inserts, USB-C receptacle, G3 seal",
         material="Purchased", mass=10.88, d1_1k=1.00, d1_10k=0.70, k12="0.95 (hardware, wiring, NTC leads)", anchor="none",
         c50=12.0, route50="Catalog parts, hand-made harness", cn50=False, c300=6.0, route300="Same, kitted", cn300=False),
    dict(id=18, sub="Packaging", part="Kraft box for a Ø332 lid about 126 mm tall, pulp cradle (glass rim-supported), manual, 0.5 m USB-C cable",
         material="Print and pack vendor", mass=0, d1_1k=2.80, d1_10k=2.10, k12="2.90 + cable 0.65", anchor="none",
         c50=8.5, route50="Short-run kraft box, die-cut corrugated insert", cn50=False,
         c300=5.1, route300="Digital short-run box", cn300=False),
]
BOM.sort(key=lambda l: float(str(l["id"]).replace("a", ".5")))   # spec D3 4.1 order: 1, 2, 2a, 3 ... 18
LINE = {l["id"]: l for l in BOM}
ROUTE_1K = {1: "Lid factory, existing high-dome mould; glass jig + frit screen ($2k)",
            2: "Compression tool ($3.5k); ask whether the pilot aluminium tool can run the first 1k",
            "2a": "Blank / roll-form die, weld and brushing fixtures ($2.5k, added)",
            3: "Hub + nut family steel tool with slides ($11k)", 4: "In the hub + nut family tool (unscrewing core)",
            5: "LSR tool for G1 and G2 ($3k; no skirt cavity)", 6: "Draw / pierce / trim / hook-form dies ($9k)", 7: "Weld fixture ($1k)",
            8: "Cap + chimney + comb-frame family ($7k) + 2K seal over-mould ($3k) + honeycomb die ($2k) + round-cut, comb-loading and potting fixtures ($2k)",
            9: "Deck tool ($8k)", 10: "Upper-shell tool ($8k)", 11: "Head / neck / top-cap family ($11k)",
            12: "Own polished light-guide tool ($3k, added to the spec list)", 13: "Guard die ($1.5k)",
            14: "Custom wheel tool ($5k) + motor NRE ($3k) at the fan OEM", 15: "Pack house; pack certification (section 6.4)",
            16: "No tool; end-of-line fixtures ($3k)", 17: "No tool", 18: "Pulp cradle tool, dies, plates ($2.5k, added)"}
SHORT = {1: "Dome glass", 2: "Stepped rim", "2a": "Rim trim band", 3: "Hub", 4: "Clamp nut + posts", 5: "Glass gaskets G1/G2",
         6: "Basket cup Ø148", 7: "Flame-trap sleeve", 8: "Cartridge (flat disc, fitted)", 9: "Puck deck + skirt + bellmouth",
         10: "Upper shell", 11: "Head shell, neck, top cap", 12: "Halo light guide + cap", 13: "Inlet guard + felt",
         14: "Fan (wheel + motor)", 15: "Cell pack", 16: "PCBA", 17: "Harness, sensors, thermostat, fixings",
         18: "Packaging + cable"}
PACKAGING_MASS_G = 465   # K12 2.1 (400-450 g for a 33 cm box; recalled) + about 40 g for the larger lead-s8 box (unverified)
MASS_D1_G = 944          # spec D1 4.2, complete lid
MASS_LIMIT_G = 1100      # lead 8.6 hard limit with 3.0 mm glass
MASS_32_TRIM_G = 1134    # spec D3 4.2: 3.2 mm glass with the trim band (over the limit, lead 9.8)

# Moulded-plastic parts whose CAD v3 mass differs from their D1 allocation are re-priced at a marginal rate per
# gram (resin plus cycle time). The rate is the one the earlier section-8 estimate implied (-3 g for -$0.04 at 1k
# and -$0.03 at 10k). Unverified.
PLASTIC_PER_G = (0.0133, 0.010)
MASS_D1_LINE = {2: 76, 3: 32, 4: 16, 9: 30, 10: 25, 11: 25}   # spec D1 4.1 masses (g)


def by_mass(line_id, rate_1k, rate_10k):
    dm = LINE[line_id]["mass"] - MASS_D1_LINE[line_id]
    return round(dm * rate_1k, 2), round(dm * rate_10k, 2)


def rim_by_weight():
    """Silicone rim priced by weight against the D1 rim (K12 3.4 method), as the earlier section-8 estimate did."""
    f = LINE[2]["mass"] / MASS_D1_LINE[2] - 1
    return round(LINE[2]["d1_1k"] * f, 2), round(LINE[2]["d1_10k"] * f, 2)


# ---- Cartridge: spec D1 4.3 cost elements, and the D3 flat mini-pleat disc built up element by element (lead 9.2)
CART_ELEMENTS_D1 = [("Media (glass F9 + 2 PET scrims)", 0.30), ("Honeycomb Ø66 x 22", 0.65), ("Caps + chimney (PP-GF30)", 0.50),
                    ("Potting (PA hot melt)", 0.15), ("Seals G4/G5 (2K)", 0.20), ("Magnet N42SH", 0.05),
                    ("Assembly + test", 0.35), ("Foil pouch", 0.08)]
CART_D1_MEDIA_M2 = 0.118                       # spec D1: radial pack, 0.118 m2
CART_FIELD_M2 = 0.110                          # spec D3 5.2: Ø132 field, 0.110 m2 gross (0.099 net)
CART_PLEATED_M2 = CART_FIELD_M2 / (math.pi / 4)   # the round disc is cut from a square pleat block: the corners are waste
CART_MEDIA_RATE = 0.30 / CART_D1_MEDIA_M2      # spec D1 media price per m2 (recalled)
CART_ELEMENTS_D3 = [
    dict(element=f"Media: F9/E10-low glass + 2 PET scrims, about {CART_PLEATED_M2:.2f} m2 pleated ({CART_FIELD_M2:.3f} m2 in the Ø132 field plus the corners cut off a square pleat block)",
         d1=0.30, d3=round(CART_MEDIA_RATE * CART_PLEATED_M2, 2),
         basis=f"spec D1 rate (${CART_MEDIA_RATE:.2f}/m2: $0.30 for {CART_D1_MEDIA_M2} m2) x area", status="rate recalled; area from spec 5.2"),
    dict(element="Honeycomb Ø66 x 22, 200 cpsi", d1=0.65, d3=0.65,
         basis="spec D1; P02: 100 x 100 x 50 blocks $1-2 at volume, a plug is about 15 % of a block", status="recalled (web anchor P02)"),
    dict(element="Cap (cone and skirt) + chimney, PP-GF30, ember orange, 27 g", d1=0.50, d3=0.50,
         basis="one larger cap replaces D1's two end caps; same estimate", status="unverified"),
    dict(element="Comb frame Ø140, PP-GF30, 9 g (new part; holds the pleat spacing)", d1=0.0, d3=0.20,
         basis="K12 3.6.2: PP frame 8-12 g $0.10-0.25 at 5-10k; upper half at 1k", status="unverified (recalled band)"),
    dict(element="Perimeter potting to the cap skirt, PU or silicone rated 140 C or more, about 5 g", d1=0.15, d3=0.20,
         basis="K12 3.6.2: PU potting $0.06-0.15; high-temperature grade and dispensing added", status="unverified"),
    dict(element="Seals G4 (chimney lip), G5 (cap-skirt bead), 2K LSR", d1=0.20, d3=0.20, basis="spec D1", status="recalled"),
    dict(element="Magnet N42SH", d1=0.05, d3=0.05, basis="spec D1", status="recalled"),
    dict(element="Assembly + test: load the pleats into the combs, cut round, pot and cure, fit the honeycomb, pressure-drop check", d1=0.35, d3=0.45,
         basis="spec D1 $0.35 + $0.10 for comb loading and the potting cure", status="unverified"),
    dict(element="Foil pouch", d1=0.08, d3=0.08, basis="spec D1", status="recalled"),
]
CART_OEM_MARKUP = 2.40 / 2.28     # spec D1: OEM selling price $2.40 on $2.28 of elements at 1k
CART_10K_RATIO = 1.70 / 2.40      # spec D1: $1.70 at 10k against $2.40 at 1k
CART_D3_ELEMENTS_1K = round(sum(e["d3"] for e in CART_ELEMENTS_D3), 2)
CART_D3_1K = round(CART_D3_ELEMENTS_1K * CART_OEM_MARKUP, 2)
CART_D3_10K = round(CART_D3_1K * CART_10K_RATIO, 2)

# ---- Binding lead decisions that change the spec D1 BOM (each row changes one line; masses are in the lines).
# src: s3 = lead section 3 (controls), s8 = section 8 (founder round 2, geometry), s9 = section 9 (rulings).
_rim1, _rim10 = rim_by_weight()
_hub = by_mass(3, *PLASTIC_PER_G)
_nut = by_mass(4, *PLASTIC_PER_G)
_deck = by_mass(9, *PLASTIC_PER_G)
_shell = by_mass(10, *PLASTIC_PER_G)
_head = by_mass(11, *PLASTIC_PER_G)
CHANGES = [
    dict(src="s3", line=16, part="Lead s3: accelerometer (LIS2DH12 class) removed from the baseline",
         c1k=-0.50, c10k=-0.35, status="recalled (LIS2DH12 about $0.35-0.60 at 1k + placement)"),
    dict(src="s8", line=1, part="Lead 8.2: R 172 glass, 66 mm rise, about 11 % more glass (541 g with frit)",
         c1k=0.15, c10k=0.12, status="unverified; stock high-dome form, no new tool (K10 B4)"),
    dict(src="s8", line=2, part=f"Lead 8.4: rim r 126-165 with 4 seats; silicone {LINE[2]['mass']:.0f} g against D1's {MASS_D1_LINE[2]} g",
         c1k=_rim1, c10k=_rim10, status="unverified; priced by weight (K12 3.4)"),
    dict(src="s8", line="2a", part="Lead 8.4: brushed 304 trim band, 0.3 mm x about 19 mm, the baseline rim finish",
         c1k=1.20, c10k=0.80, status="unverified; K12 3.3.3 stamped 304 rings $0.90-1.90 at 1k + brushing"),
    dict(src="s8", line=3, part=f"Lead 8: hub {LINE[3]['mass']:.0f} g against {MASS_D1_LINE[3]} g",
         c1k=_hub[0], c10k=_hub[1], status="unverified; plastics by weight"),
    dict(src="s8", line=9, part=f"Lead 8.5: deck {LINE[9]['mass']:.0f} g against {MASS_D1_LINE[9]} g",
         c1k=_deck[0], c10k=_deck[1], status="unverified; plastics by weight"),
    dict(src="s8", line=10, part=f"Lead 8.5: upper shell {LINE[10]['mass']:.0f} g against {MASS_D1_LINE[10]} g (CAD v3 skin; spec Issue 4 may thin it)",
         c1k=_shell[0], c10k=_shell[1], status="unverified; plastics by weight"),
    dict(src="s8", line=11, part=f"Lead 8.5: head shell, neck and top cap {LINE[11]['mass']:.0f} g against {MASS_D1_LINE[11]} g",
         c1k=_head[0], c10k=_head[1], status="unverified; plastics by weight"),
    dict(src="s8", line=18, part="Lead 8.4-8.5: box for a Ø332 lid about 126 mm tall (+18 % volume)",
         c1k=0.20, c10k=0.15, status="unverified"),
    dict(src="s9", line=4, part=f"Lead 9.2, 9.8: nut posts land on the cap at r 58; locking tab; {LINE[4]['mass']:.0f} g against {MASS_D1_LINE[4]} g",
         c1k=_nut[0], c10k=_nut[1], status="unverified; plastics by weight"),
    dict(src="s9", line=5, part="Lead 9.2: check-skirt G6 deleted (about -$0.12); lead 9.8: G1, G2 1.5-2 mm thick (about +$0.04)",
         c1k=-0.08, c10k=-0.05, status="unverified; K12 3.4 gaskets $0.05-0.35 each"),
    dict(src="s9", line=6, part="Lead 9.2: Ø148 shallow cup with a flat tray (about 15 % less sheet than D1's deep cup, one forming stage fewer); lead 9.8 adds passivation",
         c1k=-0.05, c10k=-0.03, status="unverified; area-scaled"),
    dict(src="s9", line=7, part="Lead 9.2: flame-trap band 11.5 mm tall, sleeve 9 g against 13 g (about 30 % less mesh)",
         c1k=-0.10, c10k=-0.06, status="unverified; mesh is about half of the line cost"),
    dict(src="s9", line=8, part="Lead 9.2: flat mini-pleat disc, re-costed element by element (table cartridge_elements)",
         c1k=round(CART_D3_1K - LINE[8]["d1_1k"], 2), c10k=round(CART_D3_10K - LINE[8]["d1_10k"], 2),
         status="unverified build-up on spec D1 prices; see cartridge_elements"),
    dict(src="s9", line=15, part="Lead 9.6: keyed latching pack connector rated 3 A or more instead of JST-PH",
         c1k=0.12, c10k=0.09, status="unverified (pair about $0.15-0.25 against $0.05-0.08, recalled)"),
    dict(src="s9", line=16, part="Lead 9.6: three red LEDs with resistors and a driver channel",
         c1k=0.10, c10k=0.07, status="unverified allowance"),
    dict(src="s9", line=16, part="Lead 9.6: load switch in the fan supply, driven by the hardware interlock chain (load-switch IC, or P-MOSFET and gate parts)",
         c1k=0.25, c10k=0.18, status="unverified (about $0.15-0.35 at 1k, recalled)"),
]
for _l in BOM:
    _l["c1k"] = round(_l["d1_1k"] + sum(c["c1k"] for c in CHANGES if c["line"] == _l["id"]), 2)
    _l["c10k"] = round(_l["d1_10k"] + sum(c["c10k"] for c in CHANGES if c["line"] == _l["id"]), 2)
SRC_LABEL = {"s3": "Lead section 3 (controls)", "s8": "Lead section 8 (geometry)", "s9": "Lead section 9 (rulings)"}

BOX_VOLUME_FACTOR = 1.18   # lead s8: ~34 x 34 x 14.5 cm box vs K12's 33 x 33 x 13 cm (unverified)
POSTAGE_STEP = 0.75        # one more billing-weight pound on UPS/FedEx (K12 4.1 rounding; unverified)

# Cost-down at 10k (materials; spec D1 4.3) and the labour the spec script assumes with it. The MCU step is
# changed for lead 9.6 (24-32 pins): the spec's CH32V003 comes in 20 pins or fewer (recalled; spec Issue 11).
COST_DOWN = [("Motor wound for one cell + 2-5.5 V sine driver; delete the 5 V boost", 0.90),
             ("Low-cost 24-32-pin MCU instead of the ATtiny3217 class (lead 9.6; unverified saving)", 0.60),
             ("PCBA consolidation", 0.60), ("Glass second source", 0.30),
             ("Honeycomb second source", 0.20)]
COST_DOWN_LABOUR = 2.00   # v2_mass_cost.py uses $2.00 labour in the cost-down case (spec table is silent)

SUBS = ["Dome", "Hub and nut", "Basket", "Cartridge", "Puck", "Fan", "Grip head", "Electronics", "Cell pack", "Packaging"]


def lid_mass():
    return sum(l["mass"] for l in BOM)


# ---------------------------------------------------------------------------------------------
# 3. COST MODEL PARAMETERS
# ---------------------------------------------------------------------------------------------
def interp(v, pts):
    """Power-law (log-log) interpolation through (volume, value) points; extrapolates from the end segments."""
    pts = sorted(pts)
    if v <= pts[0][0]:
        (x1, y1), (x2, y2) = pts[0], pts[1]
    elif v >= pts[-1][0]:
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
    else:
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if x1 <= v <= x2:
                break
    if y1 <= 0 or y2 <= 0:
        return y1 + (y2 - y1) * (math.log(v / x1) / math.log(x2 / x1))
    return y1 * (y2 / y1) ** (math.log(v / x1) / math.log(x2 / x1))


# Contract-manufacturer route (1k / 5k / 10k): spec 4.3 at 1k and 10k, K12 6.3/App. A at 5k (recalled)
CM = {1000: dict(scrap=0.035, labour=3.00, overhead=0.15, inspection=0.50, freight=4.00 * BOX_VOLUME_FACTOR + 0.55),
      5000: dict(scrap=0.025, labour=2.60, overhead=0.12, inspection=0.18, freight=1.60 * BOX_VOLUME_FACTOR + 0.18),
      10000: dict(scrap=0.025, labour=2.20, overhead=0.10, inspection=0.15, freight=1.07 * BOX_VOLUME_FACTOR + 0.12)}
# Founder-built pilot route (50 / 300): K12 3.9 and 6.3 (recalled), adjusted for V2 (unverified)
PILOT = {50: dict(scrap=0.08, minutes=50, rate=20.0, inbound=0.06, fulfil=11.00 + POSTAGE_STEP),
         300: dict(scrap=0.05, minutes=30, rate=20.0, inbound=0.04, fulfil=11.00 + POSTAGE_STEP)}
K12_PLAN_PREMIUM = 0.11    # K12 0.1: Plan (P50) about 11 % above Target (sum of nominals)

# Tariff scenarios: duty as a share of customs value, China origin, HTS 8414.60.00 assumed. ALL UNVERIFIED.
TARIFFS = [
    ("S1", 0.10, "Policy-change low: only if Section 301 no longer applies (exclusion, or non-China origin with a 10 % baseline)"),
    ("S2", 0.25, "Section 301 List 3 alone (recalled floor for China origin); reference case in this document"),
    ("S3", 0.35, "Section 301 + an assumed 10 % general surcharge (K12 'Mid'; 2026 status unknown)"),
    ("S4", 0.55, "May-Nov 2025 level (K12 'High')"),
]
REF_RATE = 0.25
MPF_RATE, MPF_MIN, MPF_MAX, HMF_RATE = 0.003464, 33.0, 650.0, 0.00125   # K12 4.5 (recalled)
UNITS_PER_ENTRY = 5000
ASSIST_APPORTION_UNITS = 10000   # K12 4.5: apportion dutiable tooling over anticipated production

# Channels (K12 5.1-5.5, 8.2; recalled / LOW)
SHIP_CHARGED = 12.00         # crowdfunding shipping charged to the backer (K12 recommendation; not yet decided)
FULFIL_CM = 13.50 + POSTAGE_STEP + 0.30 + 0.90 * BOX_VOLUME_FACTOR   # 3PL 3.25 + postage 10.25 (+ step) + receiving 0.30 + storage
KS_RATE, KS_FIXED, PM_RATE = 0.095, 0.20, 0.01   # 5 % platform + 3 % + $0.20 processing + 1.5 % dropped; pledge manager 1 %
KS_REPLACE = 0.04            # crowdfunding: 4 % of units replaced at landed + fulfilment
DTC_RATE, DTC_FIXED, DTC_RESERVE = 0.029, 0.30, 0.06
AMZ_REFERRAL, AMZ_RETURNS, AMZ_FBA, AMZ_MISC, AMZ_TACOS = 0.15, 0.05, 8.30, 2.00, 0.15
MKT_ORGANIC, MKT_ADS = 0.10, 0.27
CAC_LOW, CAC_HIGH = 15.0, 40.0
PRICES = [79, 89, 99]
ALL_PRICES = [49, 69, 79, 89, 99]
LEAD_MIX = dict(n79=300, p79=79, p_rest=89)   # lead D8 / spec 4.3: about 300 limited at $79, the rest at $89


# ---------------------------------------------------------------------------------------------
# 4. TOOLING, SOFT TOOLING, CERTIFICATION, OTHER NRE
# ---------------------------------------------------------------------------------------------
# Hard tooling: spec D1 4.3 items ($84k, +/-30 %; less $1k for the deleted check-skirt cavity, lead 9.2), plus
# four items the spec list misses (K12 3.1.2, 7.1; lead 8.4).
# 'bridge' = an estimate of a cheaper route for a first 1-3k run (K12 3.1.1 MUD / shared-base inserts).
TOOLING_SPEC_D1 = 84000
HARD_TOOLING = [
    ("Hub + nut (family)", 11000, 7000, "spec"),
    ("Glass gaskets G1, G2 (LSR); check-skirt cavity deleted (lead 9.2)", 3000, 1000, "spec less $1k for the skirt (unverified)"),
    ("Rim (compression)", 3500, 1500, "spec"), ("Glass jig + frit screen (stock bending form)", 2000, 800, "spec"),
    ("Basket Ø148 draw / pierce / trim / hook form", 9000, 9000, "spec"), ("Flame-trap sleeve fixture", 1000, 1000, "spec"),
    ("Cartridge cap + chimney + comb frame (family)", 7000, 7000, "spec (comb frame replaces D1's second end cap)"),
    ("2K seal over-mould", 3000, 3000, "spec"),
    ("Honeycomb round die", 2000, 2000, "spec"), ("Round-cut, comb-loading and potting fixtures", 2000, 2000, "spec"),
    ("Deck", 8000, 3500, "spec"), ("Upper shell", 8000, 3500, "spec"),
    ("Head / neck / top cap / floating cap family (PBT)", 11000, 5000, "spec, light guide moved out"),
    ("Guard die", 1500, 1500, "spec"), ("Fan wheel", 5000, 5000, "spec"), ("Motor NRE", 3000, 3000, "spec"),
    ("End-of-line test fixtures (flow, rpm, leak)", 3000, 3000, "spec"),
    ("Light guide, own polished tool (opal PC cannot share a PBT family tool)", 3000, 2500, "added: K12 3.1.2 tool C"),
    ("Rim trim band: blank / roll-form die, weld and brushing fixtures (lead 8.4)", 2500, 2500, "added: K12 3.3.3 ($1-2.5k), unverified"),
    ("Packaging: pulp cradle tool, cutting dies, plates", 2500, 2500, "added: K12 7.1 nominal"),
    ("T1-T2 corrections, texture, sample shipping", 3000, 3000, "added: K12 3.1.2 nominal"),
]
TOOLING_RANGE = 0.30   # spec: +/-30 %

# Soft tooling (pilot routes). 'pays' check: (bridge price - soft-tooled price) x quantity vs tool cost.
SOFT_50 = [
    ("Rim compression mould, aluminium, single cavity", 1500, "K12 3.4 / K10 B7 ($1.5-3.5k)", "recalled"),
    ("Glass sample set-up fee (one factory)", 250, "K10 B4 / K12 3.5.3 ($150-400)", "unverified"),
    ("OEM cartridge sample set-up fee", 300, "estimate", "unverified"),
    ("Printed fixtures: basket weld jig, nut torque jig, cartridge fit gauge", 150, "estimate", "unverified"),
    ("End-of-line jig: flow against an orifice, current, both NTCs", 500, "K12 3.9.3 / 12.3 ($500-1,500)", "recalled"),
]
# The bridge (no soft tool) and soft-tooled prices come from the BOM lines' 50- and 300-unit routes.
_GASKET_LABOUR = 10 / 60 * 20.0   # 10 min of casting at $20/h
_PRINTED_SET = LINE[9]["c300"] + LINE[10]["c300"] + LINE[11]["c300"]
SOFT_300 = [  # added on top of SOFT_50 for the 300-unit run
    dict(item="Hub + nut soft tools (aluminium / MUD inserts, hand-loaded thread inserts)", cost=6000,
         bridge=LINE[3]["c50"] + LINE[4]["c50"], soft=LINE[3]["c300"] + LINE[4]["c300"], qty=300,
         basis=f"machined ${LINE[3]['c50']:.0f} + ${LINE[4]['c50']:.0f} vs soft-tooled ${LINE[3]['c300']:.2f} + ${LINE[4]['c300']:.2f}", status="unverified"),
    dict(item="Gasket compression plates (G1, G2)", cost=1000, bridge=LINE[5]["c50"] + _GASKET_LABOUR, soft=LINE[5]["c300"], qty=300,
         basis=f"cast ${LINE[5]['c50']:.2f} + 10 min labour vs ${LINE[5]['c300']:.2f}", status="recalled (K12 3.4 $300-1,200 per part)"),
    dict(item="Cartridge cap, chimney and comb-frame soft tools + cut/pot fixtures at the filter OEM", cost=3500,
         bridge=LINE[8]["c50"], soft=LINE[8]["c300"], qty=1000,
         basis=f"OEM sample-style ${LINE[8]['c50']:.2f} vs ${LINE[8]['c300']:.2f}; order about 1,000 cartridges (K12 3.6.3)", status="unverified (K12 3.6.3 $1-6k)"),
    dict(item="Basket forming and weld fixtures", cost=500, bridge=LINE[6]["c50"], soft=LINE[6]["c300"], qty=300,
         basis=f"hand-built ${LINE[6]['c50']:.2f} vs fixtured ${LINE[6]['c300']:.2f}", status="unverified"),
    dict(item="Glass frit screen + hole jig (looks-like requirement)", cost=800, bridge=0.0, soft=0.0, qty=300,
         basis="cosmetic: hides hub and gaskets; not a cost saving", status="unverified"),
    dict(item="Packaging digital-print set-up", cost=300, bridge=0.0, soft=0.0, qty=300, basis="n/a", status="unverified"),
]
NOT_SOFT_TOOLED_300 = [  # candidates that do not pay at 300
    dict(item="Light guide, aluminium injection tool", cost=2000, bridge=8.0, soft=1.0, qty=300,
         basis="SLA $8 vs moulded about $1", status="recalled (K12 3.1.1 $1.5-3.5k)"),
    dict(item="Puck and head plastics, 4 MUD tools", cost=12000, bridge=_PRINTED_SET, soft=3.9, qty=300,
         basis=f"printed set ${_PRINTED_SET:.2f} vs moulded set about $3.90 with small-run premium", status="recalled (K12 3.2.2)"),
]

# Certification and test lab (K11 sections 10, 11.2, 14; all estimates, LOW). (low, nominal, high)
CERT_CROWDFUND = [
    ("EMC pre-scan + FCC Part 15B / ICES-003 test and report", 600, 2500, 3500),
    ("Safety test report to UL 507 or IEC 60335-1/-2-31, no listing (Asian site of an international lab)", 2500, 5000, 10000),
    ("NRTL preliminary design review, before tooling", 1500, 2500, 4000),
    ("Pack-level UN 38.3 + IEC 62133-2 (custom pack; zero if the pack house supplies a certified pack)", 0, 4000, 6500),
    ("DOE battery-charger test and certification", 0, 1200, 2500),
    ("Food-contact tests on production parts (glass, 304, silicone, PPS)", 800, 1400, 2000),
    ("Chemical screens: Prop 65 (cable), RoHS on risk parts", 300, 750, 1200),
    ("Third-party performance and noise tests (needed before any published claim)", 5000, 8000, 15000),
    ("Transit test ISTA 3A", 800, 1200, 2000),
]
CERT_RETAIL_ADD = [  # extra for Amazon / retail (listing instead of a one-off report)
    ("NRTL listing US + Canada (replaces the one-off safety report)", 12000 - 2500, 18000 - 5000, 25000 - 10000),
    ("Initial factory inspection + first-year listing upkeep", 3000, 4000, 6000),
]
CERT_300 = [  # K11 11.2 (ii): lean responsible 300-unit direct sale
    ("EMC pre-scan + FCC Part 15B test and report", 600, 2500, 3500),
    ("NRTL preliminary design review", 1500, 2500, 4000),
    ("Pack-level UN 38.3 + IEC 62133-2 (custom pack)", 0, 4000, 6500),
    ("DOE battery-charger self-test and certification", 0, 500, 2500),
    ("Food-contact lab tests, US set", 500, 1250, 2000),
    ("Chemical screens", 300, 750, 1200),
    ("Claim substantiation (in-house + one third-party run)", 300, 2000, 8000),
]
# Other one-time costs (K11 11.2, K12 7.1; recalled / LOW)
PRE_CAMPAIGN_OTHER = [
    ("Company formation and basics", 300, "K11 11.2 ($150-400)"),
    ("US provisional patent, attorney-reviewed, before any V2 detail is public", 2000, "K11 11.2 ($65-4,000); lead s6"),
    ("Trademark application", 700, "K11 11.2 ($350-700)"),
    ("Pilot liability policy", 1200, "K11 10.1 ($600-2,500)"),
    ("Pilot agreement review, safety sheet", 300, "K11 11.2 ($0-600)"),
    ("Campaign video, photography, page, press kit", 12000, "K12 App. A (campaign fixed)"),
]
POST_CAMPAIGN_OTHER_CM = [
    ("Pre-production and golden samples, couriers, one factory visit", 3500, "K12 7.1 nominal"),
    ("Design patent applications", 2000, "K11 11.2 ($700-3,000)"),
    ("Non-provisional patent + freedom-to-operate letter", 15000, "K11 11.2 ($10-20k)"),
    ("Product liability $1M/$2M, first year", 5000, "K11 10.1 ($3-10k at campaign scale)"),
    ("Terms, warranty, privacy, manual review", 1500, "K11 11.2 ($500-2,500)"),
]
POST_CAMPAIGN_OTHER_300 = [
    ("Design patent application", 1500, "K11 11.2"),
    ("Product liability $1M, first year", 4000, "K11 11.2 ($2-6k)"),
    ("Terms, warranty, privacy, manual review", 1000, "K11 11.2"),
]
CONTINGENCY = 0.10
CM_MOQ = 1000   # glass, cartridge and custom-fan minimums are 1,000-3,000 (K04, K10, K12)


# ---------------------------------------------------------------------------------------------
# 5. UNIT COST ENGINE
# ---------------------------------------------------------------------------------------------
def change_sum(key, src=None, line=None):
    return sum(c[key] for c in CHANGES if (src is None or c["src"] == src) and (line is None or c["line"] == line))


def line_cost_cm(line, n):
    """Line price (D1 price + lead changes) at n units: power law between the 1k and 10k values."""
    return interp(n, [(1000, line["c1k"]), (10000, line["c10k"])])


def materials_cm(n, cost_down=False):
    m = sum(line_cost_cm(l, n) for l in BOM)
    if cost_down:
        m -= sum(c for _, c in COST_DOWN)
    return m


def cm_param(n, key):
    return interp(n, [(k, v[key]) for k, v in CM.items()])


def tooling_total(kind="spec"):
    return sum(t[1] if kind == "spec" else t[2] for t in HARD_TOOLING)


ASSIST_PER_UNIT = tooling_total() / ASSIST_APPORTION_UNITS


def cm_unit(n, rate=REF_RATE, cost_down=False, plan=False, assist=None):
    """Contract-manufacturer route: returns a dict of the waterfall per unit (USD)."""
    mat = materials_cm(n, cost_down)
    scrap_r, lab, oh, insp = cm_param(n, "scrap"), cm_param(n, "labour"), cm_param(n, "overhead"), cm_param(n, "inspection")
    if cost_down:
        lab = COST_DOWN_LABOUR
    scrap = mat * scrap_r
    overhead = (mat + scrap + lab) * oh
    exw = mat + scrap + lab + overhead + insp
    if plan:
        exw *= 1 + K12_PLAN_PREMIUM
    freight = cm_param(n, "freight")
    a = ASSIST_PER_UNIT if assist is None else assist
    value = exw * 1.01 + a
    duty = value * rate
    per_entry = min(n, UNITS_PER_ENTRY)
    mpf = min(max(MPF_RATE * value * per_entry, MPF_MIN), MPF_MAX) / per_entry
    hmf = HMF_RATE * value
    landed = exw + freight + duty + mpf + hmf
    return dict(route="CM", n=n, materials=mat, scrap=scrap, labour=lab, overhead=overhead, inspection=insp,
                exworks=exw, freight=freight, duty=duty, fees_customs=mpf + hmf, landed=landed,
                fulfil=FULFIL_CM, rate=rate)


def pilot_unit(n, rate=REF_RATE):
    p = PILOT[n]
    key = "c50" if n == 50 else "c300"
    cnk = "cn50" if n == 50 else "cn300"
    mat = sum(l[key] for l in BOM)
    cn = sum(l[key] for l in BOM if l[cnk])
    cn_ex_glass = sum(l[key] for l in BOM if l[cnk] and l["id"] != 1)
    scrap = mat * p["scrap"]
    lab = p["minutes"] / 60 * p["rate"]
    bench = mat + scrap + lab
    inbound = p["inbound"] * cn_ex_glass
    duty = rate * cn
    landed = bench + inbound + duty
    return dict(route="pilot", n=n, materials=mat, scrap=scrap, labour=lab, overhead=0.0, inspection=0.0,
                exworks=bench, freight=inbound, duty=duty, fees_customs=0.0, landed=landed,
                fulfil=p["fulfil"], rate=rate, cn_value=cn, cn_share=cn / mat)


def unit(n, rate=REF_RATE, **kw):
    return pilot_unit(n, rate) if n in PILOT else cm_unit(n, rate, **kw)


# ---------------------------------------------------------------------------------------------
# 6. CHANNEL ECONOMICS
# ---------------------------------------------------------------------------------------------
def crowdfund(price, u, mkt=MKT_ORGANIC, ship=SHIP_CHARGED):
    L, F = u["landed"], u["fulfil"]
    rev = price + ship
    platform = KS_RATE * rev + KS_FIXED
    pm = PM_RATE * price
    reserve = KS_REPLACE * (L + F)
    cm1 = rev - platform - pm - F - reserve - L
    return dict(revenue=rev, platform_payment=platform, pledge_manager=pm, fulfil=F, reserve=reserve, landed=L,
                cm_before_marketing=cm1, marketing=mkt * price, cm=cm1 - mkt * price)


def dtc(price, u, cac=CAC_LOW):
    L, F = u["landed"], u["fulfil"]
    fees = DTC_RATE * price + DTC_FIXED
    reserve = DTC_RESERVE * price
    cm1 = price - fees - reserve - F - L
    return dict(fees=fees, reserve=reserve, fulfil=F, landed=L, cm_before_marketing=cm1, cac=cac, cm=cm1 - cac)


def amazon(price, u):
    L = u["landed"]
    cm1 = price * (1 - AMZ_REFERRAL - AMZ_RETURNS) - AMZ_FBA - AMZ_MISC - L
    return dict(cm_before_marketing=cm1, ads=AMZ_TACOS * price, cm=cm1 - AMZ_TACOS * price)


def solve_price(fn, target=0.0, lo=20.0, hi=400.0):
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if fn(mid) >= target:
            hi = mid
        else:
            lo = mid
    return hi


# ---------------------------------------------------------------------------------------------
# 7. ONE-TIME COSTS, BREAK-EVEN, FUNDING
# ---------------------------------------------------------------------------------------------
def s3(rows):
    return sum(r[2] for r in rows)


def proto_total():
    return proto_tables()["Overall"]["total_required"]


def pilot50_total(rate=REF_RATE):
    return 50 * pilot_unit(50, rate)["landed"] + sum(s[1] for s in SOFT_50)


def pre_campaign(rate=REF_RATE):
    parts = dict(prototypes=proto_total(), pilot_50=pilot50_total(rate),
                 ip_legal_insurance=sum(r[1] for r in PRE_CAMPAIGN_OTHER[:-1]),
                 campaign_creative=PRE_CAMPAIGN_OTHER[-1][1])
    parts["total"] = sum(parts.values())
    return parts


def post_fixed_cm(tooling="spec", retail=False):
    tool = tooling_total(tooling)
    cert = s3(CERT_CROWDFUND) + (s3(CERT_RETAIL_ADD) if retail else 0)
    other = sum(r[1] for r in POST_CAMPAIGN_OTHER_CM)
    cont = CONTINGENCY * (tool + cert + other)
    return dict(tooling=tool, certification=cert, other_nre=other, contingency=cont, total=tool + cert + other + cont)


def post_fixed_300():
    soft = sum(s["cost"] for s in SOFT_300)
    cert = s3(CERT_300)
    other = sum(r[1] for r in POST_CAMPAIGN_OTHER_300)
    cont = CONTINGENCY * (soft + cert + other)
    return dict(tooling=soft, certification=cert, other_nre=other, contingency=cont, total=soft + cert + other + cont)


def cm_unit_at(n, rate, plan=False):
    """Unit cost for campaign sizing: held at the 1k value below the MOQ and at the 10k value above 10k."""
    return cm_unit(min(max(n, CM_MOQ), 10000), rate, plan=plan)


def campaign_cm(n, price_fn, rate, mkt=MKT_ORGANIC, plan=False, ship=SHIP_CHARGED, attach=0.0):
    """Total contribution of a campaign of n backers; price_fn(n) gives the (price, count) mix.
    attach = share of backers adding a cartridge 3-pack at the campaign add-on price."""
    u = cm_unit_at(n, rate, plan)
    total = 0.0
    for price, count in price_fn(n):
        total += crowdfund(price, u, mkt, ship)["cm"] * count
    if attach:
        total += attach * n * addon_contribution(rate)
    return total


def addon_contribution(rate):
    camp = CART["campaign_addon"]
    return camp - KS_RATE * camp - 0.05 * camp - 3 * cart_landed(CART["oem_1k"], rate) - CART["pack_box"]


def single_price(p):
    return lambda n: [(p, n)]


def lead_mix(n):
    a = min(n, LEAD_MIX["n79"])
    return [(LEAD_MIX["p79"], a), (LEAD_MIX["p_rest"], n - a)]


def breakeven(price_fn, fixed, rate, mkt=MKT_ORGANIC, plan=False, nmax=100000, step=25, ship=SHIP_CHARGED, attach=0.0):
    for n in range(CM_MOQ, nmax + 1, step):
        if campaign_cm(n, price_fn, rate, mkt, plan, ship, attach) >= fixed:
            return n
    return None


def levers():
    """Backers needed for the campaign to fund delivery (post-campaign one-time costs), one change at a time."""
    base_fixed = post_fixed_cm()["total"]
    bridge_fixed = post_fixed_cm("bridge")["total"]
    np_ = [r for r in POST_CAMPAIGN_OTHER_CM if r[0].startswith("Non-provisional")][0][1]
    defer_fixed = base_fixed - np_ * (1 + CONTINGENCY)
    combo_fixed = bridge_fixed - np_ * (1 + CONTINGENCY)
    cases = [
        ("Base: spec tooling, 25 % tariff, $12 shipping charged, 10 % marketing", base_fixed, REF_RATE, {}),
        ("+ 30 % of backers add a cartridge 3-pack ($24.99)", base_fixed, REF_RATE, dict(attach=CART["attach"])),
        (f"+ bridge tooling for the first run (about -{k(tooling_total() - tooling_total('bridge'))})", bridge_fixed, REF_RATE, {}),
        ("+ non-provisional patent deferred (-$15k; a legal decision, not advice)", defer_fixed, REF_RATE, {}),
        ("Tariff 10 % (policy change) instead of 25 %", base_fixed, 0.10, {}),
        ("All three cost levers together (add-on, bridge tooling, patent deferred)", combo_fixed, REF_RATE, dict(attach=CART["attach"])),
        ("All three + 10 % tariff", combo_fixed, 0.10, dict(attach=CART["attach"])),
        ("Stress: K12 Plan premium (+11 % ex-works)", base_fixed, REF_RATE, dict(plan=True)),
        ("Stress: free shipping (no $12 charged)", base_fixed, REF_RATE, dict(ship=0.0)),
        ("Stress: ad-driven campaign (27 % marketing)", base_fixed, REF_RATE, dict(mkt=MKT_ADS)),
        ("Stress: 35 % tariff", base_fixed, 0.35, {}),
    ]
    out = []
    for label, fixed, rate, kw in cases:
        row = dict(case=label, fixed=fixed, rate=rate)
        for tag, pf in (("89", single_price(89)), ("lead_mix", lead_mix), ("99", single_price(99))):
            row[tag] = breakeven(pf, fixed, rate, **kw)
        out.append(row)
    return out


def at_category_size(rate=REF_RATE):
    """Campaign result at the comparables' backer counts (fund-delivery basis and full basis)."""
    pre = pre_campaign(rate)["total"]
    post = post_fixed_cm()["total"]
    rows = []
    for name, n in (("Oilvent-size", 2054), ("AirHood-size", 3153)):
        for tag, pf in (("79", single_price(79)), ("89", single_price(89)), ("lead_mix", lead_mix), ("99", single_price(99))):
            c = campaign_cm(n, pf, rate)
            rows.append(dict(size=name, n=n, price=tag, contribution=c, vs_post=c - post, vs_all=c - post - pre,
                             pledged=sum(p * k_ for p, k_ in pf(n))))
    return rows


def funding_case(n, rate):
    pre = pre_campaign(rate)
    if n == 300:
        u = pilot_unit(300, rate)
        post = post_fixed_300()
    else:
        u = cm_unit(n, rate)
        post = post_fixed_cm()
    production = n * (u["exworks"])
    freight_duty = n * (u["freight"] + u["duty"] + u["fees_customs"])
    fulfil = n * u["fulfil"]
    replace = n * KS_REPLACE * (u["landed"] + u["fulfil"])
    before_delivery = pre["total"] + post["total"] + production + freight_duty
    total = before_delivery + fulfil + replace
    return dict(n=n, rate=rate, pre_campaign=pre, post_fixed=post, production=production, freight_duty=freight_duty,
                fulfil=fulfil, replacements=replace, cash_before_first_delivery=before_delivery,
                cash_to_deliver_all=total, unit=u)


def campaign_net(n, price_fn, rate, mkt=MKT_ORGANIC):
    """Net cash from pledges after platform, payment, pledge-manager fees and marketing."""
    tot = 0.0
    for price, count in price_fn(n):
        rev = price + SHIP_CHARGED
        tot += count * (rev - (KS_RATE * rev + KS_FIXED) - PM_RATE * price - mkt * price)
    return tot


# ---------------------------------------------------------------------------------------------
# 8. CONSUMABLES
# ---------------------------------------------------------------------------------------------
# Cartridge prices are the D3 flat disc of BOM line 8 (built up in section 2). Life: spec D3 5.2, about 30 cooks,
# particulate 19-37 (carbon 18-36); the tables use 19 / 30 / 37.
CART = dict(oem_1k=LINE[8]["c1k"], oem_10k=LINE[8]["c10k"], element_cost_1k=CART_D3_ELEMENTS_1K, freight=0.12, pack_box=0.30, mailer=0.10,
            pick=3.00, postage_3pack=5.00, postage_single=4.50, addon_pick=0.50, reserve=0.03,
            amz_fba_small=3.90, single=9.99, three=24.99, campaign_addon=24.99,
            cooks=30, cooks_range=(19, 37), attach=0.30)


def cart_landed(oem, rate):
    return oem * (1 + rate + HMF_RATE + MPF_RATE) + CART["freight"]


def consumables(rate=REF_RATE):
    rows = {}
    for tier, oem in (("1k tier", CART["oem_1k"]), ("10k tier", CART["oem_10k"])):
        L = cart_landed(oem, rate)
        three = CART["three"]
        dtc3 = three - (DTC_RATE * three + DTC_FIXED) - 3 * L - CART["pack_box"] - CART["pick"] - CART["postage_3pack"] - CART["reserve"] * three
        single = CART["single"]
        dtc1_alone = single - (DTC_RATE * single + DTC_FIXED) - L - CART["mailer"] - CART["pick"] - CART["postage_single"] - CART["reserve"] * single
        dtc1_addon = single - (DTC_RATE * single + DTC_FIXED) - L - CART["addon_pick"] - CART["reserve"] * single
        amz3 = three * (1 - AMZ_REFERRAL - 0.10) - CART["amz_fba_small"] - 3 * L - CART["pack_box"]
        camp = CART["campaign_addon"]
        ks_addon = camp - KS_RATE * camp - 0.05 * camp - 3 * L - CART["pack_box"]
        rows[tier] = dict(oem=oem, landed=L, dtc_3pack=dtc3, dtc_single_alone=dtc1_alone, dtc_single_addon=dtc1_addon,
                          amazon_3pack=amz3, campaign_addon_3pack=ks_addon)
    per_cook = {}
    for cooks in (CART["cooks_range"][0], CART["cooks"], CART["cooks_range"][1]):
        per_cook[cooks] = dict(single=CART["single"] / cooks, three=CART["three"] / 3 / cooks)
    per_year = {}
    for cpw in (2, 3, 4):
        for cooks in (CART["cooks_range"][0], CART["cooks"], CART["cooks_range"][1]):
            n = cpw * 52 / cooks
            per_year[(cpw, cooks)] = dict(cartridges=n, cost_3pack=n * CART["three"] / 3, cost_single=n * CART["single"])
    return dict(rows=rows, per_cook=per_cook, per_year=per_year)


# ---------------------------------------------------------------------------------------------
# 9. OUTPUT HELPERS
# ---------------------------------------------------------------------------------------------
def money(x, d=2):
    if x is None:
        return "n/a"
    s = f"{abs(x):,.{d}f}"
    return ("-$" if x < 0 else "$") + s


def k(x):
    return ("-" if x < 0 else "") + f"${abs(x) / 1000:,.0f}k"


def md(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)


VOLS = [50, 300, 1000, 5000, 10000]
VLAB = {50: "50 (pilot)", 300: "300 (pilot, soft tools)", 1000: "1k", 5000: "5k", 10000: "10k", "10kCD": "10k after cost-down"}


def all_units(rate):
    d = {v: unit(v, rate) for v in VOLS}
    d["10kCD"] = cm_unit(10000, rate, cost_down=True)
    return d


def build():
    res = {"model_date": MODEL_DATE, "status_note": "Estimates, not quotes. Every rate and price below is web-confirmed, recalled or unverified as labelled in the script."}
    res["prototype"] = dict(items=PROTO, totals=proto_tables())
    # BOM
    bom_rows = []
    for l in BOM:
        bom_rows.append(dict(id=l["id"], sub=l["sub"], part=l["part"], material=l["material"], mass_g=l["mass"],
                             d1_1k=l["d1_1k"], d1_10k=l["d1_10k"],
                             c1k=l["c1k"], c5k=round(line_cost_cm(l, 5000), 3), c10k=l["c10k"], k12_1k=l["k12"], web_anchor=l["anchor"],
                             c50=l["c50"], route50=l["route50"], cn50=l["cn50"], c300=l["c300"], route300=l["route300"], cn300=l["cn300"]))
    subs = {}
    for s in SUBS:
        ls = [l for l in BOM if l["sub"] == s]
        subs[s] = dict(mass_g=sum(l["mass"] for l in ls), c1k_spec_d1=sum(l["d1_1k"] for l in ls), c10k_spec_d1=sum(l["d1_10k"] for l in ls),
                       c1k=sum(l["c1k"] for l in ls), c10k=sum(l["c10k"] for l in ls),
                       c50=sum(l["c50"] for l in ls), c300=sum(l["c300"] for l in ls))
    res["bom"] = dict(lines=bom_rows, changes=CHANGES, subassemblies=subs,
                      change_totals={s: dict(c1k=change_sum("c1k", s), c10k=change_sum("c10k", s)) for s in ("s3", "s8", "s9")},
                      mass_lid_g=lid_mass(), mass_all_silicone_g=lid_mass() - LINE["2a"]["mass"], mass_limit_g=MASS_LIMIT_G,
                      mass_3p2_glass_trim_g=MASS_32_TRIM_G, mass_spec_d1_g=MASS_D1_G, packaging_mass_g=PACKAGING_MASS_G,
                      materials_spec_d1=dict(c1k=sum(l["d1_1k"] for l in BOM), c10k=sum(l["d1_10k"] for l in BOM)),
                      materials_model=dict(c1k=materials_cm(1000), c5k=materials_cm(5000), c10k=materials_cm(10000),
                                           c10k_cost_down=materials_cm(10000, True)),
                      cost_down=COST_DOWN,
                      cartridge=dict(elements_d1=CART_ELEMENTS_D1, elements_d3=CART_ELEMENTS_D3, elements_d3_1k=CART_D3_ELEMENTS_1K,
                                     oem_1k=CART_D3_1K, oem_10k=CART_D3_10K, pleated_m2=CART_PLEATED_M2))
    # Waterfall per volume and tariff
    wf = {}
    for name, rate, desc in TARIFFS:
        wf[name] = {str(k_): v for k_, v in all_units(rate).items()}
    res["tariff_scenarios"] = [dict(id=n, rate=r, meaning=d) for n, r, d in TARIFFS]
    res["waterfall"] = wf
    res["assist_per_unit"] = ASSIST_PER_UNIT
    # Spec reconciliation
    res["spec_reconciliation"] = dict(
        spec=dict(exw_1k=46.44, exw_10k=31.66, landed_1k_10=56.3, landed_1k_35=69.0, landed_10k_10=36.3, landed_10k_35=44.5),
        model=dict(exw_1k=cm_unit(1000)["exworks"], exw_10k=cm_unit(10000)["exworks"],
                   landed_1k_10=cm_unit(1000, 0.10)["landed"], landed_1k_35=cm_unit(1000, 0.35)["landed"],
                   landed_10k_10=cm_unit(10000, 0.10)["landed"], landed_10k_35=cm_unit(10000, 0.35)["landed"],
                   landed_1k_10_spec_assist=cm_unit(1000, 0.10, assist=4.0)["landed"],
                   landed_10k_10_spec_assist=cm_unit(10000, 0.10, assist=0.8)["landed"]))
    # Contribution
    contrib = {}
    for name, rate, _ in TARIFFS:
        us = all_units(rate)
        contrib[name] = {}
        for vk, u in us.items():
            contrib[name][str(vk)] = {str(p): dict(crowdfund=crowdfund(p, u), crowdfund_ads=crowdfund(p, u, MKT_ADS),
                                                   dtc_cac15=dtc(p, u, CAC_LOW), dtc_cac40=dtc(p, u, CAC_HIGH), amazon=amazon(p, u))
                                      for p in ALL_PRICES}
    res["contribution"] = contrib
    # One-time costs
    res["one_time"] = dict(
        hard_tooling=[dict(item=t[0], spec_or_production=t[1], bridge_1to3k=t[2], basis=t[3]) for t in HARD_TOOLING],
        hard_tooling_total=tooling_total(), hard_tooling_bridge_total=tooling_total("bridge"),
        hard_tooling_spec_only=sum(t[1] for t in HARD_TOOLING if t[3].startswith("spec")),
        soft_50=[dict(item=s[0], cost=s[1], basis=s[2], status=s[3]) for s in SOFT_50],
        soft_300=SOFT_300, not_soft_tooled_300=NOT_SOFT_TOOLED_300,
        cert_crowdfund=[dict(item=c[0], low=c[1], nominal=c[2], high=c[3]) for c in CERT_CROWDFUND],
        cert_retail_add=[dict(item=c[0], low=c[1], nominal=c[2], high=c[3]) for c in CERT_RETAIL_ADD],
        cert_300=[dict(item=c[0], low=c[1], nominal=c[2], high=c[3]) for c in CERT_300],
        pre_campaign_other=PRE_CAMPAIGN_OTHER, post_campaign_other_cm=POST_CAMPAIGN_OTHER_CM,
        post_campaign_other_300=POST_CAMPAIGN_OTHER_300,
        pre_campaign=pre_campaign(), post_fixed_cm=post_fixed_cm(), post_fixed_cm_bridge=post_fixed_cm("bridge"),
        post_fixed_cm_retail=post_fixed_cm(retail=True), post_fixed_300=post_fixed_300())
    # Break-even (CM route)
    be = {}
    for name, rate, _ in TARIFFS:
        pre = pre_campaign(rate)["total"]   # pilot units at the same tariff as the scenario (matches min_viable_campaign)
        be[name] = {}
        for label, fixed_fn in (("tooling+NRE", lambda: post_fixed_cm()["total"]),
                                ("all one-time incl. pre-campaign", lambda: post_fixed_cm()["total"] + pre),
                                ("bridge tooling, all one-time", lambda: post_fixed_cm("bridge")["total"] + pre)):
            fixed = fixed_fn()
            row = {}
            for p in ALL_PRICES:
                row[str(p)] = dict(organic=breakeven(single_price(p), fixed, rate), ads=breakeven(single_price(p), fixed, rate, MKT_ADS))
            row["lead_mix"] = dict(organic=breakeven(lead_mix, fixed, rate), ads=breakeven(lead_mix, fixed, rate, MKT_ADS))
            be[name][label] = dict(fixed=fixed, by_price=row)
    res["breakeven"] = be
    res["levers"] = levers()
    res["at_category_size"] = at_category_size()
    res["addon_contribution_per_3pack"] = addon_contribution(REF_RATE)
    # Funding
    fund = {}
    for rate in (0.25, 0.35):
        fund[str(rate)] = {}
        for n in (300, 1000, 3000):
            f = funding_case(n, rate)
            nets = {str(p): campaign_net(n, single_price(p), rate) for p in PRICES}
            nets["lead_mix"] = campaign_net(n, lead_mix, rate)
            f["campaign_net_organic"] = nets
            fund[str(rate)][str(n)] = f
    res["funding"] = fund
    # Minimum viable campaign: (a) campaign net covers all post-campaign cash; (b) also repays pre-campaign spend
    mvc = {}
    for rate in (0.25, 0.35):
        mvc[str(rate)] = {}
        for label, pf in [(str(p), single_price(p)) for p in PRICES] + [("lead_mix", lead_mix)]:
            def need(n, include_pre):
                u = cm_unit_at(n, rate)
                cash = post_fixed_cm()["total"] + n * (u["landed"] + u["fulfil"] + KS_REPLACE * (u["landed"] + u["fulfil"]))
                if include_pre:
                    cash += pre_campaign(rate)["total"]
                return cash
            out = {}
            for tag, inc in (("fund_delivery", False), ("full_breakeven", True)):
                nn = None
                for n in range(CM_MOQ, 100001, 25):
                    if campaign_net(n, pf, rate) >= need(n, inc):
                        nn = n
                        break
                if nn is None:
                    out[tag] = None
                else:
                    gross = sum((p + 0.0) * c for p, c in pf(nn))
                    out[tag] = dict(backers=nn, pledged_ex_shipping=gross, pledged_incl_shipping=gross + SHIP_CHARGED * nn)
            mvc[str(rate)][label] = out
    res["min_viable_campaign"] = mvc
    res["comparables"] = dict(
        oilvent=dict(raised=205906, backers=2054, avg=100.25, entry="$69 SEB / $75 EB", msrp=138, goal=1000, days=35,
                     outcome="Fulfilment unverified (R01 2.3)", source="R01 2.1, 11.3 [web]; P04 3.6 shows an earlier $181,951 snapshot"),
        airhood=dict(raised=391642, backers=3153, avg=124.21, entry="$99 (wired, filters)", msrp="$140-180 at launch", goal=20000,
                     days=45, outcome="Shipped; Consumer Reports tested it", source="R02 2.1, 2.3 [web]"))
    res["consumables"] = {k_: (v if k_ != "per_year" else {f"{a}/wk, {b} cooks": vv for (a, b), vv in v.items()})
                          for k_, v in consumables().items()}
    res["cartridge_elements"] = CART_ELEMENTS_D3
    # Price floors and the $79 question
    floors = {}
    for name, rate, _ in TARIFFS:
        floors[name] = {}
        for vk, u in all_units(rate).items():
            if vk in (50, 300):
                continue
            floors[name][str(vk)] = dict(
                crowdfund_20_per_backer=solve_price(lambda p: crowdfund(p, u)["cm"], 20.0),
                dtc_cac15_20pct=solve_price(lambda p: dtc(p, u, CAC_LOW)["cm"] - 0.20 * p),
                amazon_15pct=solve_price(lambda p: amazon(p, u)["cm"] - 0.15 * p))
    res["price_floors"] = floors
    res["max_landed_at_79"] = max_landed(79)
    res["max_landed_at_99"] = max_landed(99)
    res["required_exworks_at_79"] = required_exw(79)
    res["inputs"] = dict(CM=CM, PILOT=PILOT, SHIP_CHARGED=SHIP_CHARGED, FULFIL_CM=FULFIL_CM, KS_RATE=KS_RATE, PM_RATE=PM_RATE,
                         KS_REPLACE=KS_REPLACE, DTC=[DTC_RATE, DTC_FIXED, DTC_RESERVE],
                         AMAZON=[AMZ_REFERRAL, AMZ_RETURNS, AMZ_FBA, AMZ_MISC, AMZ_TACOS], MKT=[MKT_ORGANIC, MKT_ADS],
                         CAC=[CAC_LOW, CAC_HIGH], ASSIST_APPORTION_UNITS=ASSIST_APPORTION_UNITS, CM_MOQ=CM_MOQ,
                         CONTINGENCY=CONTINGENCY, K12_PLAN_PREMIUM=K12_PLAN_PREMIUM, CART=CART,
                         PLASTIC_PER_G=PLASTIC_PER_G, MASS_D1_LINE={str(k_): v for k_, v in MASS_D1_LINE.items()})
    res["revision_notes"] = REVISION_NOTES
    return res


def max_landed(price):
    """Largest landed cost each channel can carry at a price (fulfilment as modelled)."""
    def solve(fn, target):
        lo, hi = -200.0, 200.0
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if fn(mid) >= target:
                lo = mid
            else:
                hi = mid
        return lo
    u = lambda L: dict(landed=L, fulfil=FULFIL_CM)
    return dict(
        crowdfund_organic_20=solve(lambda L: crowdfund(price, u(L))["cm"], 20.0),
        crowdfund_ads_20=solve(lambda L: crowdfund(price, u(L), MKT_ADS)["cm"], 20.0),
        crowdfund_organic_0=solve(lambda L: crowdfund(price, u(L))["cm"], 0.0),
        dtc_cac15_20pct=solve(lambda L: dtc(price, u(L), CAC_LOW)["cm"], 0.20 * price),
        amazon_15pct=solve(lambda L: amazon(price, u(L))["cm"], 0.15 * price))


def required_exw(price):
    """Ex-works needed at 10k units (sea freight, standard assist) to meet each channel's floor."""
    ml = max_landed(price)
    fr = CM[10000]["freight"]
    out = {}
    for name, rate, _ in TARIFFS:
        a = ASSIST_PER_UNIT
        out[name] = {kk: (L - fr - (rate + HMF_RATE + MPF_RATE) * a) / (1 + 1.01 * (rate + HMF_RATE + MPF_RATE)) for kk, L in ml.items()}
    return out


# ---------------------------------------------------------------------------------------------
# 10. WRITE FILES AND MARKDOWN
# ---------------------------------------------------------------------------------------------
def write_csv():
    t = proto_tables()
    cols = ["stage", "id", "item", "exact_part", "vendor", "url", "unit_price_usd", "qty", "subtotal_usd",
            "part_status", "price_status", "source", "order_first", "optional", "category", "notes"]
    with open(OUT_CSV, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for it in PROTO:
            w.writerow([it["stage"], it["id"], it["item"], it["part"], it["vendor"], it["url"], f"{it['unit_price']:.2f}",
                        it["qty"], f"{it['subtotal']:.2f}", it["part_status"], it["price_status"], it["source"],
                        "ORDER FIRST" if it["order_first"] else "", "optional" if it["optional"] else "", it["category"], it["notes"]])
        for s in (G0, RA, RB):
            d = t[s]
            w.writerow([s, f"{s} DUTY", "Import duty + courier handling on China parcels", f"{int(PROTO_DUTY_RATE*100)} % of China-sourced value + ${PROTO_PARCEL_FEE:.0f} per parcel",
                        "courier", "", f"{d['duty_and_handling']:.2f}", 1, f"{d['duty_and_handling']:.2f}", "unverified", "unverified",
                        "K12 4.4 (de minimis suspended)", "", "", "shipping", ""])
            w.writerow([s, f"{s} TOTAL", "Stage total, required items", "", "", "", "", "", f"{d['total_required']:.2f}",
                        "", "", "", "", "", "total", f"optional items not included: ${d['optional']:.2f}"])
        w.writerow(["All", "OVERALL TOTAL", "All three stages, required items", "", "", "", "", "", f"{t['Overall']['total_required']:.2f}",
                    "", "", "", "", "", "total", f"optional items not included: ${t['Overall']['optional']:.2f}"])
        w.writerow(["Notes", "REVISION NOTES", " | ".join(REVISION_NOTES), "", "", "", "", "", "", "", "", "", "", "", "notes", ""])


def markdown(res):
    out = []
    A = out.append
    t = res["prototype"]["totals"]

    A("\n### TABLE status_words\n")
    A(md(["Word", "Meaning"], [
        ["web-confirmed", "Seen in a web-scouting report this month (P01 to P04, R01, R02). The report is named."],
        ["recalled", "Taken from a knowledge report (K-reports) or the spec draft. Not checked on the web."],
        ["unverified", "An estimate or inference made for this model. Treat it as a placeholder."]]))

    # --- Prototype lists
    for s in (G0, RA, RB):
        A(f"\n### TABLE proto_{s.replace(' ', '_')}\n")
        rows = []
        for it in PROTO:
            if it["stage"] != s:
                continue
            status = it["price_status"] if it["part_status"] == it["price_status"] else f"part {it['part_status']}, price {it['price_status']}"
            url = it["url"] if it["url"] else "-"
            flag = "ORDER FIRST" if it["order_first"] else ""
            if it["optional"]:
                flag = (flag + " (optional)").strip()
            rows.append([it["id"], it["item"], it["part"], it["vendor"], url, money(it["unit_price"]), it["qty"], money(it["subtotal"]),
                         f"{status}; {it['source']}", flag])
        d = t[s]
        rows.append(["", f"Import duty + handling, China parcels ({int(PROTO_DUTY_RATE*100)} % + ${PROTO_PARCEL_FEE:.0f}/parcel)", "", "", "-", "", "", money(d["duty_and_handling"]), "unverified (K12 4.4)", ""])
        rows.append(["", f"**{s} total (required)**", "", "", "", "", "", f"**{money(d['total_required'])}**", f"optional extra {money(d['optional'])}", ""])
        A(md(["ID", "Item", "Exact part", "Vendor", "URL (from P-report)", "Unit", "Qty", "Subtotal", "Status (source)", "Flag"], rows))
    A("\n### TABLE proto_totals\n")
    rows = []
    for s in (G0, RA, RB, "Overall"):
        d = t[s]
        rows.append([s, money(d["parts"], 0), money(d["instruments_tools_safety"], 0), money(d["duty_and_handling"], 0),
                     f"**{money(d['total_required'], 0)}**", money(d["optional"], 0)])
    A(md(["Stage", "Parts", "Instruments, tools, safety (reusable)", "Duty + handling", "Total (required)", "Optional extras"], rows))

    # --- Production BOM
    A("\n### TABLE bom_lines\n")
    rows = []
    for s in SUBS:
        for l in BOM:
            if l["sub"] == s:
                rows.append([s, l["id"], l["part"], l["material"], f"{l['mass']:.0f}" if l["mass"] else "-", money(l["d1_1k"]),
                             money(l["c1k"]), money(line_cost_cm(l, 5000)), money(l["c10k"]), l["k12"]])
    m1, m10 = res["bom"]["materials_model"]["c1k"], res["bom"]["materials_model"]["c10k"]
    d1t = res["bom"]["materials_spec_d1"]["c1k"]
    rows.append(["**Total**", "", "**Materials, D3 (spec D1 4.1 prices + lead sections 3, 8 and 9)**", "",
                 f"**{res['bom']['mass_lid_g']:,.0f}** (+{PACKAGING_MASS_G} packaging)", f"**{money(d1t)}**",
                 f"**{money(m1)}**", f"**{money(res['bom']['materials_model']['c5k'])}**", f"**{money(m10)}**", "36.40 (K12 base V2)"])
    A(md(["Sub-assembly", "#", "Part (D3)", "Material / process", "Mass g (CAD v3)", "Spec D1 price @1k", "$ @1k", "$ @5k (interp.)", "$ @10k", "K12 line @1k"], rows))
    A("\n### TABLE bom_changes\n")
    rows = [["Spec D1 4.1 BOM (base prices)", "", "", "recalled", f"**{money(d1t)}**", f"**{money(res['bom']['materials_spec_d1']['c10k'])}**"]]
    for src in ("s3", "s8", "s9"):
        for c in CHANGES:
            if c["src"] == src:
                rows.append([SRC_LABEL[src], c["line"], c["part"], c["status"], money(c["c1k"]), money(c["c10k"])])
        rows.append(["", "", f"**Subtotal, {SRC_LABEL[src].lower()}**", "", f"**{money(change_sum('c1k', src))}**", f"**{money(change_sum('c10k', src))}**"])
    rows.append(["**D3 materials**", "", "", "", f"**{money(m1)}**", f"**{money(m10)}**"])
    A(md(["Change", "Line", "What changed", "Status", "$ @1k", "$ @10k"], rows))
    A("\n### TABLE bom_subassemblies\n")
    rows = []
    for s in SUBS:
        d = res["bom"]["subassemblies"][s]
        rows.append([s, f"{d['mass_g']:,.0f}" if d["mass_g"] else f"({PACKAGING_MASS_G}, not in lid)", money(d["c1k"]), money(d["c10k"]),
                     f"{100 * d['c1k'] / m1:.0f} %", money(d["c50"]), money(d["c300"])])
    rows.append(["**Total**", f"**{res['bom']['mass_lid_g']:,.0f}**", f"**{money(m1)}**", f"**{money(m10)}**", "100 %",
                 f"**{money(sum(res['bom']['subassemblies'][s]['c50'] for s in SUBS))}**",
                 f"**{money(sum(res['bom']['subassemblies'][s]['c300'] for s in SUBS))}**"])
    A(md(["Sub-assembly", "Mass g", "$ @1k", "$ @10k", "Share of cost @1k", "$ @50 (pilot route)", "$ @300 (pilot route)"], rows))

    # --- Pilot routes
    A("\n### TABLE pilot_lines\n")
    rows = []
    for l in BOM:
        rows.append([l["id"], SHORT[l["id"]], money(l["c50"]), l["route50"] + (" [CN]" if l["cn50"] else ""),
                     money(l["c300"]), l["route300"] + (" [CN]" if l["cn300"] else "")])
    p50, p300 = pilot_unit(50), pilot_unit(300)
    rows.append(["", "**Materials**", f"**{money(p50['materials'])}**", f"China-bought share {100*p50['cn_share']:.0f} %",
                 f"**{money(p300['materials'])}**", f"China-bought share {100*p300['cn_share']:.0f} %"])
    A(md(["#", "Part", "$ @50", "Route at 50 (all unverified)", "$ @300", "Route at 300 (all unverified)"], rows))

    # --- Waterfall at the reference tariff
    A("\n### TABLE waterfall_ref\n")
    us = all_units(REF_RATE)
    order = [50, 300, 1000, 5000, 10000, "10kCD"]
    rows = []
    def row(lbl, key, fn=None):
        rows.append([lbl] + [money(fn(us[v]) if fn else us[v][key]) for v in order])
    row("Materials", "materials")
    row("Scrap / yield", "scrap")
    row("Labour (assembly, test, pack)", "labour")
    row("CM overhead and profit (CM route only)", "overhead")
    row("Inspection, export handling", "inspection")
    row("**Ex-works / bench cost**", "exworks")
    row("Freight (sea; pilots: inbound courier)", "freight")
    row("Duty at 25 % (incl. tooling assist)", "duty")
    row("Customs fees (MPF, HMF)", "fees_customs")
    row("**Landed, 25 % (S2)**", "landed")
    row("Fulfilment (3PL + postage; pilots self-ship)", "fulfil")
    row("Replacement / warranty reserve (4 %)", None, lambda u: KS_REPLACE * (u["landed"] + u["fulfil"]))
    row("**Delivered cost per unit, 25 %**", None, lambda u: u["landed"] + u["fulfil"] + KS_REPLACE * (u["landed"] + u["fulfil"]))
    A(md(["Per unit, USD"] + [VLAB[v] for v in order], rows))

    A("\n### TABLE landed_by_tariff\n")
    rows = []
    for name, rate, desc in TARIFFS:
        u2 = all_units(rate)
        rows.append([f"{name} ({int(rate*100)} %)"] + [money(u2[v]["landed"]) for v in order])
    rows.append(["S2 + K12 Plan premium (+11 % ex-works)", "-", "-"] + [money(cm_unit(v, REF_RATE, plan=True)["landed"]) for v in (1000, 5000, 10000)] +
                [money(cm_unit(10000, REF_RATE, cost_down=True, plan=True)["landed"])])
    A(md(["Landed per unit"] + [VLAB[v] for v in order], rows))

    A("\n### TABLE spec_reconciliation\n")
    sr = res["spec_reconciliation"]
    cs = {f"{s}_{kk}": change_sum(kk, s) for s in ("s3", "s8", "s9") for kk in ("c1k", "c10k")}
    rows = [["Ex-works 1k", "$46.4", money(sr["model"]["exw_1k"]), f"BOM: lead s3 {money(cs['s3_c1k'])}, lead s8 {money(cs['s8_c1k'])}, lead s9 {money(cs['s9_c1k'])}"],
            ["Ex-works 10k", "$31.7", money(sr["model"]["exw_10k"]), f"BOM: lead s3 {money(cs['s3_c10k'])}, lead s8 {money(cs['s8_c10k'])}, lead s9 {money(cs['s9_c10k'])}"],
            ["Landed 1k, 10 %", "$56", money(sr["model"]["landed_1k_10"]), f"BOM as above; bigger box (freight {money(CM[1000]['freight'])} vs $4.55); assist ${ASSIST_PER_UNIT:.2f}/unit vs spec $4.00"],
            ["Landed 1k, 35 %", "$69", money(sr["model"]["landed_1k_35"]), "same"],
            ["Landed 10k, 10 %", "$36", money(sr["model"]["landed_10k_10"]), f"BOM as above; freight {money(CM[10000]['freight'])} vs $1.19; assist ${ASSIST_PER_UNIT:.2f}/unit vs spec $0.80"],
            ["Landed 10k, 35 %", "$45", money(sr["model"]["landed_10k_35"]), "same"]]
    A(md(["Quantity", "Spec D1 4.3", "This model (D3)", "Why different"], rows))

    # --- Contribution, crowdfunding
    A("\n### TABLE contrib_crowdfund\n")
    rows = []
    for v in order:
        u = us[v]
        cells = []
        for p in PRICES:
            c = crowdfund(p, u)
            cells += [money(c["cm_before_marketing"]), money(c["cm"])]
        rows.append([VLAB[v]] + cells)
    hdr = ["Volume (25 % tariff)"]
    for p in PRICES:
        hdr += [f"${p}: before marketing", f"${p}: after 10 % marketing"]
    A(md(hdr, rows))

    A("\n### TABLE contrib_detail_89\n")
    rows = []
    for v in (1000, 5000, 10000):
        c = crowdfund(89, us[v])
        rows.append([VLAB[v], money(c["revenue"]), money(-c["platform_payment"]), money(-c["pledge_manager"]), money(-c["landed"]),
                     money(-c["fulfil"]), money(-c["reserve"]), money(c["cm_before_marketing"]), money(-c["marketing"]), f"**{money(c['cm'])}**"])
    A(md(["$89 pledge, 25 %", "Pledge + $12 shipping", "Platform + payment (9.5 % + $0.20)", "Pledge manager (1 %)", "Landed", "Fulfilment",
          "Replacement reserve", "Before marketing", "Marketing (10 %)", "Contribution"], rows))

    A("\n### TABLE contrib_tariff_89\n")
    rows = []
    for name, rate, _ in TARIFFS:
        u3 = all_units(rate)
        rows.append([f"{name} ({int(rate*100)} %)"] + [money(crowdfund(89, u3[v])["cm"]) for v in (1000, 5000, 10000, "10kCD")] +
                    [money(crowdfund(79, u3[v])["cm"]) for v in (1000, 5000, 10000, "10kCD")])
    A(md(["Tariff", "$89 @1k", "$89 @5k", "$89 @10k", "$89 @10k CD", "$79 @1k", "$79 @5k", "$79 @10k", "$79 @10k CD"], rows))

    A("\n### TABLE contrib_retail\n")
    rows = []
    for v in (1000, 5000, 10000, "10kCD"):
        u = us[v]
        rows.append([VLAB[v]] + [money(dtc(p, u, CAC_LOW)["cm"]) for p in PRICES] + [money(dtc(p, u, CAC_HIGH)["cm"]) for p in PRICES] +
                    [money(amazon(p, u)["cm"]) for p in PRICES])
    A(md(["Volume (25 %)"] + [f"Own site, CAC $15, ${p}" for p in PRICES] + [f"Own site, CAC $40, ${p}" for p in PRICES] + [f"Amazon, ${p}" for p in PRICES], rows))

    A("\n### TABLE all_tiers\n")
    rows = []
    for p in ALL_PRICES:
        rows.append([f"${p}"] + [money(crowdfund(p, us[v])["cm"]) for v in (1000, 5000, 10000, "10kCD")] +
                    [money(dtc(p, us[v], CAC_LOW)["cm"]) for v in (5000, "10kCD")] + [money(amazon(p, us[v])["cm"]) for v in (5000, "10kCD")])
    A(md(["Price", "Crowdfund @1k", "Crowdfund @5k", "Crowdfund @10k", "Crowdfund @10k CD", "Own site CAC $15 @5k", "Own site CAC $15 @10k CD",
          "Amazon @5k", "Amazon @10k CD"], rows))

    A("\n### TABLE verdict\n")
    m0 = lambda x: money(x, 0)
    cfv = lambda p, v: crowdfund(p, us[v])["cm"]
    ownv = lambda p, v: dtc(p, us[v], CAC_LOW)["cm"]
    amzv = lambda p, v: amazon(p, us[v])["cm"]
    fl2, fl3 = res["price_floors"]["S2"], res["price_floors"]["S3"]
    mvb = res["min_viable_campaign"]
    o79, a79 = ownv(79, "10kCD"), amzv(79, "10kCD")
    if o79 < 0 and a79 < 0:
        t79 = f"Even at 10k after the cost-down it still loses about {m0(-max(o79, a79))} a unit ({100 * o79 / 79:.0f} %) on your own site and on Amazon."
    else:
        t79 = f"Even at 10k after the cost-down it earns only {money(o79)} ({100 * o79 / 79:.0f} %) on your own site and {money(a79)} ({100 * a79 / 79:.0f} %) on Amazon."
    c99 = cfv(99, 5000)
    v99 = ("**Close to viable as a crowdfunding or pre-order price at about 5k backers." if c99 < 20 else
           "**Viable as a crowdfunding or pre-order price from about 5k backers.")
    t99 = (f"At 5k it leaves {m0(c99)} a backer, {'just under' if c99 < 20 else 'above'} the $20 floor ({m0(fl2['5000']['crowdfund_20_per_backer'])}). "
           f"The 20 %-margin price on your own site is {m0(fl2['5000']['dtc_cac15_20pct'])} at 5k and {m0(fl2['10kCD']['dtc_cac15_20pct'])} at 10k after the cost-down "
           f"(35 % duty: {m0(fl3['10kCD']['dtc_cac15_20pct'])}). On Amazon it is {m0(fl2['5000']['amazon_15pct'])} and {m0(fl2['10kCD']['amazon_15pct'])}. "
           "$99 retail clears these minimums only at about 10k units after the cost-down with a 10 % tariff (S1 rows).")
    rows = [
        ["**$49 VIP** (landing page)", "**Remove now.**",
         f"It loses {m0(-cfv(49, 5000))} per unit at 5k and {m0(-cfv(49, 10000))} at 10k even in crowdfunding, the cheapest channel. It never covers its own delivered cost (`all_tiers`)."],
        ["**$69 early bird** (landing page)", "**Remove now.**",
         f"It earns {money(cfv(69, 5000))} per unit at 5k, {'a loss, and pays nothing toward tooling' if cfv(69, 5000) < 0 else 'almost nothing toward tooling'}. "
         f"Even at 10k after the cost-down it earns only {m0(cfv(69, '10kCD'))} a unit."],
        ["**$79 retail** (landing page)", "**Not viable at 1k to 5k units, in any channel.**",
         f"On your own site it loses {m0(-ownv(79, 1000))} per unit at 1k and {m0(-ownv(79, 5000))} at 5k; on Amazon {m0(-amzv(79, 1000))} and {m0(-amzv(79, 5000))}. "
         f"{t79} 79 USD retail does not carry the landed cost at 1 to 5k units (lead D8)."],
        ["**$79 limited early bird** (lead D8)", "**Acceptable as a capped marketing cost.**",
         f"Each $79 pledge earns about {m0(cfv(89, 1000) - cfv(79, 1000))} less than an $89 pledge, and loses about {m0(-cfv(79, 1000))} per unit at 1k. "
         f"300 of them cost about ${300 * (cfv(89, 1000) - cfv(79, 1000)) / 1000:.1f}k against selling them at $89. Say \"limited\" and stop at the cap."],
        ["**$89 launch** (lead D8)", "**About break-even per unit at 1k; it does not fund the program at the category's campaign sizes.**",
         f"It earns {m0(cfv(89, 1000))} per backer at 1k and {m0(cfv(89, 5000))} at 5k. Funding delivery needs about "
         f"{int(round(mvb['0.25']['89']['fund_delivery']['backers'] / 100.0) * 100):,} backers at 25 % ({mvb['0.35']['89']['fund_delivery']['backers']:,} at 35 %). "
         f"The crowdfunding floor at 5k is {m0(fl2['5000']['crowdfund_20_per_backer'])}."],
        ["**$99 retail** (lead D8)", v99 + " Below the retail-channel minimums at 25 % duty, even at 10k after the cost-down.**", t99],
    ]
    A(md(["Tier", "Verdict", "Why"], rows))

    A("\n### TABLE price_floors\n")
    rows = []
    for name, rate, _ in TARIFFS:
        for v in ("1000", "5000", "10000", "10kCD"):
            f = res["price_floors"][name][v]
            rows.append([f"{name} ({int(rate*100)} %)", VLAB[int(v)] if v != "10kCD" else VLAB["10kCD"], money(f["crowdfund_20_per_backer"], 0),
                         money(f["dtc_cac15_20pct"], 0), money(f["amazon_15pct"], 0)])
    A(md(["Tariff", "Volume", "Crowdfunding price leaving $20/backer (10 % mkt)", "Own-site price for 20 % margin (CAC $15)", "Amazon price for 15 % margin"], rows))

    A("\n### TABLE max_landed\n")
    rows = []
    for p, ml in ((79, res["max_landed_at_79"]), (99, res["max_landed_at_99"])):
        rows.append([f"${p}", money(ml["crowdfund_organic_0"]), money(ml["crowdfund_organic_20"]), money(ml["crowdfund_ads_20"]),
                     money(ml["dtc_cac15_20pct"]), money(ml["amazon_15pct"])])
    A(md(["Price", "Crowdfund, break even per unit (10 % mkt)", "Crowdfund, $20/backer (10 % mkt)", "Crowdfund, $20/backer (27 % ads)",
          "Own site, CAC $15, 20 % margin", "Amazon, 15 % margin"], rows))

    A("\n### TABLE required_exw_79\n")
    rows = []
    for name, rate, _ in TARIFFS:
        r = res["required_exworks_at_79"][name]
        rows.append([f"{name} ({int(rate*100)} %)", money(r["crowdfund_organic_20"]), money(r["dtc_cac15_20pct"]), money(r["amazon_15pct"])])
    A(md(["Tariff", "Max ex-works: crowdfunding $20/backer", "Max ex-works: own site 20 % margin", "Max ex-works: Amazon 15 %"], rows))

    # --- Break-even
    A("\n### TABLE breakeven\n")
    rows = []
    for name, rate, _ in TARIFFS:
        for label in ("tooling+NRE", "all one-time incl. pre-campaign", "bridge tooling, all one-time"):
            b = res["breakeven"][name][label]
            def fmt(x):
                return f"{x:,}" if x else "> 100,000"
            rows.append([f"{name} ({int(rate*100)} %)", label, k(b["fixed"])] +
                        [fmt(b["by_price"][str(p)]["organic"]) for p in PRICES] + [fmt(b["by_price"]["lead_mix"]["organic"]),
                                                                                   fmt(b["by_price"]["99"]["ads"])])
    A(md(["Tariff", "One-time costs counted", "Amount", "Units @ $79", "Units @ $89", "Units @ $99", "Units, lead mix (300 @ $79, rest @ $89)",
          "Units @ $99, ad-driven (27 %)"], rows))

    # --- Tooling
    A("\n### TABLE tooling\n")
    rows = []
    for t_ in HARD_TOOLING:
        rows.append([t_[0], money(t_[1], 0), money(t_[2], 0), t_[3]])
    rows.append(["**Total**", f"**{money(tooling_total(), 0)}**", f"**{money(tooling_total('bridge'), 0)}**",
                 f"spec items {money(res['one_time']['hard_tooling_spec_only'], 0)} (D1 list {money(TOOLING_SPEC_D1, 0)} less the skirt); range +/-30 %: {money(tooling_total()*(1-TOOLING_RANGE), 0)} to {money(tooling_total()*(1+TOOLING_RANGE), 0)}"])
    A(md(["Tool", "Production tool (spec D1 4.3)", "Bridge option for the first 1-3k (estimate)", "Basis"], rows))

    A("\n### TABLE soft_tooling\n")
    rows = []
    for s in SOFT_50:
        rows.append(["50", s[0], money(s[1], 0), "-", s[2], s[3]])
    for s in SOFT_300:
        save = (s["bridge"] - s["soft"]) * s["qty"]
        pays = "n/a" if save == 0 else ("yes" if save > s["cost"] else "no")
        rows.append(["300", s["item"], money(s["cost"], 0), f"{money(save, 0)} ({pays})" if save else "n/a", s["basis"], s["status"]])
    for s in NOT_SOFT_TOOLED_300:
        save = (s["bridge"] - s["soft"]) * s["qty"]
        net = save - s["cost"]
        verdict = "no" if net < 0 else ("marginal: " + money(net, 0) + " net, inside the tool-price range" if net < 0.25 * s["cost"] else "yes")
        rows.append(["300, not bought", s["item"], money(s["cost"], 0), f"{money(save, 0)} ({verdict})", s["basis"], s["status"]])
    rows.append(["", "**Soft tooling, 50-unit run**", f"**{money(sum(s[1] for s in SOFT_50), 0)}**", "", "", ""])
    rows.append(["", "**Added for the 300-unit run**", f"**{money(sum(s['cost'] for s in SOFT_300), 0)}**", "", "", ""])
    A(md(["Run", "Soft tool", "Cost", "Saving at that run (pays?)", "Basis", "Status"], rows))

    A("\n### TABLE certification\n")
    rows = []
    for c in CERT_CROWDFUND:
        rows.append(["Crowdfunding minimum (US)", c[0], money(c[1], 0), money(c[2], 0), money(c[3], 0)])
    rows.append(["", "**Subtotal**", f"**{money(sum(c[1] for c in CERT_CROWDFUND), 0)}**", f"**{money(s3(CERT_CROWDFUND), 0)}**",
                 f"**{money(sum(c[3] for c in CERT_CROWDFUND), 0)}**"])
    for c in CERT_RETAIL_ADD:
        rows.append(["Add for Amazon / retail", c[0], money(c[1], 0), money(c[2], 0), money(c[3], 0)])
    for c in CERT_300:
        rows.append(["300-unit direct sale (instead)", c[0], money(c[1], 0), money(c[2], 0), money(c[3], 0)])
    rows.append(["", "**Subtotal, 300-unit set**", f"**{money(sum(c[1] for c in CERT_300), 0)}**", f"**{money(s3(CERT_300), 0)}**",
                 f"**{money(sum(c[3] for c in CERT_300), 0)}**"])
    A(md(["Stage", "Item (K11 s10, s11.2; all estimates)", "Low", "Nominal", "High"], rows))

    A("\n### TABLE one_time_summary\n")
    pre = res["one_time"]["pre_campaign"]
    pf, pfb, pfr, p3 = (res["one_time"]["post_fixed_cm"], res["one_time"]["post_fixed_cm_bridge"],
                        res["one_time"]["post_fixed_cm_retail"], res["one_time"]["post_fixed_300"])
    rows = [["Before the campaign (founder-funded)", "Prototypes: Gate 0 + Rev A + Rev B", money(pre["prototypes"], 0), money(pre["prototypes"], 0), money(pre["prototypes"], 0), money(pre["prototypes"], 0)],
            ["", "50-unit pilot incl. soft tools (25 %)", money(pre["pilot_50"], 0), money(pre["pilot_50"], 0), money(pre["pilot_50"], 0), money(pre["pilot_50"], 0)],
            ["", "Company, provisional patent, trademark, pilot insurance", money(pre["ip_legal_insurance"], 0), money(pre["ip_legal_insurance"], 0), money(pre["ip_legal_insurance"], 0), money(pre["ip_legal_insurance"], 0)],
            ["", "Campaign video, photos, page, press kit", money(pre["campaign_creative"], 0), money(pre["campaign_creative"], 0), money(pre["campaign_creative"], 0), money(pre["campaign_creative"], 0)],
            ["After the campaign", "Tooling", money(p3["tooling"], 0), money(pf["tooling"], 0), money(pfb["tooling"], 0), money(pfr["tooling"], 0)],
            ["", "Certification and test lab", money(p3["certification"], 0), money(pf["certification"], 0), money(pfb["certification"], 0), money(pfr["certification"], 0)],
            ["", "IP, insurance, samples, legal", money(p3["other_nre"], 0), money(pf["other_nre"], 0), money(pfb["other_nre"], 0), money(pfr["other_nre"], 0)],
            ["", "Contingency 10 %", money(p3["contingency"], 0), money(pf["contingency"], 0), money(pfb["contingency"], 0), money(pfr["contingency"], 0)],
            ["**Total one-time**", "", f"**{money(pre['total'] + p3['total'], 0)}**", f"**{money(pre['total'] + pf['total'], 0)}**",
             f"**{money(pre['total'] + pfb['total'], 0)}**", f"**{money(pre['total'] + pfr['total'], 0)}**"]]
    A(md(["When", "Item", "300-unit soft-tool route", "CM route, spec tooling", "CM route, bridge tooling", "CM route, spec tooling + retail listing"], rows))

    # --- Funding
    for rate in ("0.25", "0.35"):
        A(f"\n### TABLE funding_{rate}\n")
        f = res["funding"][rate]
        rows = []
        def fr(lbl, fn):
            rows.append([lbl] + [fn(f[n]) for n in ("300", "1000", "3000")])
        fr("Route", lambda x: "Pilot route, soft tools" if x["n"] == 300 else "Contract manufacturer, hard tools")
        fr("Before the campaign (prototypes, pilot, IP, creative)", lambda x: k(x["pre_campaign"]["total"]))
        fr("Tooling", lambda x: k(x["post_fixed"]["tooling"]))
        fr("Certification + other NRE + 10 % contingency", lambda x: k(x["post_fixed"]["certification"] + x["post_fixed"]["other_nre"] + x["post_fixed"]["contingency"]))
        fr("Production (ex-works / bench cost x units)", lambda x: k(x["production"]))
        fr("Freight, duty, customs fees", lambda x: k(x["freight_duty"]))
        fr("**Cash out before the first delivery**", lambda x: f"**{k(x['cash_before_first_delivery'])}**")
        fr("Fulfilment + replacements (paid as units ship)", lambda x: k(x["fulfil"] + x["replacements"]))
        fr("**Cash to deliver every unit**", lambda x: f"**{k(x['cash_to_deliver_all'])}**")
        fr("Per unit delivered", lambda x: money(x["cash_to_deliver_all"] / x["n"], 0))
        for p in PRICES:
            fr(f"Campaign net at ${p} (after fees, 10 % marketing)", lambda x, p=p: k(x["campaign_net_organic"][str(p)]))
        fr("Campaign net, lead mix (300 @ $79, rest @ $89)", lambda x: k(x["campaign_net_organic"]["lead_mix"]))
        fr("Gap at $89 (net minus cash to deliver all)", lambda x: k(x["campaign_net_organic"]["89"] - x["cash_to_deliver_all"]))
        fr("Gap at $99", lambda x: k(x["campaign_net_organic"]["99"] - x["cash_to_deliver_all"]))
        A(md(["Units", "300", "1,000", "3,000"], rows))

    A("\n### TABLE min_viable\n")
    rows = []
    for rate in ("0.25", "0.35"):
        for label in [str(p) for p in PRICES] + ["lead_mix"]:
            d = res["min_viable_campaign"][rate][label]
            def fmt(x):
                if x is None:
                    return "none below 100,000", "-"
                return f"{x['backers']:,}", k(x["pledged_ex_shipping"])
            a1, a2 = fmt(d["fund_delivery"])
            b1, b2 = fmt(d["full_breakeven"])
            lbl = "300 @ $79, rest @ $89" if label == "lead_mix" else f"${label}"
            rows.append([f"{int(float(rate)*100)} %", lbl, a1, a2, b1, b2])
    A(md(["Tariff", "Pledge price", "Backers to fund delivery", "Pledged (excl. shipping)", "Backers to repay everything", "Pledged (excl. shipping)"], rows))

    A("\n### TABLE comparables\n")
    c = res["comparables"]
    mv89 = res["min_viable_campaign"]["0.25"]["89"]["fund_delivery"]
    mvmix = res["min_viable_campaign"]["0.25"]["lead_mix"]["fund_delivery"]
    rows = [["Oilvent (Kickstarter 2024)", "$205,906", "2,054", "$100.25", "$69 / $75 early bird; $138 claimed MSRP", "Fulfilment unverified (R01)"],
            ["AirHood (Kickstarter 2022)", "$391,642", "3,153", "$124.21", "From $99 (wired, with filters)", "Shipped (R02)"],
            ["PanHalo, $89, 25 %, fund delivery", k(mv89["pledged_ex_shipping"]) if mv89 else "-", f"{mv89['backers']:,}" if mv89 else "-", "$89", "lead D8 launch price", "Model"],
            ["PanHalo, lead mix, 25 %, fund delivery", k(mvmix["pledged_ex_shipping"]) if mvmix else "-", f"{mvmix['backers']:,}" if mvmix else "-",
             money(mvmix["pledged_ex_shipping"] / mvmix["backers"]) if mvmix else "-", "300 @ $79, rest @ $89", "Model"]]
    A(md(["Campaign", "Raised", "Backers", "Average pledge", "Entry price", "Outcome"], rows))

    A("\n### TABLE levers\n")
    rows = []
    def fb(x):
        return f"{x:,}" if x else "> 100,000"
    for r in res["levers"]:
        rows.append([r["case"], k(r["fixed"]), fb(r["89"]), fb(r["lead_mix"]), fb(r["99"])])
    A(md(["Case (one change at a time unless stated)", "Post-campaign one-time costs", "Backers @ $89", "Backers, lead mix", "Backers @ $99"], rows))

    A("\n### TABLE category_size\n")
    rows = []
    for r in res["at_category_size"]:
        lbl = "300 @ $79, rest @ $89" if r["price"] == "lead_mix" else f"${r['price']}"
        rows.append([f"{r['size']} ({r['n']:,} backers)", lbl, k(r["pledged"]), k(r["contribution"]), k(r["vs_post"]), k(r["vs_all"])])
    A(md(["Campaign size", "Price", "Pledged (excl. shipping)", "Contribution after unit, delivery, fees, 10 % marketing",
          "Left after tooling + NRE (fund delivery)", "Left after all one-time costs"], rows))

    # --- Consumables
    A("\n### TABLE consumables\n")
    cons = consumables()
    rows = []
    for tier, d in cons["rows"].items():
        rows.append([tier, money(d["oem"]), money(d["landed"]), money(d["dtc_3pack"]), money(d["dtc_single_alone"]), money(d["dtc_single_addon"]),
                     money(d["amazon_3pack"]), money(d["campaign_addon_3pack"])])
    A(md(["Cartridge volume tier (25 %)", "Factory price (D3 flat disc, line 8)", "Landed each", "3-pack $24.99, own site", "Single $9.99 shipped alone",
          "Single $9.99 added to an order", "3-pack on Amazon (10 % ads)", "3-pack add-on in the campaign"], rows))
    A("\n### TABLE cartridge_elements\n")
    rows = [[e["element"], money(e["d1"]) if e["d1"] else "-", money(e["d3"]), e["basis"], e["status"]] for e in CART_ELEMENTS_D3]
    rows.append(["**Elements, total**", f"**{money(sum(b for _, b in CART_ELEMENTS_D1))}**", f"**{money(CART_D3_ELEMENTS_1K)}**", "", ""])
    rows.append(["**OEM selling price at 1k / 10k (BOM line 8)**", "$2.40 / $1.70", f"**{money(CART_D3_1K)} / {money(CART_D3_10K)}**",
                 f"spec D1 mark-up (x{CART_OEM_MARKUP:.3f}) and 1k-to-10k ratio (x{CART_10K_RATIO:.3f}) kept", "unverified"])
    A(md(["Cost element at 1k", "Spec D1 4.3 (radial pack)", "D3 flat disc", "Basis", "Status"], rows))
    lo, mid, hi = CART["cooks_range"][0], CART["cooks"], CART["cooks_range"][1]
    A("\n### TABLE per_cook\n")
    rows = []
    for cooks, d in cons["per_cook"].items():
        rows.append([cooks, money(d["single"]), money(d["three"])])
    A(md(["Cooks per cartridge", "Cost per cook, single $9.99", "Cost per cook, 3-pack $24.99"], rows))
    A("\n### TABLE per_year\n")
    rows = []
    for cpw in (2, 3, 4):
        r = [f"{cpw} cooks a week ({cpw*52}/yr)"]
        for cooks in (lo, mid, hi):
            d = cons["per_year"][(cpw, cooks)]
            r.append(f"{d['cartridges']:.1f} / {money(d['cost_3pack'], 0)}")
        rows.append(r)
    A(md(["Use", f"{lo} cooks per cartridge: cartridges / $ a year (3-packs)", f"{mid} cooks", f"{hi} cooks"], rows))

    A("\n### TABLE tariffs\n")
    A(md(["Scenario", "Duty on customs value", "What it represents (all unverified)"],
         [[n, f"{int(r*100)} %", d] for n, r, d in TARIFFS]))

    A("\n### TABLE assumptions\n")
    rows = [
        ["Shipping charged to each backer", money(SHIP_CHARGED), "K12 8.2 recommendation; not yet decided"],
        ["Fulfilment per order (3PL pick/pack, postage, receiving, storage)", money(FULFIL_CM), f"K12 5.1 nominal 3.25 + 10.25 + 0.30 + 0.90 [LOW]; + ${POSTAGE_STEP:.2f} postage and +{(BOX_VOLUME_FACTOR-1)*100:.0f} % storage for the larger lead-s8 box [unverified]"],
        ["Sea freight per unit at 1k / 5k / 10k", " / ".join(money(CM[v]["freight"]) for v in (1000, 5000, 10000)), f"K12 4.2 volume part x {BOX_VOLUME_FACTOR} for the larger box + fixed fees [LOW]"],
        ["Pilot units shipped by the founder", money(PILOT[50]["fulfil"]), "K12 5.1 [MED]"],
        ["Crowdfunding platform + payment + dropped pledges", f"{KS_RATE*100:.1f} % of pledge and shipping + ${KS_FIXED:.2f}", "K12 5.3 (5 % + 3 % + $0.20 + 1.5 %)"],
        ["Pledge manager", f"{PM_RATE*100:.0f} % of pledge", "K12 5.3 [LOW]"],
        ["Replacement and warranty reserve, crowdfunding", f"{KS_REPLACE*100:.0f} % of units at landed + fulfilment", "K12 5.4 [LOW]"],
        ["Marketing, crowdfunding", f"{MKT_ORGANIC*100:.0f} % organic-led; {MKT_ADS*100:.0f} % ad-driven", "K12 5.5 [LOW]"],
        ["Own site: payment fees; returns and warranty reserve; acquisition cost", f"{DTC_RATE*100:.1f} % + ${DTC_FIXED:.2f}; {DTC_RESERVE*100:.0f} % of price; ${CAC_LOW:.0f} or ${CAC_HIGH:.0f}", "K12 5.4, 5.5, 8.2 [LOW]"],
        ["Amazon: referral; returns; fulfilment + other; ads", f"{AMZ_REFERRAL*100:.0f} %; {AMZ_RETURNS*100:.0f} %; ${AMZ_FBA:.2f} + ${AMZ_MISC:.2f}; {AMZ_TACOS*100:.0f} % of price", "K12 5.2, 8.2 [LOW]"],
        ["Tooling 'assist' added to customs value", f"{money(tooling_total(), 0)} over {ASSIST_APPORTION_UNITS:,} units = {money(ASSIST_PER_UNIT)} per unit", "K12 4.5 [HIGH for the rule]"],
        ["Customs fees", f"MPF {MPF_RATE*100:.4f} % (min ${MPF_MIN:.0f}, max ${MPF_MAX:.0f} per entry); HMF {HMF_RATE*100:.3f} %", "K12 4.5 [MED]"],
        ["Contract-manufacturer minimum run", f"{CM_MOQ:,} units", "glass, cartridge and custom-fan MOQs (K04, K10, K12)"],
        ["Contingency on post-campaign one-time costs", f"{CONTINGENCY*100:.0f} %", "K12 7.1 used 7.5 % nominal"],
        ["Unit cost in campaign sizing", "held at the 1k value below 1k and at the 10k value above 10k", "no extrapolation beyond quotes"],
    ]
    A(md(["Assumption", "Value", "Source"], rows))

    A("\n### TABLE staged_plan\n")
    rows = []
    for l in BOM:
        rows.append([SHORT[l["id"]], l["route50"], l["route300"], ROUTE_1K[l["id"]]])
    A(md(["Part", "Up to 50 units: print, machine or buy", "300 units: soft tools where they pay", "1k and up: hard tools (spec D1 4.3)"], rows))

    A("\n### TABLE cost_down\n")
    rows = [[n, money(-c)] for n, c in COST_DOWN]
    rows.append(["Labour $2.20 -> $2.00 (assumed in the spec script, not in the spec table)", money(COST_DOWN_LABOUR - CM[10000]["labour"])])
    rows.append(["**Ex-works at 10k: before -> after**", f"**{money(cm_unit(10000)['exworks'])} -> {money(cm_unit(10000, cost_down=True)['exworks'])}**"])
    rows.append(["Landed after cost-down at 10 % / 25 % / 35 %", " / ".join(money(cm_unit(10000, r, cost_down=True)["landed"]) for r in (0.10, 0.25, 0.35))])
    A(md(["Cost-down step at 10k (spec D1 4.3; MCU step changed for lead 9.6; no change to filtration, safety or materials)", "Effect"], rows))

    # --- Headline
    A("\n### TABLE headline\n")
    u = all_units(REF_RATE)
    cons_rows = consumables()["rows"]
    rows = [
        ["Prototype spend, all three stages (required items)", money(t["Overall"]["total_required"], 0),
         f"{100 * t['Overall']['instruments_tools_safety'] / t['Overall']['total_required']:.0f} % reusable instruments, tools, safety gear; "
         f"{100 * t['Overall']['duty_and_handling'] / t['Overall']['total_required']:.0f} % import duty"],
        ["Materials per lid at 1k / 10k (D3 parts: spec D1 prices + lead changes)", f"{money(u[1000]['materials'])} / {money(u[10000]['materials'])}", "recalled base (spec D1 4.1, K12); lead changes unverified"],
        ["Ex-works at 1k / 5k / 10k", f"{money(u[1000]['exworks'])} / {money(u[5000]['exworks'])} / {money(u[10000]['exworks'])}", "spec basis (sum of nominals)"],
        ["Landed at 1k / 5k / 10k, 25 % tariff", f"{money(u[1000]['landed'])} / {money(u[5000]['landed'])} / {money(u[10000]['landed'])}", "tariff unverified"],
        ["Landed at 10k after cost-down, 10 % / 25 %", f"{money(cm_unit(10000, 0.10, cost_down=True)['landed'])} / {money(u['10kCD']['landed'])}", "spec D1 4.3 cost-down path"],
        ["Pilot unit cost, 50 / 300 units, landed at 25 %", f"{money(u[50]['landed'], 0)} / {money(u[300]['landed'], 0)}", "no hard tooling"],
        ["Hard tooling (spec list less the check-skirt, plus four added items)", money(tooling_total(), 0), "+/-30 %"],
        ["Lid mass, D3 parts (CAD v3; D1 was 944 g)", f"{lid_mass():,.0f} g",
         f"{MASS_LIMIT_G - lid_mass():.0f} g under the {MASS_LIMIT_G:,} g limit; all-silicone rim {lid_mass() - LINE['2a']['mass']:,.0f} g; 3.2 mm glass with the trim band {MASS_32_TRIM_G:,} g, over it"],
        ["All one-time costs, CM route", money(pre["total"] + pf["total"], 0), "prototypes to first production"],
        ["Contribution per backer at $89, 5k units, 25 %", money(crowdfund(89, u[5000])["cm"]), "after fees, fulfilment, reserve, 10 % marketing"],
        ["Contribution per backer at $79, 5k units, 25 %", money(crowdfund(79, u[5000])["cm"]), "$79 retail loses money at 1-5k in every retail channel"],
        ["Backers needed to fund delivery at $89 / $99 / lead mix, 25 %",
         " / ".join(f"{res['min_viable_campaign']['0.25'][x]['fund_delivery']['backers']:,}" for x in ("89", "99", "lead_mix")),
         "AirHood reached 3,153, Oilvent 2,054 (R01, R02)"],
        ["Cartridge: landed each at 1k / 10k tier; 3-pack ($24.99) contribution on own site",
         f"{money(cons_rows['1k tier']['landed'])} / {money(cons_rows['10k tier']['landed'])}; "
         f"{money(cons_rows['1k tier']['dtc_3pack'])} to {money(cons_rows['10k tier']['dtc_3pack'])}", "30 cooks per cartridge is an estimate"],
    ]
    A(md(["Number", "Value", "Note"], rows))
    return "\n".join(out)



def prose_values(res):
    """Every number quoted in the text of docs/BOM_and_cost.md, formatted as it is quoted."""
    V = {}
    t = res["prototype"]["totals"]
    m0 = lambda x: money(x, 0)
    near = lambda x, b: f"{int(round(x / b) * b):,}"
    V["g0_total"], V["ra_total"], V["rb_total"] = m0(t[G0]["total_required"]), m0(t[RA]["total_required"]), m0(t[RB]["total_required"])
    V["rb_duty"] = m0(round(t[RB]["duty_and_handling"], -1))
    V["proto_total"] = m0(t["Overall"]["total_required"])
    V["proto_duty"] = m0(round(t["Overall"]["duty_and_handling"], -1))
    V["proto_instr"] = m0(round(t["Overall"]["instruments_tools_safety"], -1))
    mv = res["min_viable_campaign"]
    f = lambda r, p: mv[r][p]["fund_delivery"]
    V["n89"] = near(f("0.25", "89")["backers"], 100)
    V["pledged89"] = k(f("0.25", "89")["pledged_ex_shipping"])
    V["airhood_ratio"] = f"{f('0.25', '89')['backers'] / 3153:.1f}"
    V["n89_35"] = f"{f('0.35', '89')['backers']:,}"
    V["n99"] = near(f("0.25", "99")["backers"], 100)
    us = all_units(REF_RATE)
    V["landed_1k"], V["landed_5k"] = m0(us[1000]["landed"]), m0(us[5000]["landed"])
    pre = pre_campaign()["total"]; post = post_fixed_cm()["total"]
    V["pre_k"], V["post_k"], V["all_k"] = k(pre), k(post), k(pre + post)
    subs = res["bom"]["subassemblies"]; m1 = res["bom"]["materials_model"]["c1k"]
    top4 = sum(subs[x]["c1k"] for x in ("Electronics", "Dome", "Fan", "Cell pack"))
    V["top4_share"] = f"{100 * top4 / m1:.0f} %"
    V["dome_mass_share"] = f"{100 * subs['Dome']['mass_g'] / res['bom']['mass_lid_g']:.0f} %"
    V["lid_mass"] = f"{res['bom']['mass_lid_g']:,.0f} g"
    V["mass_margin"] = f"{MASS_LIMIT_G - res['bom']['mass_lid_g']:.0f} g"
    V["mass_silicone"] = f"{res['bom']['mass_all_silicone_g']:,.0f} g"
    for s in ("s3", "s8", "s9"):
        V[f"{s}_1k"], V[f"{s}_10k"] = money(change_sum("c1k", s)), money(change_sum("c10k", s))
    V["adj_1k"], V["adj_10k"] = money(change_sum("c1k")), money(change_sum("c10k"))
    V["d1_mat_1k"] = money(res["bom"]["materials_spec_d1"]["c1k"])
    V["cart_elements"] = money(CART_D3_ELEMENTS_1K)
    V["cart_1k"], V["cart_10k"] = money(CART_D3_1K), money(CART_D3_10K)
    V["cart_delta_1k"] = money(CART_D3_1K - LINE[8]["d1_1k"])
    V["cd_after"] = money(cm_unit(10000, cost_down=True)["exworks"])
    V["mcu_step_diff"] = money(0.85 - [c for n, c in COST_DOWN if "MCU" in n][0])
    exw_old = dict(k1=48.51, k5=37.32, k10=33.04)   # the section-8 model before this revision (for the revision note)
    V["exw_delta_1k"] = money(us[1000]["exworks"] - exw_old["k1"])
    V["exw_delta_10k"] = money(us[10000]["exworks"] - exw_old["k10"])
    V["mat_1k"], V["mat_10k"] = money(us[1000]["materials"]), money(us[10000]["materials"])
    V["exw_1k"], V["exw_5k"], V["exw_10k"] = money(us[1000]["exworks"]), money(us[5000]["exworks"]), money(us[10000]["exworks"])
    V["pilot50"], V["pilot300"] = m0(us[50]["landed"]), m0(us[300]["landed"])
    V["ratio50"], V["ratio300"] = f"{us[50]['landed'] / us[1000]['landed']:.1f}", f"{us[300]['landed'] / us[1000]['landed']:.1f}"
    V["assist"] = money(ASSIST_PER_UNIT)
    V["tooling"] = m0(tooling_total())
    V["tooling_k"] = f"${tooling_total() / 1000:.1f}k"
    first = (tooling_total() - ASSIST_PER_UNIT * 1000) / 1000 * (REF_RATE + HMF_RATE)
    V["first_ship_duty"] = m0(first)
    c1 = crowdfund(89, us[1000]); c5 = crowdfund(89, us[5000])
    V["c89_1k_before"], V["c89_1k"], V["c89_5k"] = money(c1["cm_before_marketing"]), money(c1["cm"]), m0(c5["cm"])
    V["c99_5k"] = m0(crowdfund(99, us[5000])["cm"])
    V["amz99_5k_pct"] = f"{100 * amazon(99, us[5000])['cm'] / 99:.1f} %"
    V["amz99_cd_pct"] = f"{100 * amazon(99, us['10kCD'])['cm'] / 99:.1f} %"
    V["over_r25"] = f"{100 * (tooling_total() / 85000 - 1):.0f} %"
    V["bridge_saving"] = k(tooling_total() - tooling_total("bridge"))
    fu = res["funding"]["0.25"]
    V["per_unit_300"] = m0(fu["300"]["cash_to_deliver_all"] / 300)
    def unit_cover(n, p):
        x = fu[str(n)]
        return x["campaign_net_organic"][str(p)] - (x["production"] + x["freight_duty"] + x["fulfil"] + x["replacements"])
    V["cover_1k_89"], V["cover_1k_99"] = k(unit_cover(1000, 89)), k(unit_cover(1000, 99))
    V["cover_3k_89"], V["cover_3k_99"] = k(unit_cover(3000, 89)), k(unit_cover(3000, 99))
    gaps = [fu[n]["campaign_net_organic"][p] - fu[n]["cash_to_deliver_all"] for n in ("1000", "3000") for p in ("89", "99")]
    V["gap_lo"], V["gap_hi"] = k(-max(gaps)), k(-min(gaps))
    cs = [r["vs_post"] for r in res["at_category_size"] if r["price"] in ("89", "99", "lead_mix")]
    V["cat_lo"], V["cat_hi"] = k(-max(cs)), k(-min(cs))
    lv = {r["case"][:12]: r for r in res["levers"]}
    base = res["levers"][0]
    allten = [r for r in res["levers"] if r["case"].startswith("All three + 10")][0]
    ads = [r for r in res["levers"] if "ad-driven" in r["case"]][0]
    free = [r for r in res["levers"] if "free shipping" in r["case"]][0]
    V["all3ten_99"] = f"{allten['99']:,}"
    V["all3ten_89"] = f"{allten['89']:,}"
    V["ads_factor"] = f"{ads['89'] / base['89']:.1f}"
    V["free_factor"] = f"{free['89'] / base['89']:.1f}"
    cons = consumables()
    py = cons["per_year"]
    lo_c = CART["cooks_range"][0]
    V["py_4_30"], V["py_4_lo"] = m0(py[(4, 30)]["cost_3pack"]), m0(py[(4, lo_c)]["cost_3pack"])
    V["py_3_30"] = m0(py[(3, 30)]["cost_3pack"])
    rows = cons["rows"]
    V["single_alone"] = money(-min(rows["1k tier"]["dtc_single_alone"], rows["10k tier"]["dtc_single_alone"]))
    V["pack3_lo"], V["pack3_hi"] = m0(min(rows["1k tier"]["dtc_3pack"], rows["1k tier"]["amazon_3pack"])), m0(max(rows["10k tier"]["dtc_3pack"], rows["10k tier"]["amazon_3pack"]))
    V["addon_lo"], V["addon_hi"] = m0(rows["1k tier"]["campaign_addon_3pack"]), m0(rows["10k tier"]["campaign_addon_3pack"])
    V["cart_plus1_3pack"] = money(3 * (1 + REF_RATE + HMF_RATE + MPF_RATE))
    lid1 = cm_unit(1000); exf = (1 + lid1["scrap"] / lid1["materials"]) * (1 + CM[1000]["overhead"])
    V["cart_plus1_lid"] = money(exf * (1.01 * REF_RATE + 1 + HMF_RATE))
    V["dome_asm_1k"] = money(subs["Dome"]["c1k"] + subs["Hub and nut"]["c1k"])
    V["basket_1k"] = money(subs["Basket"]["c1k"])
    t2 = res["prototype"]["totals"]
    V["g0_parts"] = m0(t2[G0]["parts"])
    rb = [i for i in PROTO if i["id"] in ("RB-19", "RB-20", "RB-21")]
    V["revb_fan_parts"] = m0(sum(i["subtotal"] for i in rb))
    mv99 = mv["0.25"]["99"]["fund_delivery"]["backers"]
    V["n99_thousand"] = f"{int(round(mv99 / 1000.0) * 1000):,}"
    V["n99_exact"] = f"{mv99:,}"
    V["n89_exact"] = f"{mv['0.25']['89']['fund_delivery']['backers']:,}"
    V["proto_old"] = "$4,218"
    V["proto_delta"] = m0(t["Overall"]["total_required"] - 4218.17)
    cf = lambda p, v: crowdfund(p, us[v])["cm"]
    V["v49_5k"], V["v49_10k"] = m0(-cf(49, 5000)), m0(-cf(49, 10000))
    V["v69_5k"], V["v69_cd"] = money(cf(69, 5000)), m0(cf(69, "10kCD"))
    own = lambda p, v: dtc(p, us[v], CAC_LOW)["cm"]; amz = lambda p, v: amazon(p, us[v])["cm"]
    V["v79_own_1k"], V["v79_own_5k"] = m0(-own(79, 1000)), m0(-own(79, 5000))
    V["v79_amz_1k"], V["v79_amz_5k"] = m0(-amz(79, 1000)), m0(-amz(79, 5000))
    V["v79_own_cd"], V["v79_amz_cd"] = money(own(79, "10kCD")), money(amz(79, "10kCD"))
    V["v79_own_cd_pct"], V["v79_amz_cd_pct"] = f"{100 * own(79, '10kCD') / 79:.0f} %", f"{100 * amz(79, '10kCD') / 79:.0f} %"
    V["eb_delta"] = m0(cf(89, 1000) - cf(79, 1000))
    V["v79_1k"] = m0(-cf(79, 1000))
    V["eb_cost_300"] = f"${300 * (cf(89, 1000) - cf(79, 1000)) / 1000:.1f}k"
    V["v89_1k"], V["v89_5k"] = m0(cf(89, 1000)), m0(cf(89, 5000))
    fl = res["price_floors"]["S2"]
    V["cf_floor_5k"] = m0(fl["5000"]["crowdfund_20_per_backer"])
    V["own_floor_5k"], V["own_floor_cd"] = m0(fl["5000"]["dtc_cac15_20pct"]), m0(fl["10kCD"]["dtc_cac15_20pct"])
    V["amz_floor_5k"], V["amz_floor_cd"] = m0(fl["5000"]["amazon_15pct"]), m0(fl["10kCD"]["amazon_15pct"])
    V["own_floor_cd_35"] = m0(res["price_floors"]["S3"]["10kCD"]["dtc_cac15_20pct"])
    best = cm_unit(10000, cost_down=True)["exworks"]
    V["best_exw"] = money(best)
    r79 = res["required_exworks_at_79"]
    lo10, hi10 = sorted([r79["S1"]["dtc_cac15_20pct"], r79["S1"]["amazon_15pct"]])
    lo25, hi25 = sorted([r79["S2"]["dtc_cac15_20pct"], r79["S2"]["amazon_15pct"]])
    V["req10"] = f"{m0(lo10)} to {m0(hi10)}"; V["gap10"] = f"{m0(best - hi10)} to {m0(best - lo10)}"
    V["req25"] = f"{m0(lo25)} to {m0(hi25)}"; V["gap25"] = f"{m0(best - hi25)} to {m0(best - lo25)}"
    V["ml79"] = money(res["max_landed_at_79"]["crowdfund_organic_20"])
    V["landed_cd_10"], V["landed_cd_25"] = money(cm_unit(10000, 0.10, cost_down=True)["landed"]), money(us["10kCD"]["landed"])
    d1 = [(ASSIST_PER_UNIT - 4.0) * r for _, r, _ in TARIFFS] + [(ASSIST_PER_UNIT - 0.8) * r for _, r, _ in TARIFFS]
    V["assist_eff_lo"], V["assist_eff_hi"] = money(min(d1)), money(max(d1))
    V["plan_1k"], V["plan_10k"] = m0(46.44 * (1 + K12_PLAN_PREMIUM)), m0(31.66 * (1 + K12_PLAN_PREMIUM))
    V["cpc_25_single"] = money(CART["single"] / 25)
    V["contrib_range"] = f"{m0(min(cf(89, 1000), cf(99, 1000)))} to {m0(max(cf(89, 5000), cf(99, 5000)))}"
    return V

def check_doc(res):
    """Verify that every table the script prints appears verbatim in docs/BOM_and_cost.md. Returns the mismatches."""
    doc_path = os.path.join(ROOT, "docs", "BOM_and_cost.md")
    doc = open(doc_path, encoding="utf-8").read()
    bad = []
    for block in markdown(res).split("\n### TABLE ")[1:]:
        name, _, body = block.partition("\n")
        body = body.strip("\n")
        if body not in doc:
            bad.append(name.strip())
    return bad


def main():
    res = build()
    if "--check" in sys.argv:
        bad = check_doc(res)
        print("all tables in docs/BOM_and_cost.md match the script" if not bad else "tables that differ: " + ", ".join(bad))
        sys.exit(1 if bad else 0)
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)

    def clean(o):
        if isinstance(o, float):
            return round(o, 4)
        if isinstance(o, dict):
            return {str(k_): clean(v) for k_, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [clean(v) for v in o]
        return o
    with open(OUT_JSON, "w") as f:
        json.dump(clean(res), f, indent=1)
    write_csv()
    if "--md" in sys.argv:
        print(markdown(res))
        for key, val in prose_values(res).items():
            print(f"\n### VALUE {key}\n{val}")
    else:
        t = res["prototype"]["totals"]
        print(f"wrote {OUT_JSON} and {OUT_CSV}")
        print(f"prototype total ${t['Overall']['total_required']:,.0f}; ex-works 1k ${cm_unit(1000)['exworks']:.2f}, 10k ${cm_unit(10000)['exworks']:.2f}")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------------------------
# Revision notes
# ---------------------------------------------------------------------------------------------
# 23 Nov 2026, revision for spec D3 (lead sections 8 and 9):
# - BOM rebuilt on the D3 parts (spec D3 4.1 numbering, trim band as line 2a) with CAD v3 masses; each line keeps its
#   spec D1 price (d1_1k, d1_10k) and the lead changes are a separate CHANGES list (s3, s8, s9), shown as table bom_changes.
#   LEAD_ADJ and lin_adj() removed; line totals are interpolated per line. Rim and moulded plastics priced by weight.
# - Cartridge: CART_ELEMENTS_D3 build-up for the flat mini-pleat disc (lead 9.2); line 8 and the consumables use it.
#   Life range for the consumable tables is 19 / 30 / 37 cooks (spec D3 5.2).
# - Section 9 changes: basket Ø148 flat tray, flame-trap band 11.5 mm, check-skirt deleted, thicker G1/G2, nut posts and
#   locking tab, red LEDs, load switch, 3 A pack connector. Tooling: LSR tool -$1k; cartridge and basket tools renamed.
#   Cost-down MCU step changed to a 24-32-pin part (lead 9.6). Soft-tool savings now read from the BOM lines' pilot prices.
# - Prototype lists per lead 9.2, 9.6 and 9.7 (see REVISION_NOTES above); RB parcels 7; duty set updated.
# - Markdown: new tables bom_changes and cartridge_elements (D1 vs D3); revised labels; new prose values.
