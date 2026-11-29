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

Main sources: docs/V2_lead_decisions.md (binding, sections 1-12), CAD V4 as built (cad/PARAMS_v4.md with its
supplier notes for the basket, cad/out_v4/mass_table.json, checks.txt, parts.json; lead 12.2 item 10 makes it the
authority for every dimension and mass), docs/electronics.md revision 3 Part B (head board, deck board, flex),
docs/_d4_notes_electronics.md, docs/V2_design_spec_draft.md section 4 (the D1 base prices, tooling list and cost
formula), research/K12 (cost method, freight, fees, stainless process steps), research/K11 (certification),
research/K04, K06, K08, K10, and research/P01-P04, R01, R02.

Revision of 23 Nov 2026 (D4): lead sections 10 to 12 and CAD V4 costed. Each BOM line keeps its spec D1 price;
the lead's changes are listed by section (s3, s8, s9 and now s10 = sections 10 to 12 with CAD V4). The stepped
basket and its sleeve are built up by process step (BASKET_ELEMENTS), the cartridge element table has a D4 column,
the head/deck electronics split, the 125 C deck-board parts and the 2.6 A flex are priced, masses are CAD V4,
tooling has D3 and D4 columns, and the prototype lists carry the D4 test needs. Two new cost risks (the cone
perforation route and the 125 C deck-board parts) and a +$10 price step are tabulated.
Earlier revision (D3): lead sections 8 and 9 (flat mini-pleat cartridge, basket with a flat tray, check-skirt
deleted, red LEDs, fan-supply switch, >= 3 A pack connector, CAD v3 masses).
"""
import csv
import json
import math
import os
import sys
from contextlib import contextmanager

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
    "with the 7530, docs/electronics.md A3 Q5); no price change. G0-22 donor panels now at least 146 x 146 mm (lead 10.2 cartridge).",
    # The D4 note with its numbers is appended at run time (d4_revision_note), so it always matches the model.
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
  notes="Measure the frame and wheel and read the label first (P01). Reaches the Low and Medium cold-equivalent points, not High "
        "(spec D3 4.4, on the D3 stack [pending D4 model]).")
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
P("G0-06", G0, "Printed rig parts", "Filament (PETG or ASA) for the 100 mm duct, flat-sheet holder, ISO orifice plate, Ø146 frames and test caps for the Ø138 cut discs, a printed stepped Ø148 basket (cone r 50 to 41 with the R1.5 T2.0 holes) for the path test",
  "makerspace / own printer", "", 25, 1, "recalled", "recalled", "K06 A7; spec F0, F1; CAD V4", notes="Cold side only.")
P("G0-07", G0, "Particulate media, candidate 1 (lead decision D3)", "F9/E10-low wet-laid glass-microfibre media, about 1 m2 sample",
  "Ask Hollingsworth & Vose, Lydall/Alkegen or Ahlstrom for samples; else a 'glass fibre filter media' sheet (Amazon/eBay)",
  "", 40, 1, "unverified", "recalled", "K06 A7/A8 ($15-40/m2, LOW); no P02 source",
  order_first=True, notes="Sample requests can take 2-4 weeks. Confirm it is glass, not PP electret.")
P("G0-08", G0, "Particulate media, candidate 2 (lead decision D3)", "E10 wet-laid glass-microfibre media, about 1 m2 sample",
  "same as G0-07", "", 40, 1, "unverified", "recalled", "K06 A7 ($15-40/m2, LOW)", order_first=True)
P("G0-09", G0, "Particulate media, candidate 3 (lead decision D3; charged H12-H13 composite)",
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
  "Flat mini-pleat panel filter: pleat depth 10-12 mm, pitch about 2-3 mm, face at least 146 x 146 mm (one Ø138 disc per square, for a Ø146 frame), glass-fibre (HEPA/EPA-type) media preferred",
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
  notes="If -22 is not stocked, buy -150-493-20 or -140-454-20 ($13.39, P01). Reaches Low and the 3.65 L/s Medium hot, not High "
        "(spec D3 4.4, on the D3 stack [pending D4 model]). Rated 70 C, below the 73-78 C exhaust over a 230 C pan [pending D4 model] "
        "(spec Issue 18): treat it as a consumable mule fan.")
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
  "own / makerspace scrap", "", 5, 1, "recalled", "recalled", "K08 s8.1 stage A; K11 13.3 test 3 (auditor)",
  notes="Rule S1 (lead 12.1 item 5): in the Rev A head with the 0.3 W heater RA-47 beside it, still air; under 48 C after a 20-minute "
        "cook at Medium and under 55 C after 60 minutes at any speed with the step-up applied by hand at 52 C, before any live cell goes in the head.")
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
# RA-30 (D3 basket blanks: flat tray with a lip and a perforated band) removed in D4: that basket no longer exists.
# The stepped basket blanks are RA-53 (Rev A) and RB-30 (Rev B).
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
  "K08 ($25-90); K10 C7", category="instrument",
  notes="With RA-49 it gives 8 channels: make-up air in the inlet gap, exhaust, dummy cell in the head, head air, room, pan and two dome or spare (lead 12.1 items 4 and 7).")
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
# ---- Rev A additions for D4 (lead sections 10 to 12, electronics.md revision 3)
P("RA-47", RA, "S1 heater (lead 12.1 item 5)", "82 ohm 2 W metal-oxide or wirewound resistor (0.30 W at 4.95 V), 2 pieces; mounted on a scrap of FR-4 the size of one head-board half with a 26 AWG silicone pair",
  "DigiKey / Mouser (commodity)", "", 1.00, 2, "recalled", "recalled", "electronics.md A3 (RH), A10; _d4_notes_electronics item 36",
  notes="Stands in for the head electronics during S1. Feed 4.95 V from the bench supply (G0-02; free while the pod's cell runs the electronics) "
        "or a 5 V USB supply (0.28-0.34 W; measure at the resistor). 1-2 mm from the dummy cell, not touching it. Runs for the whole S1 test from switch-on.")
P("RA-48", RA, "NTC test plug set (electronics.md A9 stages 7 and 8)", "1 % metal-film resistors 10 k, 5.9 k, 5.23 k, 4.12 k, 3.9 k, 3.3 k, 3.16 k, 2.7 k, 2.2 k, 1.8 k, 1.0 k, 560, 330, 180 ohm and 33 k, each on its own JST-XH 2-pin pigtail",
  "DigiKey / Mouser (commodity)", "", 8.00, 1, "recalled", "unverified", "electronics.md A3, A9; _d4_notes_electronics item 36",
  notes="3.16 k and 4.12 k test the cell step-up (52 / 48 C), 5.23 k and 5.9 k the charge fold-back (38 / 36 C), 3.9 k and 33 k the charge window; "
        "the low values test the fire stop. Label each plug with its temperature.")
P("RA-49", RA, "Second temperature logger (8 channels in all)", "4-channel K-type thermocouple SD logger, same model as RA-36", "Amazon", "",
  60, 1, "recalled", "recalled", "K08 ($25-90); K10 C7; lead 12.1 items 4 and 7", category="instrument",
  notes="The 20-minute sear, S1 and the gas test log make-up air in the inlet gap, exhaust and head at the same time as the dummy cell, room and pan; "
        "4 channels are not enough. One clock for both loggers (press the button three times at the start, build plan).")
P("RA-50", RA, "Fog source for the dome-sweep and seam tests (lead 10.7, 12.1 item 7)", "Mini fog machine, 400 W class, water-glycol fluid, with a thin metal tube (about 4 mm stainless or copper) to feed fog at the pan floor",
  "Amazon / music store", "", 50, 1, "recalled", "unverified", "K10 flow visualisation ($20-60); build plan, dome-sweep fog test",
  category="instrument",
  notes="Glycol or glycerin fluid only, never an oil-based haze fluid near the hob. The smoke pen and incense of G0-15 serve the seam smoke test. Ventilate after each run.")
P("RA-51", RA, "Seam inserts for the Rev A drum (lead 12.1 item 7)", "One 15-degree and one 30-degree seam insert, printed in PAHT-CF (RA-26), plus three 25-30 degree tape shims for the taped-seam experiment",
  "own printer / makerspace", "", 10, 1, "unverified", "unverified", "lead 12.1 items 5 and 7; CAD V4 seam (4.55 mm face, 6.5 mm passage)",
  notes="Smoke at the seam with a thermocouple in the inlet gap, at switch-on and hot, and after waving a card past the drum. The 30-degree insert is the baseline.")
P("RA-52", RA, "Spare cartridge cap with a 1.5 mm nozzle (lead 12.2 item 4)", "Cap printed in PPS-CF (RA-25) and annealed: as the 2.0 mm cap, with the 12 ribs 0.5 mm lower",
  "own printer / makerspace", "", 10, 1, "unverified", "unverified", "lead 10.4 item 2, 12.2 item 4",
  notes="First fallback if the Rev A fog test shows fume on the glass: a change to the cartridge cap only.")
P("RA-53", RA, "Stepped basket and guard blanks, 2 sets (lead 12.2 item 1)", "Laser-cut 0.76 mm 304 flats: drum strip Ø148 x about 18 mm, flange annulus r 50-74, cone sector developed from the 38-degree cone r 50-41 with the R1.5 T2.0 holes (5 rows, 717), dish Ø82, ledge ring r 72.6-73.65, inlet-guard disc",
  "SendCutSend", "", 45, 2, "web-confirmed", "unverified", "P04 s2 (0.76 mm thinnest 304; $39 minimum order); CAD V4 PARAMS supplier notes",
  notes="Production is 0.35 mm: the 0.76 mm cone has holes twice as long as they are wide, so its pressure drop is higher than production. "
        "OSH Cut 304 shim (about 0.5 mm, P04) is closer if offered. Roll the drum, cone and ledge; join with stainless pop rivets or RTV108 (G0-13), "
        "cure, then bake 2 h at 120-150 C before cooking under it (K09). Mesh sleeve from RA-31 inside the cone. A printed cone serves cold fog runs.")
P("RA-54", RA, "Gas hob for the gas test (lead 12.1 item 4)", "Your kitchen gas hob if you have one; otherwise a single-burner propane stove on a hose to a separate cylinder, with its regulator",
  "hardware / camping store", "", 45, 1, "unverified", "unverified", "lead 9.4, 12.1 item 4; spec A3",
  category="tool",
  notes="Skip it ($0) if you cook on gas. Never a cassette butane stove: a 12 in pan overhangs it and heats the canister. The test runs a medium flame "
        "with the 12 in and the 10 in pan (your own) and logs the inlet gap, exhaust and head (RA-36, RA-49). Fire stop in log-only mode only for A3; second person present.")
P("RA-55", RA, "Carbon monoxide alarm for the gas tests", "Plug-in or battery CO alarm (UL 2034 class)", "hardware store", "", 25, 1,
  "recalled", "recalled", "general practice; lead 12.1 item 4 (gas flame gases reach the inlet)", category="safety",
  notes="S1 and the gas test run in still air with no extractor, so flame gases stay in the kitchen. Open a window between runs.")

# ---- Rev B: looks-like works-like unit (clear PC dome, printed puck), then glass samples (lead section 7)
P("RB-01", RB, "Clear dome (fan-on only)", "LightBulbSurplus 12013-CL clear polycarbonate dome, 12.13 in with 13.13 in flange",
  "LightBulbSurplus", "lightbulbsurplus.com/17-x-12-clear-polycarbonate-dome-lens-cover-12013-cl-flanged",
  96.61, 1, "web-confirmed", "web-confirmed", "P04 #4", order_first=True,
  notes="Order in week 0: it is also the dome of the Rev A fog test in week 3 (lead 10.7). Drill the fallback hole ring (12-16 holes Ø10-12 at r 118) "
        "and tape it shut (RB-26); no hole ring in production glass (lead 12.2 item 6). Unit 1 only. Induction/electric, fan on, pan at or below 230 C, "
        "never unattended (K10). Never use it for S2 (fan-off) or S3 (fire), never on gas.")
P("RB-02", RB, "Printed puck and head, 2 sets", "MJF PA12 dyed black: drum cap band (seam upper wall at 30 degrees, 4 recessed struts), head shell, neck, service top cap (or battery door; spec Issue 12), floating cap",
  "JLC3DP", "", 90, 2, "recalled", "recalled", "K10 C1 ($10-30 per part); CAD V4", order_first=True,
  notes="The lower drum (deck, skirt, bellmouth, sharp seam lower lip), cartridge cap, chimney and frame stay own PPS-CF prints (hot side). "
        "Add vapour smoothing if handled with oily hands.")
P("RB-03", RB, "Light guide", "Clear SLA halo light guide, three segments, sanded to opal; dividers printed or painted black", "JLC3DP / Xometry", "", 20, 2,
  "recalled", "recalled", "K10 D2 ($60-150 for 5)", order_first=True)
P("RB-04", RB, "Custom head board, 5 assembled", "Ø66 4-layer head board in two halves (CAD V4), JLC-assembled: BQ24075-class charger with the fold-back ISET resistor and FET, 24-32-pin MCU, battery-rail switch with soft start, 12 white + 6 amber + 3 red LEDs, pack connector rated 3 A or more; with a separate deck board for the boost (12 V for the Rev B fan, or 5 V) and driver in the drum (RB-27; lead 12.1 item 5)",
  "JLCPCB", "", 300, 1, "recalled", "recalled", "spec 4.4; K10 D2 ($150-400 for 5); electronics.md B1", order_first=True,
  notes="Needs the schematic and layout first; 2-3 weeks after files. Rev B runs tethered from the Rev A electronics box until it arrives (lead 9.7). "
        "What it drives (12 V for the ESC or the 7530, or 5 V) is still open (electronics.md Issue 24).")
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
# RB-12 (D3 basket, second iteration: flat tray and band) removed in D4; the stepped basket's second iteration is RB-30.
P("RB-13", RB, "OEM cartridge samples", "Flat round mini-pleat disc: Ø138 pleat field in a Ø146 comb frame whose lower outer edge seals on the basket ledge, 10 mm pleats at 2.5 mm pitch (about 0.108 m2), F9/E10-low glass media, "
  "potted (PU or silicone, 140 C or more) to an ember-orange PP-GF30 cap ending in a nozzle lip at r 76 with 12 ribs that set a 2.0 mm gap, flared chimney mouth, Ø66 x 22 mm 200 cpsi honeycomb: sample fee, about 20 pieces, air freight",
  "Round H13 + carbon disc OEMs on Alibaba / Made-in-China (P02 shows a 100 x 20 mm disc)", "", 400, 1, "unverified", "unverified",
  "P02 s2 (listing band $2.98-4.50 at MOQ 100); spec 4.4, 5.2; CAD V4", order_first=True,
  notes="RFQ in week 0 (spec 9.4). Ask whether the frame must be flame-retardant or metal (lead 9.8), the rib-height tolerance and how they check it, "
        "a price for a cap with a 1.5 mm nozzle (fallback), and whether they can sample with printed or machined caps and frames.")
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
P("RB-21", RB, "Taller swap-in cap for the 7530 fallback (lead 9.7)", "MJF PA12 dyed black drum cap band, 14 mm taller, with the 30-degree seam's upper wall and 4 struts; takes the CBM-7530 (RB-05)",
  "JLC3DP", "", 25, 2, "recalled", "recalled", "K10 C1 ($10-30 per part); CAD V4 seam", order_first=True,
  notes="Order it with RB-02, so Rev B never waits on the wheel. Keep the seam geometry of the baseline drum (30 degrees, 6.5 mm passage, sharp lower lip).")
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
# ---- Rev B additions for D4 (lead sections 10 to 12, electronics.md revision 3)
P("RB-26", RB, "Hole ring in the PC dome (lead 10.7, 12.2 item 6)", "Step drill 4-12 mm (or a plastics hole saw) for the 12-16 holes Ø10-12 at r 118, plus high-temperature aluminium foil tape to keep them shut",
  "hardware store", "", 25, 1, "recalled", "unverified", "lead 10.4 item 4, 10.7; build plan, PC dome preparation", category="tool",
  notes="Prototype experiment only; production glass has no hole ring. Low speed, water only, no push at breakthrough; inspect each edge for cracks.")
P("RB-27", RB, "Deck boards and power flexes for the in-head board, 5 of each", "Small 2-layer deck board (high-Tg FR-4, ENIG) JLC-assembled with the boost for the Rev B fan, the driver, the shunt and the Hall switch; flex for the neck with 3 mm power traces (1 oz) and stiffeners, soldered at the deck end",
  "JLCPCB", "", 150, 1, "recalled", "unverified", "electronics.md B1, B6; K10 D2 ($150-400 for 5 boards, scaled to a small 2-layer board plus flex)", order_first=True,
  notes="Ordered with RB-04 in one parcel. The flex carries the switched battery rail (up to 2.6 A): no ZIF connector on the power pair (electronics.md B6). "
        "Rev B parts need not be 125 C grade; production parts must (Issue 35).")
P("RB-28", RB, "Second set of thermocouples", "Glass-braid K-type thermocouples, 30-36 AWG, 10 pieces", "Amazon / Omega", "", 3, 10,
  "recalled", "recalled", "K10 C7 ($2-6 each); build plan 'order the Rev B long-lead items'", category="instrument",
  notes="Rev B unit 1 (PC dome: hub, mid-radius and edge of the dome, inlet gap, exhaust, head) while the Rev A set stays on the mule.")
P("RB-29", RB, "Dummy cells for the two Rev B heads", "Aluminium 18 x 65 mm slug with a thermocouple taped on (never a dead or discharged Li-ion cell)",
  "own / makerspace scrap", "", 5, 2, "recalled", "recalled", "K11 13.3; lead 12.1 item 5 (S1)",
  notes="Each looks-like head carries one; S1 runs again in the Rev B head with the 0.3 W heater (RA-47).")
P("RB-30", RB, "Stepped basket, second iteration, 2 sets", "As RA-53, with the changes from the Rev A fog test", "SendCutSend", "", 45, 2,
  "web-confirmed", "unverified", "P04 s2; CAD V4")

# China-origin prototype purchases that pay import duty now that de minimis is suspended (K12 4.4).
# RB-20 (eBay) is left out: the seller's country is not known.
PROTO_CN_IDS = {"G0-10", "G0-11", "RB-02", "RB-03", "RB-04", "RB-13", "RB-14", "RB-15", "RB-16", "RB-19", "RB-21", "RB-27"}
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
# 2. PRODUCTION BOM (D4 parts: CAD V4 as built, lead sections 10 to 12) plus 50- and 300-unit pilot routes
# ---------------------------------------------------------------------------------------------
# Each line is a D4 part with its CAD V4 mass in grams (cad/out_v4/mass_table.json; lead 12.2 item 10 makes CAD V4
# the authority) and, for the record, its CAD v3 mass (mass_v3; the D3 basis). Line numbers follow spec 4.1
# ("2a" is the rim trim band). Line 9 = CAD parts puck_deck + puck_hooks; line 10 = puck_shell + reveal_liners +
# struts; line 17 = usb_c + g3_seal + misc_not_modelled; the deck board of electronics.md B6 is not in CAD V4.
# d1_1k, d1_10k: the spec D1 4.1 ex-works component price of the line the part replaces (recalled; K12 method).
#   The model price of a line = its D1 price + the lead changes listed in CHANGES below (s3, s8, s9, s10).
# c50, c300: pilot routes for the D4 part (unverified estimates built from K12 6.2/3.2/3.3, K10 D2, P01-P04).
# cn50/cn300: True if bought directly from China by the founder (pays duty at the pilot stage).
BOM = [
    dict(id=1, sub="Dome", part="Dome glass Ø280 x 3.0 mm, R 172 (66 mm rise), Ø92 polished hole, graphite frit bands (20 mm at the hole, 8 mm at the edge); no hole ring (lead 12.2 item 6)",
         material="Tempered soda-lime float; cut, edge, drill, frit, bend on a stock high-dome form, temper", mass=542.35, mass_v3=541.41,
         d1_1k=3.20, d1_10k=2.40, k12="3.50 (300 mm x 4 mm)",
         anchor="P04: stock 30 cm lids $1.1-1.3, silicone-rim lids $1.6-3.0 FOB [WEB]; custom hole not quoted",
         c50=19.0, route50="Factory sample lot: about $11 a piece on the deeper form + about $8 courier share; no frit", cn50=True,
         c300=9.5, route300="Short run: about $6.50 a piece + $3 freight; frit from a soft screen", cn300=True),
    dict(id=2, sub="Dome", part="Stepped rim, 4 seats for 10-12.5 in pans on one seat plane (r 126-166; the 10 in seal fin about 7 mm longer), platinum silicone 55A, heat-stabilised, warm grey",
         material="Compression moulded, post-cured; moulded bead for the trim band", mass=107.67, mass_v3=94.16, d1_1k=1.90, d1_10k=1.40,
         k12="2.70 (200 g rim)", anchor="K12 3.4: $6-10 per kg finished [LOW]",
         c50=10.6, route50="HCR compression moulding from a soft aluminium tool", cn50=True,
         c300=5.6, route300="Same soft tool", cn300=True),
    dict(id="2a", sub="Dome", part="Rim trim band, brushed 304, 0.3 mm x 5 mm flat ring r 157.4-162.4 (baseline; not fitted in the all-silicone fallback)",
         material="Edgewise-roll the strip, butt-weld, flatten, brush; held by a rolled edge over the rim's moulded bead, no adhesive (lead 9.8)", mass=11.55, mass_v3=45.07,
         d1_1k=0.0, d1_10k=0.0, k12="none", anchor="K12 3.3.3: stamped 304 rings $0.90-1.90 at 1k [recalled]",
         c50=8.0, route50="Laser-cut 0.3 mm 304 shim strip, rolled edgewise, spot-welded, hand-brushed", cn50=False,
         c300=4.0, route300="Same, on a rolling fixture", cn300=False),
    dict(id=3, sub="Hub and nut", part="Hub (flange r 54, R3 rounds at the step and the turn into the annulus), PPS-GF40 food-contact grade", material="Injection, slides for the external thread",
         mass=30.53, mass_v3=34.09, d1_1k=1.10, d1_10k=0.75, k12="2.60 for collar + clamp ring (304)", anchor="none",
         c50=35.0, route50="CNC-machined from PPS stock (food-contact grade to be confirmed)", cn50=True,
         c300=4.0, route300="Soft tool with hand-loaded thread inserts", cn300=True),
    dict(id=4, sub="Hub and nut", part="Clamp nut + 6 posts (landing on the cartridge cap at r 58) + locking tab, PPS-GF40",
         material="Injection, unscrewing core", mass=23.72, mass_v3=22.58, d1_1k=0.70, d1_10k=0.45, k12="(in line 3)", anchor="none",
         c50=23.0, route50="CNC-machined from PPS stock", cn50=True,
         c300=3.3, route300="Soft tool with hand-loaded thread insert", cn300=True),
    dict(id=5, sub="Hub and nut", part="Glass gaskets G1, G2, LSR 50A, 1.5-2 mm thick (lead 9.8; CAD V4 draws 1.2 mm); no check-skirt (lead 9.2)",
         material="LSR moulding", mass=8.96, mass_v3=10.86, d1_1k=0.45, d1_10k=0.30, k12="1.00 (gasket set)", anchor="none",
         c50=2.7, route50="Cast in printed moulds (food-safe platinum casting silicone)", cn50=False,
         c300=2.0, route300="Compression plates (soft tool)", cn300=True),
    dict(id=6, sub="Basket", part="Stepped basket, 304, 0.35 mm: solid drum Ø148 with a rolled rim and hooks, solid flange r 50-74 falling 1 mm outward, perforated cone r 50-41 at 38 degrees (R1.5 T2.0, 717 holes, 12.67 cm2 open), solid dish Ø82, welded ledge ring for the cartridge seal",
         material="Draw, restrike, trim, curl, form hooks; laser-perforate the cone after forming; weld the ledge; bead-blast, electropolish, passivate (lead 9.8; table basket_elements)", mass=61.09, mass_v3=55.39,
         d1_1k=2.40, d1_10k=1.70, k12="2.90 (basket)", anchor="K12 3.3.2: drawn basket with a laser-slotted band about $1.9 at 5k [LOW]",
         c50=18.0, route50="Spun on a mandrel in 0.4-0.5 mm 304, cone laser-perforated on a rotary fixture, ledge ring welded, electropolished", cn50=True,
         c300=11.0, route300="Same route, on fixtures", cn300=True),
    dict(id=7, sub="Basket", part="Flame-trap sleeve, 2 x 40-mesh 304 (0.18 mm wire), a cone ring fixed inside the perforated cone (mesh face 28.7 cm2)", material="Cut the sector, roll to a cone, seam-weld, tack inside the cone",
         mass=4.60, mass_v3=8.57, d1_1k=0.70, d1_10k=0.45, k12="0.70 (mesh pad)", anchor="P04: Alcobra 40-mesh cloth $13.62-37.48 per sheet [WEB]",
         c50=3.5, route50="Cut from woven cloth, rolled to a cone, crimped", cn50=False,
         c300=1.2, route300="Same, on a fixture", cn300=False),
    dict(id=8, sub="Cartridge", part="Cartridge, fitted: flat mini-pleat disc (Ø138 field in a Ø146 comb frame sealing on the basket ledge, 10 mm pleats, about 0.108 m2) potted to an ember-orange cap with a nozzle lip at r 76 and 12 ribs, flared chimney mouth; honeycomb Ø66 x 22; LSR seals G4, G5; magnet; pouch",
         material="Filter OEM: pleat, load into the comb frame, cut round, pot to the cap skirt (PU or silicone, 140 C or more), insert honeycomb, 2K seals, check the rib height",
         mass=84.31, mass_v3=83.25, d1_1k=2.40, d1_10k=1.70, k12="1.80 each (two-cartridge line 3.60)",
         anchor="P02: round H13 + carbon discs (100 x 20 mm) listed at $2.98-4.50 at MOQ 100; honeycomb block $2 at 500+, $1 at 5k+ [WEB]",
         c50=9.9, route50="OEM sample run (MOQ about 100)", cn50=True,
         c300=5.5, route300="OEM short run with soft-tooled cap, chimney and comb frame", cn300=True),
    dict(id=9, sub="Puck", part="Lower drum: deck, skirt to the bottom edge, bellmouth, sharp seam lower lip; hooks; PBT-GF30 V-0 (PPS-GF40 if tests A3/S2 require it), hooks black PPS", material="Injection; the lip edge on the parting line",
         mass=38.26, mass_v3=25.75, d1_1k=0.90, d1_10k=0.60, k12="(6-part plastics set 4.60)", anchor="none",
         c50=9.5, route50="Own print in PPS-CF, annealed", cn50=False,
         c300=7.2, route300="Own print / print farm", cn300=False),
    dict(id=10, sub="Puck", part="Drum cap band (R4 edge, seam upper wall at 30 degrees, 4 recessed struts, motor boss), PBT-GF20 V-0; matte-black seam passage and struts",
         material="Injection, VDI 24-27 texture, lifters for the leaning struts; masked matte-black spray in the seam", mass=30.90, mass_v3=41.22, d1_1k=0.90, d1_10k=0.60, k12="(in plastics set)", anchor="none",
         c50=12.0, route50="MJF PA12 dyed, coated (priced by volume)", cn50=True, c300=9.8, route300="MJF PA12 dyed, coated", cn300=True),
    dict(id=13, sub="Puck", part="Inlet guard (304, 0.5 mm perforated) + PET felt liners", material="Pierce; die-cut",
         mass=9.98, mass_v3=9.98, d1_1k=0.45, d1_10k=0.30, k12="none", anchor="none",
         c50=4.0, route50="Laser-cut sheet + hand-cut felt", cn50=False, c300=2.0, route300="Same", cn300=False),
    dict(id=14, sub="Fan", part="Fan: Ø80 backward-curved wheel + outer-rotor 5 V BLDC, balanced G2.5, rated 120 C continuous (lead 9.4); acceptance points to come from the D4 system model",
         material="Fan OEM, custom wheel tool", mass=31.72, mass_v3=31.72, d1_1k=4.50, d1_10k=3.20, k12="4.00 (75-85 mm BLDC)",
         anchor="K04: $4-7 at 1-3k [MED]; P01: catalog 7530 $9.75-10.21 at 200-600 [WEB]",
         c50=17.0, route50="Catalog Same Sky CBM-7530BF-150 in the taller cap (+14 mm, lead 9.7; P01: about $23 at 1, $14 at 200)", cn50=False,
         c300=14.0, route300="Same catalog blower at the 200-piece price (P01)", cn300=False),
    dict(id=11, sub="Grip head", part="Head shell, neck, service top cap, PBT V-0 (battery access still open, spec Issue 12)",
         material="Injection, family tool", mass=19.32, mass_v3=19.35, d1_1k=1.20, d1_10k=0.80, k12="(in plastics set)", anchor="none",
         c50=11.6, route50="MJF PA12 dyed, coated (priced by volume)", cn50=True, c300=8.5, route300="MJF PA12 dyed, coated", cn300=True),
    dict(id=12, sub="Grip head", part="Halo light guide, three segments with black dividers (material and flammability class open, lead 9.8) + floating cap (PBT)",
         material="Injection, polished tool", mass=4.43, mass_v3=4.43, d1_1k=0.50, d1_10k=0.35, k12="0.47 (light pipe)", anchor="none",
         c50=10.0, route50="Clear SLA light guide + MJF cap", cn50=False, c300=8.0, route300="Same", cn300=False),
    dict(id=15, sub="Cell pack", part="Cell pack: 18650 3.0 Ah 30Q class (75 C discharge), protection 5 A or more, 72-77 C resettable TCO, NTC (the cell sensor for the 52 / 48 C step-up), 5 A fuse, keyed latching connector rated 3 A or more (not JST-PH)",
         material="Pack house, UN 38.3 + IEC 62133-2", mass=50.0, mass_v3=50.0, d1_1k=3.80, d1_10k=3.00, k12="2.70 (cell + TCO, no pack)",
         anchor="K08 7.1: certified pack $3.20-5.50 (Korean/Japanese cell) [LOW-MED]",
         c50=15.5, route50="Off-the-shelf certified single-cell pack, 30Q-class, with a 3 A or larger connector, UN 38.3 + IEC 62133-2 reports on file (K11 3.2 A); TCO, NTC, fuse in the harness; not yet sourced", cn50=False,
         c300=6.7, route300="Pack house small run", cn300=True),
    dict(id=16, sub="Electronics", part="PCBA: head board Ø66 4-layer in two halves (charger with the fold-back ISET resistor and FET, 24-32-pin MCU, battery-rail switch with soft start, 12 white + 6 amber + 3 red LEDs, no accelerometer) and a deck board in the drum (boost, driver, shunt and amplifier, Hall switch; every part rated 125 C ambient); coated, programmed, tested",
         material="SMT on two boards; acrylic or silicone coat (head), silicone coat (deck); flash, test", mass=9.0, mass_v3=9.0, d1_1k=6.80, d1_10k=5.00, k12="3.60 (2-layer, Chinese parts)",
         anchor="P03: BQ24075 $0.47-0.56, TPS61022 $0.86, ATtiny3217 $0.97-1.02 at 1k [WEB]; K08 7.1 $7.18 typical",
         c50=16.5, route50="JLC-assembled head and deck boards, Western ICs, hand-coated (12 V boost on the deck board for the 7530)", cn50=True,
         c300=8.6, route300="Same boards, 300-off", cn300=True),
    dict(id=17, sub="Electronics", part="Flex through the neck for the 2.6 A battery rail (3 mm traces at 1 oz or 1.5 mm at 2 oz, adhesiveless polyimide, soldered at the deck end), glass-bead exhaust NTC, 170 C NC thermostat, grommets, screws, inserts, USB-C receptacle, G3 seal",
         material="Purchased", mass=10.88, mass_v3=10.88, d1_1k=1.00, d1_10k=0.70, k12="0.95 (hardware, wiring, NTC leads)", anchor="none",
         c50=13.5, route50="Catalog parts, JLC flex, hand-made harness", cn50=False, c300=6.8, route300="Same, kitted", cn300=False),
    dict(id=18, sub="Packaging", part="Kraft box for a Ø332 lid 135 mm tall overall (CAD V4), pulp cradle (glass rim-supported), manual, 0.5 m USB-C cable",
         material="Print and pack vendor", mass=0, mass_v3=0, d1_1k=2.80, d1_10k=2.10, k12="2.90 + cable 0.65", anchor="none",
         c50=8.5, route50="Short-run kraft box, die-cut corrugated insert", cn50=False,
         c300=5.1, route300="Digital short-run box", cn300=False),
]
BOM.sort(key=lambda l: float(str(l["id"]).replace("a", ".5")))   # spec D3 4.1 order: 1, 2, 2a, 3 ... 18
LINE = {l["id"]: l for l in BOM}
ROUTE_1K = {1: "Lid factory, existing high-dome mould; glass jig + frit screen ($2k)",
            2: "Compression tool ($3.5k); ask whether the pilot aluminium tool can run the first 1k",
            "2a": "Edgewise ring roller, weld, flattening and brushing fixtures ($2.5k, added)",
            3: "Hub + nut family steel tool with slides ($11k)", 4: "In the hub + nut family tool (unscrewing core)",
            5: "LSR tool for G1 and G2 ($3k; no skirt cavity)",
            6: "Draw, restrike and trim-curl-hook dies; rotary laser fixture for the cone; ledge weld fixture ($9.5k)",
            7: "Cone-forming and seam-weld fixture ($1k)",
            8: "Cap + chimney + comb-frame family with the 12 nozzle ribs ($8k) + 2K seal over-mould ($3k) + honeycomb die ($2k) + round-cut, comb-loading and potting fixtures ($2k)",
            9: "Lower-drum tool, sharp seam lip on the parting line ($9.5k)",
            10: "Cap-band tool with 4 lifters for the leaning struts ($9k) + masking fixtures for the matte-black seam ($0.5k)",
            11: "Head / neck / top-cap family ($11k)",
            12: "Own polished light-guide tool ($3k, added to the spec list)", 13: "Guard die ($1.5k)",
            14: "Custom wheel tool ($5k) + motor NRE ($3k) at the fan OEM", 15: "Pack house; pack certification (section 6.4)",
            16: "No tool; end-of-line fixtures incl. the deck-board power test ($3.5k)", 17: "No tool", 18: "Pulp cradle tool, dies, plates ($2.5k, added)"}
SHORT = {1: "Dome glass", 2: "Stepped rim", "2a": "Rim trim band", 3: "Hub", 4: "Clamp nut + posts", 5: "Glass gaskets G1/G2",
         6: "Stepped basket Ø148", 7: "Flame-trap sleeve (cone)", 8: "Cartridge (flat disc, fitted)", 9: "Lower drum (deck, skirt, seam lip)",
         10: "Drum cap band (seam, struts)", 11: "Head shell, neck, top cap", 12: "Halo light guide + cap", 13: "Inlet guard + felt",
         14: "Fan (wheel + motor)", 15: "Cell pack", 16: "PCBA (head + deck boards)", 17: "Flex, sensors, thermostat, fixings",
         18: "Packaging + cable"}
PACKAGING_MASS_G = 465   # K12 2.1 (400-450 g for a 33 cm box; recalled) + about 40 g for the larger lead-s8 box (unverified)
MASS_D1_G = 944          # spec D1 4.2, complete lid
MASS_V3_G = 1097.6       # CAD v3, complete lid (the D3 basis)
MASS_TARGET_G = 1100     # lead 10.6: target 1,100 g
MASS_LIMIT_G = 1120      # lead 10.6: hard limit 1,120 g
MASS_ALL_SILICONE_G = 1069.4   # CAD V4 totals: all-silicone rim variant (no trim band; the rim flange is filled)
GLASS_G = 537.25         # CAD V4: glass 280 x 3.0, R 172
LID_HEIGHT_MM = 135.3    # CAD V4: rim underside to head top (CAD v3: 138.6); 133 mm above every pan rim

# Moulded-plastic parts whose CAD mass differs from their D1 allocation are re-priced at a marginal rate per
# gram (resin plus cycle time). The rate is the one the earlier section-8 estimate implied (-3 g for -$0.04 at 1k
# and -$0.03 at 10k). Unverified.
PLASTIC_PER_G = (0.0133, 0.010)
MASS_D1_LINE = {2: 76, 3: 32, 4: 16, 9: 30, 10: 25, 11: 25}   # spec D1 4.1 masses (g)


def by_mass(line_id, rate_1k, rate_10k, key="mass"):
    """Price change of a moulded part against its D1 mass, at the plastics rate per gram."""
    dm = LINE[line_id][key] - MASS_D1_LINE[line_id]
    return round(dm * rate_1k, 2), round(dm * rate_10k, 2)


def mass_step(line_id, rate_1k, rate_10k):
    """Price change of a moulded part from its CAD v3 mass to its CAD V4 mass (D4), at the plastics rate per gram."""
    dm = LINE[line_id]["mass"] - LINE[line_id]["mass_v3"]
    return round(dm * rate_1k, 2), round(dm * rate_10k, 2)


def rim_by_weight(key="mass"):
    """Silicone rim priced by weight against the D1 rim (K12 3.4 method), as the earlier section-8 estimate did."""
    f = LINE[2][key] / MASS_D1_LINE[2] - 1
    return round(LINE[2]["d1_1k"] * f, 2), round(LINE[2]["d1_10k"] * f, 2)


# ---- Cartridge: spec D1 4.3 cost elements, the D3 flat disc (lead 9.2) and the D4 disc of CAD V4 (lead 10.2, 12.2),
# built up element by element. Each row: d1, d3, d4 at 1k (USD); basis and status describe the D4 value.
CART_ELEMENTS_D1 = [("Media (glass F9 + 2 PET scrims)", 0.30), ("Honeycomb Ø66 x 22", 0.65), ("Caps + chimney (PP-GF30)", 0.50),
                    ("Potting (PA hot melt)", 0.15), ("Seals G4/G5 (2K)", 0.20), ("Magnet N42SH", 0.05),
                    ("Assembly + test", 0.35), ("Foil pouch", 0.08)]
CART_D1_MEDIA_M2 = 0.118                       # spec D1: radial pack, 0.118 m2
CART_FIELD_M2 = 0.110                          # spec D3 5.2: Ø132 field, 0.110 m2 gross (0.099 net)
CART_PLEATED_M2 = CART_FIELD_M2 / (math.pi / 4)   # the round disc is cut from a square pleat block: the corners are waste
CART_FIELD_M2_D4 = CART_FIELD_M2 * (138 / 132) ** 2   # Ø138 field: 0.120 m2 gross; CAD V4 counts 0.108 m2 net (checks.txt)
CART_NET_M2_D4 = 0.108
CART_PLEATED_M2_D4 = CART_FIELD_M2_D4 / (math.pi / 4)
CART_MEDIA_RATE = 0.30 / CART_D1_MEDIA_M2      # spec D1 media price per m2 (recalled)
CART_CAP_G_D3, CART_CAP_G_D4 = 27.08, 29.29    # cap + chimney, CAD v3 and CAD V4 (g)
CART_ELEMENTS_D3 = [
    dict(element=f"Media: F9/E10-low glass + 2 PET scrims, about {CART_PLEATED_M2_D4:.2f} m2 pleated ({CART_FIELD_M2_D4:.3f} m2 gross in the Ø138 field, {CART_NET_M2_D4} m2 net in CAD V4, plus the corners cut off a square pleat block)",
         d1=0.30, d3=round(CART_MEDIA_RATE * CART_PLEATED_M2, 2), d4=round(CART_MEDIA_RATE * CART_PLEATED_M2_D4, 2),
         basis=f"spec D1 rate (${CART_MEDIA_RATE:.2f}/m2: $0.30 for {CART_D1_MEDIA_M2} m2) x pleated area (D3: {CART_PLEATED_M2:.2f} m2 for the Ø132 field)",
         status="rate recalled; area from CAD V4"),
    dict(element="Honeycomb Ø66 x 22, 200 cpsi (raised 1.75 mm in the chimney; same plug)", d1=0.65, d3=0.65, d4=0.65,
         basis="spec D1; P02: 100 x 100 x 50 blocks $1-2 at volume, a plug is about 15 % of a block", status="recalled (web anchor P02)"),
    dict(element=f"Cap (cone, skirt, nozzle lip at r 76 with 12 ribs, flared chimney mouth) + chimney with bayonet ears, PP-GF30, ember orange, {CART_CAP_G_D4:.0f} g",
         d1=0.50, d3=0.50, d4=round(0.50 + (CART_CAP_G_D4 - CART_CAP_G_D3) * PLASTIC_PER_G[0], 2),
         basis=f"D3 estimate + {CART_CAP_G_D4 - CART_CAP_G_D3:.1f} g at the plastics rate; the rib heights set the 2.0 mm nozzle: a tool cost, not a piece cost",
         status="unverified"),
    dict(element="Comb frame Ø146, PP-GF30, 7 g; its lower outer edge seals on the basket ledge", d1=0.0, d3=0.20, d4=0.20,
         basis="K12 3.6.2: PP frame 8-12 g $0.10-0.25 at 5-10k; upper half at 1k (CAD V4 frame 6.9 g against 8.9 g)", status="unverified (recalled band)"),
    dict(element="Perimeter potting to the cap skirt, PU or silicone rated 140 C or more, about 4 g", d1=0.15, d3=0.20, d4=0.20,
         basis="K12 3.6.2: PU potting $0.06-0.15; high-temperature grade and dispensing added", status="unverified"),
    dict(element="Seals G4 (chimney lip), G5 (cap-skirt bead), 2K LSR", d1=0.20, d3=0.20, d4=0.20, basis="spec D1", status="recalled"),
    dict(element="Magnet N42SH", d1=0.05, d3=0.05, d4=0.05, basis="spec D1", status="recalled"),
    dict(element="Assembly + test: load the pleats into the combs, cut round, pot and cure, fit the honeycomb, pressure-drop check, rib-height (nozzle) and frame-edge gauge", d1=0.35, d3=0.45, d4=0.50,
         basis="spec D1 $0.35 + $0.10 for comb loading and the potting cure (D3) + $0.05 for the nozzle and seal-edge gauge (D4)", status="unverified"),
    dict(element="Foil pouch (for the Ø152 cap lip)", d1=0.08, d3=0.08, d4=0.08, basis="spec D1", status="recalled"),
]
CART_OEM_MARKUP = 2.40 / 2.28     # spec D1: OEM selling price $2.40 on $2.28 of elements at 1k
CART_10K_RATIO = 1.70 / 2.40      # spec D1: $1.70 at 10k against $2.40 at 1k
CART_D3_ELEMENTS_1K = round(sum(e["d3"] for e in CART_ELEMENTS_D3), 2)
CART_D3_1K = round(CART_D3_ELEMENTS_1K * CART_OEM_MARKUP, 2)
CART_D3_10K = round(CART_D3_1K * CART_10K_RATIO, 2)
CART_D4_ELEMENTS_1K = round(sum(e["d4"] for e in CART_ELEMENTS_D3), 2)
CART_D4_1K = round(CART_D4_ELEMENTS_1K * CART_OEM_MARKUP, 2)
CART_D4_10K = round(CART_D4_1K * CART_10K_RATIO, 2)

# ---- Stepped basket (line 6) and its flame-trap sleeve (line 7), built up by process step (lead 12.2; CAD V4
# PARAMS supplier notes: draw, perforate after forming, weld the ledge, finish bead-blast, weld, electropolish,
# passivate). Rates from K12 3.3.2 (a drawn 304 basket with a laser-slotted band, about $1.9 at 5k) at 1k and 10k.
CONE_HOLES = 717                  # CAD V4: R1.5 T2.0, 5 rows, 12.67 cm2 open
LASER_RATE_S = 0.45 / 35          # K12 3.3.2: rotary fiber laser $0.45 for 35 s (about $0.013 a second, est.)
LASER_S_PER_HOLE = 0.10           # est.: 1.5 mm hole in 0.35 mm 304 with a scanner (wobble) head, part indexing included
LASER_LOAD_S = 15.0               # est.: load, locate, unload
VOL_FACTOR = (1.08, 0.95)         # est.: set-up and first-article share at 1k; a slightly faster cell at 10k
BASKET_MARGIN = 0.25              # K12 3.3.2: supplier margin 25 %


def laser_cost(s_per_hole, load_s=LASER_LOAD_S, rate=LASER_RATE_S):
    t = CONE_HOLES * s_per_hole + load_s
    return t, round(t * rate * VOL_FACTOR[0], 2), round(t * rate * VOL_FACTOR[1], 2)


_LASER_T, _LASER_1K, _LASER_10K = laser_cost(LASER_S_PER_HOLE)
BASKET_ELEMENTS = [
    dict(line=6, element="Coil: 0.35 mm 304 2B, about 100 g gross (a 190 mm square) for the 61 g part", c1k=0.40, c10k=0.33,
         basis="K12 3.3.1: China coil $2.2-3.0/kg at 0.5-0.8 mm; $3.3-4.0/kg assumed for 0.35 mm", status="unverified"),
    dict(line=6, element="Blank and draw: one draw (blank about Ø186 on the Ø148 drum, ratio about 1.26, 24 mm deep)", c1k=0.32, c10k=0.22,
         basis="K12 3.3.2: blank and draw $0.25 at 5k", status="unverified (recalled rate)"),
    dict(line=6, element="Restrike: the 38-degree cone, the 1 mm flange slope, a flat dish", c1k=0.16, c10k=0.11,
         basis="K12 3.3.2: redraw / size $0.12 at 5k", status="unverified (recalled rate)"),
    dict(line=6, element="Trim, curl the rim (tube r 0.7), form the hooks", c1k=0.25, c10k=0.18,
         basis="K12 3.3.2: trim and flange $0.15 at 5k, plus the curl", status="unverified"),
    dict(line=6, element=f"Perforate the cone after forming: {CONE_HOLES} holes Ø1.5 (R1.5 T2.0, 5 rows) on a rotary / 5-axis fiber laser, about {_LASER_T:.0f} s a part ({LASER_S_PER_HOLE} s a hole plus loading); burrs outside, inside cleaned by the bead-blast",
         c1k=_LASER_1K, c10k=_LASER_10K,
         basis="K12 3.3.2: rotary laser $0.45 for 35 s; route per the CAD V4 supplier notes (alternatives in basket_routes)", status="unverified"),
    dict(line=6, element="Ledge ring r 72.6-73.65, 0.4 mm: butt-welded flat ring, laser-stitched inside the drum at z -31.05 (the cartridge sealing face)", c1k=0.25, c10k=0.17,
         basis="estimate; a rolled-in bead could replace the ring (ask the stamping house)", status="unverified"),
    dict(line=6, element="Finish in the lead 9.8 order: bead-blast, weld, electropolish, passivate", c1k=0.40, c10k=0.30,
         basis="K12 3.3.6: passivation $0.10; electropolish +$0.15-0.40", status="unverified (recalled band)"),
    dict(line=6, element="Inspect (hole count by camera, flange flatness, ledge) and pack", c1k=0.12, c10k=0.08,
         basis="K12 3.3.2: $0.08 at 5k", status="unverified (recalled rate)"),
    dict(line=7, element="Mesh: two layers of 40-mesh 304 cloth (0.18 mm wire), a developed cone sector of about 31 cm2 each plus nesting waste", c1k=0.10, c10k=0.07,
         basis="about $11/m2 for China cloth assumed (P04's retail sheet is about 15 times that)", status="unverified"),
    dict(line=7, element="Cut the sector, roll it into a cone, seam-weld", c1k=0.15, c10k=0.10, basis="estimate", status="unverified"),
    dict(line=7, element="Fit inside the cone; tack-weld at the solid margins above and below the holes, before electropolishing", c1k=0.18, c10k=0.13,
         basis="estimate", status="unverified"),
]


def basket_line(line, key):
    return round(sum(e[key] for e in BASKET_ELEMENTS if e["line"] == line) * (1 + BASKET_MARGIN), 2)


BASKET_D4 = {6: (basket_line(6, "c1k"), basket_line(6, "c10k")), 7: (basket_line(7, "c1k"), basket_line(7, "c10k"))}

# Other ways to perforate the cone (cost risk 1). Perforation cost before margin at 1k / 10k, extra hard tooling.
_LASER_SLOW = laser_cost(0.20)
_LASER_FLAT = laser_cost(0.04, load_s=10.0, rate=LASER_RATE_S * 0.6)
BASKET_ROUTES = [
    dict(key="A", route="A. Laser after forming, rotary / 5-axis head with a scanner (costed)", c1k=_LASER_1K, c10k=_LASER_10K, tooling=0,
         note="The CAD V4 supplier notes' route: holes true on the cone, burr side controlled"),
    dict(key="A_slow", route="A, slow: plain 5-axis head, about 0.2 s a hole", c1k=_LASER_SLOW[1], c10k=_LASER_SLOW[2], tooling=0,
         note="High case of the costed route if no scanner head is used"),
    dict(key="B1", route="B1. Perforate the flat blank on a flat-bed laser (fly-cutting, about 0.04 s a hole), then draw", c1k=_LASER_FLAT[1], c10k=_LASER_FLAT[2], tooling=0,
         note="Holes near the two bends distort and the webs (0.5 mm) may crack; the supplier must show measured holes (supplier notes)"),
    dict(key="B2", route="B2. Perforating die with 717 pins in the blanking station, then draw", c1k=0.10, c10k=0.06, tooling=8000,
         note="As B1; how cheap strainers are made; cheapest at volume"),
    dict(key="C", route="C. Cam (wedge) pierce die after forming, indexed sectors, punches normal to the cone", c1k=0.30, c10k=0.20, tooling=15000,
         note="Holes true; a long, costly die build; pays back above about 15,000 baskets"),
    dict(key="D", route="D. Three pieces: drawn drum and flange, a cone rolled from stock perforated R1.5 T2.0 coil, a dish; two laser seams", c1k=0.75, c10k=0.60, tooling=2000,
         note="Not recommended: two seams and crevices in the grease path of a dishwasher part"),
]

# ---- Binding lead decisions that change the spec D1 BOM (each row changes one line; masses are in the lines).
# src: s3 = lead section 3 (controls), s8 = section 8 (founder round 2, geometry), s9 = section 9 (rulings),
# s10 = sections 10 to 12 with CAD V4 as built (D4). The s8 and s9 rows are priced at the CAD v3 masses (D3 basis);
# the s10 rows carry the step from CAD v3 to CAD V4.
_rim1, _rim10 = rim_by_weight("mass_v3")
_rim4 = rim_by_weight("mass")
_hub = by_mass(3, *PLASTIC_PER_G, key="mass_v3")
_nut = by_mass(4, *PLASTIC_PER_G, key="mass_v3")
_deck = by_mass(9, *PLASTIC_PER_G, key="mass_v3")
_shell = by_mass(10, *PLASTIC_PER_G, key="mass_v3")
_head = by_mass(11, *PLASTIC_PER_G, key="mass_v3")
_D3_LINE6 = (LINE[6]["d1_1k"] - 0.05, LINE[6]["d1_10k"] - 0.03)    # D1 price + the s9 change below
_D3_LINE7 = (LINE[7]["d1_1k"] - 0.10, LINE[7]["d1_10k"] - 0.06)
CHANGES = [
    dict(src="s3", line=16, part="Lead s3: accelerometer (LIS2DH12 class) removed from the baseline",
         c1k=-0.50, c10k=-0.35, status="recalled (LIS2DH12 about $0.35-0.60 at 1k + placement)"),
    dict(src="s8", line=1, part="Lead 8.2: R 172 glass, 66 mm rise, about 11 % more glass (541 g with frit)",
         c1k=0.15, c10k=0.12, status="unverified; stock high-dome form, no new tool (K10 B4)"),
    dict(src="s8", line=2, part=f"Lead 8.4: rim r 126-165 with 4 seats; silicone {LINE[2]['mass_v3']:.0f} g against D1's {MASS_D1_LINE[2]} g",
         c1k=_rim1, c10k=_rim10, status="unverified; priced by weight (K12 3.4)"),
    dict(src="s8", line="2a", part="Lead 8.4: brushed 304 trim band, 0.3 mm x about 19 mm, the baseline rim finish",
         c1k=1.20, c10k=0.80, status="unverified; K12 3.3.3 stamped 304 rings $0.90-1.90 at 1k + brushing"),
    dict(src="s8", line=3, part=f"Lead 8: hub {LINE[3]['mass_v3']:.0f} g against {MASS_D1_LINE[3]} g",
         c1k=_hub[0], c10k=_hub[1], status="unverified; plastics by weight"),
    dict(src="s8", line=9, part=f"Lead 8.5: deck {LINE[9]['mass_v3']:.0f} g against {MASS_D1_LINE[9]} g",
         c1k=_deck[0], c10k=_deck[1], status="unverified; plastics by weight"),
    dict(src="s8", line=10, part=f"Lead 8.5: upper shell {LINE[10]['mass_v3']:.0f} g against {MASS_D1_LINE[10]} g (CAD v3 skin)",
         c1k=_shell[0], c10k=_shell[1], status="unverified; plastics by weight"),
    dict(src="s8", line=11, part=f"Lead 8.5: head shell, neck and top cap {LINE[11]['mass_v3']:.0f} g against {MASS_D1_LINE[11]} g",
         c1k=_head[0], c10k=_head[1], status="unverified; plastics by weight"),
    dict(src="s8", line=18, part="Lead 8.4-8.5: box for a Ø332 lid about 126 mm tall (+18 % volume)",
         c1k=0.20, c10k=0.15, status="unverified"),
    dict(src="s9", line=4, part=f"Lead 9.2, 9.8: nut posts land on the cap at r 58; locking tab; {LINE[4]['mass_v3']:.0f} g against {MASS_D1_LINE[4]} g",
         c1k=_nut[0], c10k=_nut[1], status="unverified; plastics by weight"),
    dict(src="s9", line=5, part="Lead 9.2: check-skirt G6 deleted (about -$0.12); lead 9.8: G1, G2 1.5-2 mm thick (about +$0.04)",
         c1k=-0.08, c10k=-0.05, status="unverified; K12 3.4 gaskets $0.05-0.35 each"),
    dict(src="s9", line=6, part="Lead 9.2: Ø148 shallow cup with a flat tray (about 15 % less sheet than D1's deep cup, one forming stage fewer); lead 9.8 adds passivation",
         c1k=-0.05, c10k=-0.03, status="unverified; area-scaled"),
    dict(src="s9", line=7, part="Lead 9.2: flame-trap band 11.5 mm tall, sleeve 9 g against 13 g (about 30 % less mesh)",
         c1k=-0.10, c10k=-0.06, status="unverified; mesh is about half of the line cost"),
    dict(src="s9", line=8, part="Lead 9.2: flat mini-pleat disc, re-costed element by element (table cartridge_elements, D3 column)",
         c1k=round(CART_D3_1K - LINE[8]["d1_1k"], 2), c10k=round(CART_D3_10K - LINE[8]["d1_10k"], 2),
         status="unverified build-up on spec D1 prices; see cartridge_elements"),
    dict(src="s9", line=15, part="Lead 9.6: keyed latching pack connector rated 3 A or more instead of JST-PH",
         c1k=0.12, c10k=0.09, status="unverified (pair about $0.15-0.25 against $0.05-0.08, recalled)"),
    dict(src="s9", line=16, part="Lead 9.6: three red LEDs with resistors and a driver channel",
         c1k=0.10, c10k=0.07, status="unverified allowance"),
    dict(src="s9", line=16, part="Lead 9.6: fan-supply switch driven by the hardware interlock chain; since lead 12.1 item 5 (a) the battery-rail switch at the head end (P-MOSFET of 10 mOhm or less, or a load switch)",
         c1k=0.25, c10k=0.18, status="unverified (about $0.10-0.35 at 1k, recalled; electronics.md B3)"),
    # ---- D4: lead sections 10 to 12 and CAD V4 as built
    dict(src="s10", line=2, part=f"Lead 10.2 item 1: one seat plane for all four pans, the 10 in seal fin about 7 mm longer; silicone {LINE[2]['mass']:.0f} g in CAD V4 against {LINE[2]['mass_v3']:.0f} g",
         c1k=round(_rim4[0] - _rim1, 2), c10k=round(_rim4[1] - _rim10, 2), status="unverified; priced by weight (K12 3.4)"),
    dict(src="s10", line="2a", part=f"CAD V4 (lead 10.6): trim band 5 mm wide instead of about 19 mm ({LINE['2a']['mass']:.0f} g against {LINE['2a']['mass_v3']:.0f} g of steel); the roll, weld, flatten and brush steps stay",
         c1k=-0.30, c10k=-0.20, status="unverified; about a quarter of the steel and of the brushed area"),
    dict(src="s10", line=3, part=f"CAD V4: hub flange r 54 (was 56) with R3 rounds; {LINE[3]['mass']:.0f} g against {LINE[3]['mass_v3']:.0f} g",
         c1k=mass_step(3, *PLASTIC_PER_G)[0], c10k=mass_step(3, *PLASTIC_PER_G)[1], status="unverified; plastics by weight"),
    dict(src="s10", line=4, part=f"CAD V4: nut {LINE[4]['mass']:.0f} g against {LINE[4]['mass_v3']:.0f} g",
         c1k=mass_step(4, *PLASTIC_PER_G)[0], c10k=mass_step(4, *PLASTIC_PER_G)[1], status="unverified; plastics by weight"),
    dict(src="s10", line=6, part="Lead 12.2 items 1-3: stepped basket (solid drum, sloped flange, perforated 38-degree cone, dish) in 0.35 mm 304, R1.5 T2.0 holes perforated after forming, welded ledge ring; re-costed by process step (table basket_elements)",
         c1k=round(BASKET_D4[6][0] - _D3_LINE6[0], 2), c10k=round(BASKET_D4[6][1] - _D3_LINE6[1], 2),
         status="unverified build-up on K12 3.3 rates; see basket_elements and basket_routes"),
    dict(src="s10", line=7, part=f"Lead 12.2 item 2: the 2 x 40-mesh sleeve becomes a cone ring inside the cone ({LINE[7]['mass']:.0f} g against {LINE[7]['mass_v3']:.0f} g of mesh)",
         c1k=round(BASKET_D4[7][0] - _D3_LINE7[0], 2), c10k=round(BASKET_D4[7][1] - _D3_LINE7[1], 2),
         status="unverified; see basket_elements"),
    dict(src="s10", line=8, part="Lead 10.2 items 3-5, 12.2 item 4: Ø146 frame sealing on a ledge, Ø138 field, nozzle lip with 12 ribs, flared chimney mouth (table cartridge_elements, D4 column)",
         c1k=round(CART_D4_1K - CART_D3_1K, 2), c10k=round(CART_D4_10K - CART_D3_10K, 2),
         status="unverified build-up; see cartridge_elements"),
    dict(src="s10", line=9, part=f"Lead 10.3, 12.1 item 1: the lower drum carries the skirt to the bottom edge and the sharp seam lower lip; {LINE[9]['mass']:.0f} g against {LINE[9]['mass_v3']:.0f} g",
         c1k=mass_step(9, *PLASTIC_PER_G)[0], c10k=mass_step(9, *PLASTIC_PER_G)[1], status="unverified; plastics by weight"),
    dict(src="s10", line=10, part=f"Lead 10.3, 12.1 item 1: drum cap band with the 30-degree seam's upper wall and 4 struts; {LINE[10]['mass']:.0f} g against {LINE[10]['mass_v3']:.0f} g",
         c1k=mass_step(10, *PLASTIC_PER_G)[0], c10k=mass_step(10, *PLASTIC_PER_G)[1], status="unverified; plastics by weight"),
    dict(src="s10", line=10, part="Lead 12.1 item 1: matte-black seam passage walls and struts, by masked spray on both drum parts (D3 left the colour split open, spec Issue 13)",
         c1k=0.15, c10k=0.10, status="unverified; two-shot moulding would add about $6-8k of tooling instead (est.)"),
    dict(src="s10", line=16, part="Lead 12.1 item 5: deck board in the drum, a second small 2-layer board (high-Tg FR-4, ENIG) with its own SMT set-up, silicone coat and test; the boost, inductor, driver, shunt and amplifier move to it (no new chips)",
         c1k=0.55, c10k=0.37, status="unverified (K08 7.1: 2-layer board $0.35-0.70 for 30 cm2, coat $0.20-0.60, assembly and test $0.90-2.00 a board; scaled)"),
    dict(src="s10", line=16, part="Lead 12.1 item 5 (c), electronics.md Issue 35: 125 C ambient grades on the deck board: AEC-Q200 inductor, X7S/X8R capacitors, -Q1 current-sense amplifier, 125 C micropower Hall switch (none confirmed)",
         c1k=0.33, c10k=0.24, status="unverified; boost and driver kept as TPS61022 / DRV10964 class (risk in cost_risks)"),
    dict(src="s10", line=16, part="Lead 12.1 item 5: soft start on the battery-rail switch (RC, gate FET, pull-downs); second ISET resistor and N-MOSFET for the charge fold-back",
         c1k=0.05, c10k=0.04, status="recalled (electronics.md B3: fold-back parts $0.01-0.02)"),
    dict(src="s10", line=17, part="Lead 12.1 item 5: flex for the 2.6 A battery rail, 3 mm power traces at 1 oz (or 1.5 mm at 2 oz), adhesiveless polyimide, stiffeners, soldered at both ends instead of ZIF connectors",
         c1k=0.25, c10k=0.18, status="unverified; a head-end connector with 3 A power contacts adds about $0.15"),
]
for _l in BOM:
    _l["c1k"] = round(_l["d1_1k"] + sum(c["c1k"] for c in CHANGES if c["line"] == _l["id"]), 2)
    _l["c10k"] = round(_l["d1_10k"] + sum(c["c10k"] for c in CHANGES if c["line"] == _l["id"]), 2)
    _l["c1k_d3"] = round(_l["d1_1k"] + sum(c["c1k"] for c in CHANGES if c["line"] == _l["id"] and c["src"] != "s10"), 2)
    _l["c10k_d3"] = round(_l["d1_10k"] + sum(c["c10k"] for c in CHANGES if c["line"] == _l["id"] and c["src"] != "s10"), 2)
SRC_LABEL = {"s3": "Lead section 3 (controls)", "s8": "Lead section 8 (geometry)", "s9": "Lead section 9 (rulings)",
             "s10": "Lead sections 10 to 12, CAD V4 (D4)"}

# Deck-board and head-board parts touched by lead 12.1 item 5, with the status electronics.md revision 3 Part B gives them.
ELECTRONICS_D4 = [
    ("5 V boost TPS61022 (moves to the deck board)", "deck", "about $0.86 (LCSC)", "web (P03); 125 C ambient not confirmed (Issue 35)", "existing part, moved; grade risk in cost_risks"),
    ("1 uH inductor, 6-9 A saturation, 150 C (AEC-Q200) or at least 125 C", "deck", "K08: $0.10-0.25", "recalled", "grade uplift in the 125 C row"),
    ("Output 3 x 22 uF and input 2 x 22 uF, X7S or X8R", "deck", "not in B3", "recalled", "grade uplift in the 125 C row"),
    ("Motor driver, DRV10964 class (ambient to about 125 C)", "deck", "about $0.5-1.2", "specs web, price recalled", "existing part, moved; a -Q1 grade is in the high case"),
    ("Current sense: 20 mOhm shunt + INA180-Q1-class amplifier", "deck", "K08: $0.06-0.30", "recalled", "existing; -Q1 uplift in the 125 C row"),
    ("Hall switch, micropower omnipolar, 125 C ambient", "deck", "about $0.06-0.25 (a 125 C part may cost more)", "recalled; part not chosen", "uplift in the 125 C row; if none exists, power it from an MCU pin (no BOM cost)"),
    ("Deck board itself: small 2-layer, high-Tg FR-4 (Tg 170 C or more), ENIG, silicone coat", "deck", "not costed in B3", "unverified", "new row: deck board"),
    ("Battery-rail switch: P-MOSFET 10 mOhm or less at -2.5 V, 20 V, 6 A, soft start (lead 12.1 a: accepted)", "head", "about $0.10-0.35", "recalled; part not chosen", "D3 switch allowance ($0.25) kept; soft start in its own row"),
    ("Charge fold-back: second ISET resistor (1.78 k) + small N-MOSFET", "head", "about $0.01-0.02", "recalled", "row with the soft start"),
    ("Cell temperature sensing: pack NTC (MCU) and the charger's TS NTC under the cell (B about 4,250 K)", "head / pack", "already in lines 15 and 16", "recalled", "no change: firmware 0.4 uses the existing pack NTC"),
    ("Flex through the neck: VBAT_SW and GND for 2.6 A, signals; soldered at the deck end", "neck", "not costed in B3", "unverified", "new row: flex"),
]

# Part by part: what the D3 model assumed, what CAD V4 builds, the tooling step and the status of the D4 price.
D4_PARTS = [
    (1, "Glass with a 12 mm frit band at the hole", "Frit band 20 mm at the hole (r 46-66), 8 mm at the edge; no hole ring in production glass (lead 12.2 item 6)",
     "$2k, unchanged", "no change (same print pass)"),
    (2, "Rim on stepped seat planes, 94 g", "One seat plane at z -73 for all four pans; the 10 in seal fin about 7 mm longer (tapered 2.4 to 1.2 mm); 108 g",
     "$3.5k, unchanged", "unverified (by weight)"),
    ("2a", "Trim band 0.3 x about 19 mm, about Ø300, 45 g", "Flat ring 0.3 x 5 mm, r 157.4-162.4, 12 g", "$2.5k, unchanged (edgewise roller instead of a roll-form die)", "unverified"),
    (3, "Hub 34 g", "Hub flange r 54 (was 56), R3 rounds at the step and the turn into the annulus; 31 g", "$11k hub + nut tool, unchanged", "unverified (by weight)"),
    (4, "Nut 23 g", "Same nut; 24 g", "in the hub + nut tool", "unverified (by weight)"),
    (6, "Ø148 cup, flat tray with a 2 mm lip, 11.5 mm perforated band, 55 g",
     "Solid drum Ø148, flange r 50-74 falling 1 mm, cone r 50-41 at 38 degrees with 717 holes R1.5 T2.0 (12.67 cm2 open), dish Ø82, welded ledge ring; 0.35 mm 304, 61 g",
     "$9k to $9.5k (restrike die, laser and ledge fixtures)", "unverified (process build-up, basket_elements)"),
    (7, "Cylindrical 2 x 40-mesh band, 11.5 mm, 9 g", "2 x 40-mesh cone ring inside the cone (mesh face 28.7 cm2), 5 g", "$1k, unchanged (cone fixture)", "unverified"),
    (8, "Ø132 field in a Ø140 frame, cap to r 74, 83 g",
     "Ø138 field (0.108 m2 net) in a Ø146 frame sealing on the basket ledge; cap lip at r 76 with 12 ribs (2.0 mm nozzle); flared chimney mouth; 84 g",
     "$7k to $8k (cartridge family tool)", "unverified (element build-up)"),
    (9, "Deck + skirt + bellmouth, 26 g", "Lower drum: deck, skirt to the bottom edge, bellmouth, sharp seam lower lip (1.5 mm wall, edge radius 0.2 mm or less); 38 g",
     "$8k to $9.5k (lip edge on the parting line, no slide)", "unverified (by weight)"),
    (10, "Upper shell with the reveal and 8 struts, 41 g",
     "Drum cap band: R4 edge, seam upper wall at 30 degrees, 4 recessed struts 1.2 mm wide leaning 30 degrees, matte-black seam passage; 31 g",
     "$8k to $9k (4 lifters for the leaning struts), plus $0.5k masking fixtures", "unverified"),
    (16, "One Ø66 board: charger, MCU, LEDs, boost, driver, load switch in the fan supply",
     "Head board (charger with fold-back, MCU, LEDs, battery-rail switch with soft start) and a deck board in the drum (boost, driver, current sense, Hall; 125 C ambient parts)",
     "EOL fixtures $3k to $3.5k", "unverified (125 C parts not confirmed)"),
    (17, "Harness with a signal flex on ZIF connectors", "Flex carrying the switched battery rail (2.6 A): 3 mm traces at 1 oz, adhesiveless polyimide, soldered at both ends",
     "none", "unverified"),
    (14, "Fan at the D3 duty points", "Same wheel and motor; the D4 system model sets the new pressure points", "$5k + $3k, unchanged", "no change until the D4 model lands"),
    (18, "Box for a lid 138.6 mm overall (CAD v3)", f"Lid {LID_HEIGHT_MM} mm overall and 1,079 g (CAD V4)",
     "$2.5k, unchanged", "no change (the D3 box still fits; billing weight unchanged)"),
]

BOX_VOLUME_FACTOR = 1.18   # lead s8: ~34 x 34 x 14.5 cm box vs K12's 33 x 33 x 13 cm (unverified); the CAD V4 lid (135 mm) still fits
POSTAGE_STEP = 0.75        # one more billing-weight pound on UPS/FedEx (K12 4.1 rounding; unverified)

# Cost-down at 10k (materials; spec D1 4.3) and the labour the spec script assumes with it. The MCU step is
# changed for lead 9.6 (24-32 pins): the spec's CH32V003 comes in 20 pins or fewer (recalled; spec Issue 11).
COST_DOWN = [("Motor wound for one cell + 2-5.5 V sine driver; delete the 5 V boost (and with it the deck board's least certain 125 C part)", 0.90),
             ("Low-cost 24-32-pin MCU instead of the ATtiny3217 class (lead 9.6; unverified saving)", 0.60),
             ("PCBA consolidation: fewer parts on the head and deck boards (the two boards stay, lead 12.1)", 0.60), ("Glass second source", 0.30),
             ("Honeycomb second source", 0.20)]
COST_DOWN_LABOUR = 2.00   # v2_mass_cost.py uses $2.00 labour in the cost-down case (spec table is silent)

SUBS = ["Dome", "Hub and nut", "Basket", "Cartridge", "Puck", "Fan", "Grip head", "Electronics", "Cell pack", "Packaging"]


def lid_mass():
    return sum(l["mass"] for l in BOM)


def mass_32_glass():
    """Lid with 3.2 mm glass and the trim band: glass mass scaled by thickness (est.; spec 4.2 method)."""
    return lid_mass() + GLASS_G * (3.2 / 3.0 - 1)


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
ALL_PRICES = [49, 69, 79, 89, 99, 109]
LEAD_MIX = dict(n79=300, p79=79, p_rest=89)   # lead D8 / spec 4.3: about 300 limited at $79, the rest at $89
LADDER_UP = dict(n79=300, p79=89, p_rest=99)  # the ladder moved up $10 (founder: about $10 more is acceptable if quality needs it)
PRICE_STEP_ROWS = [79, 89, 99, 109]


# ---------------------------------------------------------------------------------------------
# 4. TOOLING, SOFT TOOLING, CERTIFICATION, OTHER NRE
# ---------------------------------------------------------------------------------------------
# Hard tooling: spec D1 4.3 items ($84k, +/-30 %; less $1k for the deleted check-skirt cavity, lead 9.2), plus
# items the spec list misses (K12 3.1.2, 7.1; lead 8.4; D4: the seam masking fixtures). d3 = the D3 value, prod = D4.
# 'bridge' = an estimate of a cheaper route for a first 1-3k run (K12 3.1.1 MUD / shared-base inserts).
TOOLING_SPEC_D1 = 84000
HARD_TOOLING = [
    dict(item="Hub + nut (family)", d3=11000, prod=11000, bridge=7000, basis="spec"),
    dict(item="Glass gaskets G1, G2 (LSR); check-skirt cavity deleted (lead 9.2)", d3=3000, prod=3000, bridge=1000, basis="spec less $1k for the skirt (unverified)"),
    dict(item="Rim (compression; one seat plane, the 10 in fin 7 mm longer)", d3=3500, prod=3500, bridge=1500, basis="spec"),
    dict(item="Glass jig + frit screen (stock bending form)", d3=2000, prod=2000, bridge=800, basis="spec"),
    dict(item="Stepped basket: draw, restrike and trim-curl-hook dies; rotary laser fixture for the cone; ledge weld fixture", d3=9000, prod=9500, bridge=9500,
         basis="spec $9k (no pierce die: the cone is laser-perforated); D4 +$0.5k for the restrike die and the laser and ledge fixtures (unverified)"),
    dict(item="Flame-trap sleeve: cone-forming and seam fixture", d3=1000, prod=1000, bridge=1000, basis="spec"),
    dict(item="Cartridge cap (nozzle lip, 12 ribs, flared mouth) + chimney + comb frame (family)", d3=7000, prod=8000, bridge=8000,
         basis="spec (comb frame replaces D1's second end cap); D4 +$1k for the larger cap and the precision rib heights (unverified)"),
    dict(item="2K seal over-mould", d3=3000, prod=3000, bridge=3000, basis="spec"),
    dict(item="Honeycomb round die", d3=2000, prod=2000, bridge=2000, basis="spec"),
    dict(item="Round-cut, comb-loading and potting fixtures", d3=2000, prod=2000, bridge=2000, basis="spec"),
    dict(item="Lower drum (deck, skirt, bellmouth, sharp seam lip on the parting line)", d3=8000, prod=9500, bridge=4000,
         basis="spec $8k (deck); D4 +$1.5k: a deeper Ø123 part with a textured drum face (unverified)"),
    dict(item="Drum cap band (seam upper wall, 4 leaning struts on lifters)", d3=8000, prod=9000, bridge=4500,
         basis="spec $8k (upper shell); D4 +$1k: a smaller part, but 4 lifters for the leaning struts (about +$2k, unverified)"),
    dict(item="Masking fixtures for the matte-black seam passage (spray)", d3=0, prod=500, bridge=500, basis="added in D4 (unverified)"),
    dict(item="Head / neck / top cap / floating cap family (PBT)", d3=11000, prod=11000, bridge=5000, basis="spec, light guide moved out"),
    dict(item="Guard die", d3=1500, prod=1500, bridge=1500, basis="spec"),
    dict(item="Fan wheel", d3=5000, prod=5000, bridge=5000, basis="spec"),
    dict(item="Motor NRE", d3=3000, prod=3000, bridge=3000, basis="spec"),
    dict(item="End-of-line test fixtures (flow, rpm, leak; deck-board power and interlock test through the flex)", d3=3000, prod=3500, bridge=3500,
         basis="spec; D4 +$0.5k (electronics.md B8 steps 4 and 5; unverified)"),
    dict(item="Light guide, own polished tool (opal PC cannot share a PBT family tool)", d3=3000, prod=3000, bridge=2500, basis="added: K12 3.1.2 tool C"),
    dict(item="Rim trim band (5 mm): edgewise roller, weld, flattening and brushing fixtures (lead 8.4)", d3=2500, prod=2500, bridge=2500,
         basis="added: K12 3.3.3 ($1-2.5k), unverified"),
    dict(item="Packaging: pulp cradle tool, cutting dies, plates", d3=2500, prod=2500, bridge=2500, basis="added: K12 7.1 nominal"),
    dict(item="T1-T2 corrections, texture, sample shipping", d3=3000, prod=3000, bridge=3000, basis="added: K12 3.1.2 nominal"),
]
TOOLING_RANGE = 0.30   # spec: +/-30 %
TOOLING_EXTRA = [0.0]  # used only inside the cost-risk scenarios (extra hard tooling of another perforation route)

# Soft tooling (pilot routes). 'pays' check: (bridge price - soft-tooled price) x quantity vs tool cost.
SOFT_50 = [
    ("Rim compression mould, aluminium, single cavity", 1500, "K12 3.4 / K10 B7 ($1.5-3.5k)", "recalled"),
    ("Glass sample set-up fee (one factory)", 250, "K10 B4 / K12 3.5.3 ($150-400)", "unverified"),
    ("OEM cartridge sample set-up fee", 300, "estimate", "unverified"),
    ("Printed fixtures: ledge-ring weld jig, nut torque jig, cartridge fit and nozzle-rib gauges", 150, "estimate", "unverified"),
    ("Spinning mandrel and rotary laser fixture for the stepped basket (China sheet-metal shop)", 400, "K12 3.3.3: mandrel $150-500; fixture estimated", "unverified"),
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
    dict(item="Basket ledge-weld and sleeve fixtures, second set", cost=500, bridge=LINE[6]["c50"], soft=LINE[6]["c300"], qty=300,
         basis=f"single-piece ${LINE[6]['c50']:.2f} vs fixtured ${LINE[6]['c300']:.2f}", status="unverified"),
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
    """kind: 'spec' = production tools (D4), 'bridge' = bridge route (D4), 'd3' = the D3 production list."""
    key = {"spec": "prod", "bridge": "bridge", "d3": "d3"}[kind]
    return sum(t[key] for t in HARD_TOOLING) + (TOOLING_EXTRA[0] if kind != "d3" else 0.0)


def assist_per_unit():
    """Tooling 'assist' added to the customs value: hard tooling spread over the anticipated production (K12 4.5)."""
    return tooling_total() / ASSIST_APPORTION_UNITS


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
    a = assist_per_unit() if assist is None else assist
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


def ladder_up(n):
    """The price ladder moved up $10: about 300 limited at $89, the rest at $99."""
    a = min(n, LADDER_UP["n79"])
    return [(LADDER_UP["p79"], a), (LADDER_UP["p_rest"], n - a)]


def min_campaign(pf, rate, include_pre=False, nmax=100000, step=25):
    """Smallest campaign (from the MOQ, step 25) whose net pledges pay every post-campaign one-time cost and every unit
    delivered ('fund delivery'); with include_pre also the pre-campaign spend ('repay everything'). None if none."""
    post = post_fixed_cm()["total"]
    pre = pre_campaign(rate)["total"] if include_pre else 0.0
    for n in range(CM_MOQ, nmax + 1, step):
        u = cm_unit_at(n, rate)
        cash = post + pre + n * (u["landed"] + u["fulfil"]) * (1 + KS_REPLACE)
        if campaign_net(n, pf, rate) >= cash:
            gross = sum((p + 0.0) * c for p, c in pf(n))
            return dict(backers=n, pledged_ex_shipping=gross, pledged_incl_shipping=gross + SHIP_CHARGED * n)
    return None


@contextmanager
def scenario(lines=None, tooling=0.0):
    """Temporarily add (1k, 10k) price changes to BOM lines and extra hard tooling (the cost-risk cases)."""
    saved = {}
    for lid, (a1, a10) in (lines or {}).items():
        saved[lid] = (LINE[lid]["c1k"], LINE[lid]["c10k"])
        LINE[lid]["c1k"] = round(LINE[lid]["c1k"] + a1, 2)
        LINE[lid]["c10k"] = round(LINE[lid]["c10k"] + a10, 2)
    TOOLING_EXTRA[0] += tooling
    try:
        yield
    finally:
        for lid, (a, b) in saved.items():
            LINE[lid]["c1k"], LINE[lid]["c10k"] = a, b
        TOOLING_EXTRA[0] -= tooling


# Cost risk 2: every deck-board part must run at 125 C ambient (lead 12.1 item 5 (c); electronics.md Issue 35). The nominal
# cost carries the grade uplift of the passives, the amplifier and the Hall switch. High case: no TPS61022 / DRV10964 use at
# 125 C is confirmed, so a boost with a 125 C ambient rating (automotive class, about $1.3-1.8 at 1k against $0.86) and a
# -Q1 driver are needed. Unverified estimates.
DECK_HIGH = dict(c1k=1.00, c10k=0.75, what="a boost with a 125 C ambient rating instead of the TPS61022 (about +$0.70) and a -Q1 driver (about +$0.30)")


def risk_cases():
    """The two D4 cost risks (cone perforation route, 125 C deck-board parts), each against the costed baseline."""
    def perf(key):
        r = [x for x in BASKET_ROUTES if x["key"] == key][0]
        return r, {6: (round((r["c1k"] - _LASER_1K) * (1 + BASKET_MARGIN), 2), round((r["c10k"] - _LASER_10K) * (1 + BASKET_MARGIN), 2))}
    cases = [("Baseline as costed (route A, nominal 125 C grades)", {}, 0.0)]
    labels = {"B2": "Cone perforation B2: perforating die on the flat blank (+$8k tooling)",
              "B1": "Cone perforation B1: flat-bed laser on the flat blank",
              "C": "Cone perforation C: cam-pierce die after forming (+$15k tooling)",
              "A_slow": "Cone perforation A, slow: plain 5-axis head, 0.2 s a hole"}
    for key in ("B2", "B1", "C", "A_slow"):
        r, d = perf(key)
        cases.append((labels[key], d, float(r["tooling"])))
    cases.append(("125 C deck board, high: " + DECK_HIGH["what"], {16: (DECK_HIGH["c1k"], DECK_HIGH["c10k"])}, 0.0))
    _, slow = perf("A_slow")
    cases.append(("Both high (slow laser and the 125 C high case)", {6: slow[6], 16: (DECK_HIGH["c1k"], DECK_HIGH["c10k"])}, 0.0))
    out = []
    for label, lines, tool in cases:
        with scenario(lines, tool):
            u = {v: cm_unit(v) for v in (1000, 5000, 10000)}
            m89, m99 = min_campaign(single_price(89), REF_RATE), min_campaign(single_price(99), REF_RATE)
            out.append(dict(case=label, lines={str(a): b for a, b in lines.items()}, tooling=tool,
                            exw={v: u[v]["exworks"] for v in u}, landed_5k=u[5000]["landed"],
                            c89_5k=crowdfund(89, u[5000])["cm"], c99_5k=crowdfund(99, u[5000])["cm"],
                            n89=m89["backers"] if m89 else None, n99=m99["backers"] if m99 else None))
    return out


# D3 reference values (docs/archive/cost_model_D3.json, BOM_and_cost_D3.md), for the D3-to-D4 comparison.
D3_REF = dict(mat_1k=38.07, mat_10k=27.50, exw={1000: 49.26, 5000: 37.90, 10000: 33.58}, exw_cd=30.42,
              landed25={1000: 69.60, 5000: 52.08, 10000: 45.97}, landed10={1000: 60.73, 5000: 44.93, 10000: 39.47},
              delivered25={1000: 88.62, 5000: 70.40, 10000: 64.05}, delivered10={1000: 79.39, 5000: 62.96, 10000: 57.29},
              landed_cd={0.10: 36.00, 0.25: 42.02}, tooling=94000, tooling_bridge=69300, assist=9.40,
              pre=39899, post=162305, one_time=202204,
              proto={"Gate 0": 660.39, "Rev A": 1014.17, "Rev B": 2948.92, "Overall": 4623.48},
              c5k={79: 3.07, 89: 11.02, 99: 18.97}, c1k={79: -15.16, 89: -7.21, 99: 0.74},
              n_fund={89: 9575, 99: 7225, "lead_mix": 9650}, n_fund35={89: 12625, 99: 8450},
              cart_oem=(2.83, 2.00), cart_landed=(3.67, 2.63), cart_3pack_own=(3.90, 7.03), mass=1098, pcba_1k=6.65)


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
                      change_totals={s: dict(c1k=change_sum("c1k", s), c10k=change_sum("c10k", s)) for s in ("s3", "s8", "s9", "s10")},
                      mass_lid_g=lid_mass(), mass_all_silicone_g=MASS_ALL_SILICONE_G, mass_limit_g=MASS_LIMIT_G, mass_target_g=MASS_TARGET_G,
                      mass_3p2_glass_trim_g=mass_32_glass(), mass_lid_cad_v3_g=MASS_V3_G, mass_spec_d1_g=MASS_D1_G, packaging_mass_g=PACKAGING_MASS_G,
                      lid_height_mm=LID_HEIGHT_MM,
                      materials_spec_d1=dict(c1k=sum(l["d1_1k"] for l in BOM), c10k=sum(l["d1_10k"] for l in BOM)),
                      materials_model=dict(c1k=materials_cm(1000), c5k=materials_cm(5000), c10k=materials_cm(10000),
                                           c10k_cost_down=materials_cm(10000, True)),
                      cost_down=COST_DOWN,
                      materials_d3=dict(c1k=sum(l["c1k_d3"] for l in BOM), c10k=sum(l["c10k_d3"] for l in BOM)),
                      cartridge=dict(elements_d1=CART_ELEMENTS_D1, elements=CART_ELEMENTS_D3, elements_d3_1k=CART_D3_ELEMENTS_1K,
                                     elements_d4_1k=CART_D4_ELEMENTS_1K, oem_d3=[CART_D3_1K, CART_D3_10K], oem_1k=CART_D4_1K, oem_10k=CART_D4_10K,
                                     pleated_m2=CART_PLEATED_M2_D4, net_media_m2=CART_NET_M2_D4),
                      basket=dict(elements=BASKET_ELEMENTS, margin=BASKET_MARGIN, line6=BASKET_D4[6], line7=BASKET_D4[7],
                                  laser_s=_LASER_T, routes=BASKET_ROUTES),
                      electronics_d4=[dict(part=a, where=b, price=c, status=d, in_cost=e) for a, b, c, d, e in ELECTRONICS_D4])
    # Waterfall per volume and tariff
    wf = {}
    for name, rate, desc in TARIFFS:
        wf[name] = {str(k_): v for k_, v in all_units(rate).items()}
    res["tariff_scenarios"] = [dict(id=n, rate=r, meaning=d) for n, r, d in TARIFFS]
    res["waterfall"] = wf
    res["assist_per_unit"] = assist_per_unit()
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
        hard_tooling=[dict(item=t["item"], d3=t["d3"], production=t["prod"], bridge_1to3k=t["bridge"], basis=t["basis"]) for t in HARD_TOOLING],
        hard_tooling_total=tooling_total(), hard_tooling_bridge_total=tooling_total("bridge"), hard_tooling_d3_total=tooling_total("d3"),
        hard_tooling_spec_only=sum(t["d3"] for t in HARD_TOOLING if t["basis"].startswith("spec")),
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
            mvc[str(rate)][label] = dict(fund_delivery=min_campaign(pf, rate), full_breakeven=min_campaign(pf, rate, include_pre=True))
    res["min_viable_campaign"] = mvc
    res["comparables"] = dict(
        oilvent=dict(raised=205906, backers=2054, avg=100.25, entry="$69 SEB / $75 EB", msrp=138, goal=1000, days=35,
                     outcome="Fulfilment unverified (R01 2.3)", source="R01 2.1, 11.3 [web]; P04 3.6 shows an earlier $181,951 snapshot"),
        airhood=dict(raised=391642, backers=3153, avg=124.21, entry="$99 (wired, filters)", msrp="$140-180 at launch", goal=20000,
                     days=45, outcome="Shipped; Consumer Reports tested it", source="R02 2.1, 2.3 [web]"))
    res["consumables"] = {k_: (v if k_ != "per_year" else {f"{a}/wk, {b} cooks": vv for (a, b), vv in v.items()})
                          for k_, v in consumables().items()}
    res["cartridge_elements"] = CART_ELEMENTS_D3
    # The +$10 price step (founder: about $10 more is acceptable if quality needs it) and the two D4 cost risks
    ps = {}
    for label, pf in [(str(p), single_price(p)) for p in PRICE_STEP_ROWS] + [("ladder_up", ladder_up)]:
        row = dict(fund_25=min_campaign(pf, 0.25), fund_35=min_campaign(pf, 0.35), repay_25=min_campaign(pf, 0.25, include_pre=True))
        if label != "ladder_up":
            p = int(label)
            us25 = all_units(0.25)
            row.update(cf={str(v): crowdfund(p, us25[v])["cm"] for v in (1000, 5000, 10000, "10kCD")},
                       own_cd=dtc(p, us25["10kCD"], CAC_LOW)["cm"], amz_cd=amazon(p, us25["10kCD"])["cm"])
        ps[label] = row
    res["price_step"] = ps
    res["cost_risks"] = risk_cases()
    res["d3_reference"] = {k_: ({str(a): b for a, b in v.items()} if isinstance(v, dict) else v) for k_, v in D3_REF.items()}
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
    res["revision_notes"] = revision_notes()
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
        a = assist_per_unit()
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
        w.writerow(["Notes", "REVISION NOTES", " | ".join(revision_notes()), "", "", "", "", "", "", "", "", "", "", "", "notes", ""])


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
                             money(l["c1k_d3"]), money(l["c1k"]), money(line_cost_cm(l, 5000)), money(l["c10k"]), l["k12"]])
    m1, m10 = res["bom"]["materials_model"]["c1k"], res["bom"]["materials_model"]["c10k"]
    d1t = res["bom"]["materials_spec_d1"]["c1k"]
    rows.append(["**Total**", "", "**Materials, D4 (spec D1 4.1 prices + lead sections 3, 8, 9 and 10 to 12)**", "",
                 f"**{res['bom']['mass_lid_g']:,.0f}** (+{PACKAGING_MASS_G} packaging)", f"**{money(d1t)}**", f"**{money(res['bom']['materials_d3']['c1k'])}**",
                 f"**{money(m1)}**", f"**{money(res['bom']['materials_model']['c5k'])}**", f"**{money(m10)}**", "36.40 (K12 base V2)"])
    A(md(["Sub-assembly", "#", "Part (D4, CAD V4)", "Material / process", "Mass g (CAD V4)", "Spec D1 price @1k", "D3 $ @1k", "D4 $ @1k",
          "D4 $ @5k (interp.)", "D4 $ @10k", "K12 line @1k"], rows))
    A("\n### TABLE bom_changes\n")
    rows = [["Spec D1 4.1 BOM (base prices)", "", "", "recalled", f"**{money(d1t)}**", f"**{money(res['bom']['materials_spec_d1']['c10k'])}**"]]
    for src in ("s3", "s8", "s9", "s10"):
        for c in CHANGES:
            if c["src"] == src:
                rows.append([SRC_LABEL[src], c["line"], c["part"], c["status"], money(c["c1k"]), money(c["c10k"])])
        rows.append(["", "", f"**Subtotal, {SRC_LABEL[src][0].lower() + SRC_LABEL[src][1:]}**", "", f"**{money(change_sum('c1k', src))}**", f"**{money(change_sum('c10k', src))}**"])
        if src == "s9":
            rows.append(["**D3 materials (for reference)**", "", "", "", f"**{money(res['bom']['materials_d3']['c1k'])}**", f"**{money(res['bom']['materials_d3']['c10k'])}**"])
    rows.append(["**D4 materials**", "", "", "", f"**{money(m1)}**", f"**{money(m10)}**"])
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
    cs = {f"{s}_{kk}": change_sum(kk, s) for s in ("s3", "s8", "s9", "s10") for kk in ("c1k", "c10k")}
    rows = [["Ex-works 1k", "$46.4", money(sr["model"]["exw_1k"]), f"BOM: lead s3 {money(cs['s3_c1k'])}, s8 {money(cs['s8_c1k'])}, s9 {money(cs['s9_c1k'])}, s10-12 {money(cs['s10_c1k'])}"],
            ["Ex-works 10k", "$31.7", money(sr["model"]["exw_10k"]), f"BOM: lead s3 {money(cs['s3_c10k'])}, s8 {money(cs['s8_c10k'])}, s9 {money(cs['s9_c10k'])}, s10-12 {money(cs['s10_c10k'])}"],
            ["Landed 1k, 10 %", "$56", money(sr["model"]["landed_1k_10"]), f"BOM as above; bigger box (freight {money(CM[1000]['freight'])} vs $4.55); assist ${assist_per_unit():.2f}/unit vs spec $4.00"],
            ["Landed 1k, 35 %", "$69", money(sr["model"]["landed_1k_35"]), "same"],
            ["Landed 10k, 10 %", "$36", money(sr["model"]["landed_10k_10"]), f"BOM as above; freight {money(CM[10000]['freight'])} vs $1.19; assist ${assist_per_unit():.2f}/unit vs spec $0.80"],
            ["Landed 10k, 35 %", "$45", money(sr["model"]["landed_10k_35"]), "same"]]
    A(md(["Quantity", "Spec D1 4.3", "This model (D4)", "Why different"], rows))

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
    c99, c109 = cfv(99, 5000), cfv(109, 5000)
    n = lambda r, key: mvb[r][key]["fund_delivery"]["backers"] if mvb[r][key]["fund_delivery"] else None
    psx = res["price_step"]
    nl = psx["ladder_up"]["fund_25"]["backers"]
    t99 = (f"At 5k it leaves {m0(c99)} a backer, under the $20 floor ({m0(fl2['5000']['crowdfund_20_per_backer'])} at 5k). Funding delivery needs about "
           f"{int(round(n('0.25', '99') / 100.0) * 100):,} backers at 25 % ({n('0.35', '99'):,} at 35 %), {n('0.25', '99') / 3153:.1f} times AirHood. "
           f"As a retail price it is below every channel's minimum: 20 % margin on your own site needs {m0(fl2['5000']['dtc_cac15_20pct'])} at 5k and "
           f"{m0(fl2['10kCD']['dtc_cac15_20pct'])} at 10k after the cost-down (35 % duty: {m0(fl3['10kCD']['dtc_cac15_20pct'])}); Amazon needs "
           f"{m0(fl2['5000']['amazon_15pct'])} and {m0(fl2['10kCD']['amazon_15pct'])}.")
    t109 = (f"At 5k it leaves {m0(c109)} a backer as a pledge price. As retail it clears the own-site 20 % margin only at 10k after the cost-down "
            f"({m0(fl2['10kCD']['dtc_cac15_20pct'])} needed) and still misses Amazon's 15 % ({m0(fl2['10kCD']['amazon_15pct'])} needed). "
            f"With $99 as the launch price and $89 as a capped early bird, funding delivery needs about {int(round(nl / 100.0) * 100):,} backers "
            f"(the lead's ladder: {n('0.25', 'lead_mix'):,}).")
    rows = [
        ["**$49 VIP** (landing page)", "**Remove now.**",
         f"It loses {m0(-cfv(49, 5000))} per unit at 5k and {m0(-cfv(49, 10000))} at 10k even in crowdfunding, the cheapest channel. It never covers its own delivered cost (`all_tiers`)."],
        ["**$69 early bird** (landing page)", "**Remove now.**",
         f"It earns {money(cfv(69, 5000))} per unit at 5k, {'a loss, and pays nothing toward tooling' if cfv(69, 5000) < 0 else 'almost nothing toward tooling'}. "
         f"Even at 10k after the cost-down it earns only {m0(cfv(69, '10kCD'))} a unit."],
        ["**$79 retail** (landing page)", "**Not viable, in any channel, at any volume modelled.**",
         f"On your own site it loses {m0(-ownv(79, 1000))} per unit at 1k and {m0(-ownv(79, 5000))} at 5k; on Amazon {m0(-amzv(79, 1000))} and {m0(-amzv(79, 5000))}. "
         f"{t79} 79 USD retail does not carry the landed cost at 1 to 5k units (lead D8)."],
        ["**$79 limited early bird** (lead D8)", "**Now a loss at 1k and 5k; keep only as a small capped cost, or drop it.**",
         f"Each $79 pledge earns about {m0(cfv(89, 1000) - cfv(79, 1000))} less than an $89 pledge and loses {m0(-cfv(79, 1000))} per unit at 1k and "
         f"{m0(-cfv(79, 5000))} at 5k. 300 of them cost about ${300 * (cfv(89, 1000) - cfv(79, 1000)) / 1000:.1f}k against selling them at $89."],
        ["**$89 launch** (lead D8)", "**No longer workable as the launch price.**",
         f"It loses {m0(-cfv(89, 1000))} per backer at 1k and leaves {m0(cfv(89, 5000))} at 5k. Funding delivery needs about "
         f"{int(round(n('0.25', '89') / 100.0) * 100):,} backers at 25 % ({n('0.35', '89'):,} at 35 %), {n('0.25', '89') / 3153:.1f} times the category's best campaign. "
         f"The crowdfunding floor at 5k is {m0(fl2['5000']['crowdfund_20_per_backer'])}. It can stay as a capped early bird if the ladder moves up $10."],
        ["**$99 retail** (lead D8)", "**Works only as a crowdfunding or pre-order price, and only with a large campaign. Not a retail price at 25 % duty.**", t99],
        ["**$109 retail** (+$10, within the founder's allowance)", "**Recommended for the lead's decision: retail $109, launch $99, early bird $89 (capped).**", t109],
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
        rows.append([t_["item"], money(t_["d3"], 0), money(t_["prod"], 0), money(t_["bridge"], 0), t_["basis"]])
    rows.append(["**Total**", f"**{money(tooling_total('d3'), 0)}**", f"**{money(tooling_total(), 0)}**", f"**{money(tooling_total('bridge'), 0)}**",
                 f"spec items {money(res['one_time']['hard_tooling_spec_only'], 0)} at D3 (D1 list {money(TOOLING_SPEC_D1, 0)} less the skirt); D4 range +/-30 %: {money(tooling_total()*(1-TOOLING_RANGE), 0)} to {money(tooling_total()*(1+TOOLING_RANGE), 0)}"])
    A(md(["Tool", "D3 production tool", "D4 production tool", "D4 bridge option for the first 1-3k (estimate)", "Basis"], rows))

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
    A(md(["Cartridge volume tier (25 %)", "Factory price (D4 flat disc, line 8)", "Landed each", "3-pack $24.99, own site", "Single $9.99 shipped alone",
          "Single $9.99 added to an order", "3-pack on Amazon (10 % ads)", "3-pack add-on in the campaign"], rows))
    A("\n### TABLE cartridge_elements\n")
    rows = [[e["element"], money(e["d1"]) if e["d1"] else "-", money(e["d3"]), money(e["d4"]), e["basis"], e["status"]] for e in CART_ELEMENTS_D3]
    rows.append(["**Elements, total**", f"**{money(sum(b for _, b in CART_ELEMENTS_D1))}**", f"**{money(CART_D3_ELEMENTS_1K)}**", f"**{money(CART_D4_ELEMENTS_1K)}**", "", ""])
    rows.append(["**OEM selling price at 1k / 10k (BOM line 8)**", "$2.40 / $1.70", f"{money(CART_D3_1K)} / {money(CART_D3_10K)}", f"**{money(CART_D4_1K)} / {money(CART_D4_10K)}**",
                 f"spec D1 mark-up (x{CART_OEM_MARKUP:.3f}) and 1k-to-10k ratio (x{CART_10K_RATIO:.3f}) kept", "unverified"])
    A(md(["Cost element at 1k", "Spec D1 4.3 (radial pack)", "D3 flat disc (Ø132 field)", "D4 flat disc (Ø138 field, CAD V4)", "Basis (D4)", "Status"], rows))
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
        ["Tooling 'assist' added to customs value", f"{money(tooling_total(), 0)} over {ASSIST_APPORTION_UNITS:,} units = {money(assist_per_unit())} per unit", "K12 4.5 [HIGH for the rule]"],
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


    # --- D4: what moved against D3
    A("\n### TABLE d4_vs_d3\n")
    R = D3_REF
    u25, u10 = all_units(0.25), all_units(0.10)
    dlv = lambda u_: (u_["landed"] + u_["fulfil"]) * (1 + KS_REPLACE)
    def three(fn, src):
        return " / ".join(money(fn(src[v])) for v in (1000, 5000, 10000))
    def dthree(fn, src, ref):
        return " / ".join(("+" if fn(src[v]) - ref[v] >= 0 else "") + money(fn(src[v]) - ref[v]) for v in (1000, 5000, 10000))
    mv = res["min_viable_campaign"]
    n89, n99 = mv["0.25"]["89"]["fund_delivery"]["backers"], mv["0.25"]["99"]["fund_delivery"]["backers"]
    proto = res["prototype"]["totals"]
    pre_, post_ = res["one_time"]["pre_campaign"]["total"], res["one_time"]["post_fixed_cm"]["total"]
    sgn = lambda x, d=2: ("+" if x >= 0 else "") + money(x, d)
    cons_ = consumables()["rows"]
    rows = [
        ["Materials per lid, 1k / 10k", f"{money(R['mat_1k'])} / {money(R['mat_10k'])}", f"{money(u25[1000]['materials'])} / {money(u25[10000]['materials'])}",
         f"{sgn(u25[1000]['materials'] - R['mat_1k'])} / {sgn(u25[10000]['materials'] - R['mat_10k'])}",
         "stepped basket with 717 laser-cut holes, deck board with 125 C parts, 2.6 A flex, cartridge, rim"],
        ["Ex-works (factory price per lid), 1k / 5k / 10k", " / ".join(money(R["exw"][v]) for v in (1000, 5000, 10000)), three(lambda x: x["exworks"], u25),
         dthree(lambda x: x["exworks"], u25, R["exw"]), "the materials above plus scrap and the factory's overhead on them"],
        ["Ex-works at 10k after the cost-down", money(R["exw_cd"]), money(u25["10kCD"]["exworks"]), sgn(u25["10kCD"]["exworks"] - R["exw_cd"]), "same cost-down steps (spec D1 4.3)"],
        ["Landed in a US warehouse, 25 % tariff, 1k / 5k / 10k", " / ".join(money(R["landed25"][v]) for v in (1000, 5000, 10000)), three(lambda x: x["landed"], u25),
         dthree(lambda x: x["landed"], u25, R["landed25"]), f"ex-works plus duty on it and on {money(assist_per_unit())} of tooling per unit (was {money(R['assist'])})"],
        ["Landed, 10 % tariff, 1k / 5k / 10k", " / ".join(money(R["landed10"][v]) for v in (1000, 5000, 10000)), three(lambda x: x["landed"], u10),
         dthree(lambda x: x["landed"], u10, R["landed10"]), "policy-change case only"],
        ["Delivered to a backer, 25 %, 1k / 5k / 10k", " / ".join(money(R["delivered25"][v]) for v in (1000, 5000, 10000)), three(dlv, u25),
         " / ".join(sgn(dlv(u25[v]) - R["delivered25"][v]) for v in (1000, 5000, 10000)), "landed plus fulfilment and the 4 % replacement reserve"],
        ["Hard tooling", money(R["tooling"], 0), money(tooling_total(), 0), sgn(tooling_total() - R["tooling"], 0),
         "basket restrike and laser fixture, larger cartridge cap, deeper lower drum, strut lifters, seam masking, deck-board test"],
        ["All one-time costs (contract-manufacturer route)", money(R["one_time"], 0), money(pre_ + post_, 0), sgn(pre_ + post_ - R["one_time"], 0),
         "tooling and its 10 % contingency, prototypes, the 50-unit pilot"],
        ["Prototype spend: Gate 0 / Rev A / Rev B / total", " / ".join(money(R["proto"][s_], 0) for s_ in ("Gate 0", "Rev A", "Rev B", "Overall")),
         " / ".join(money(proto[s_]["total_required"], 0) for s_ in (G0, RA, RB, "Overall")), sgn(proto["Overall"]["total_required"] - R["proto"]["Overall"], 0),
         "S1 heater, NTC test plugs, second logger, fog source, seam inserts, 1.5 mm cap, stepped basket blanks, gas-test kit, deck boards"],
        ["Contribution per backer at 5k, 25 %: $79 / $89 / $99", " / ".join(money(R["c5k"][p]) for p in (79, 89, 99)),
         " / ".join(money(crowdfund(p, u25[5000])["cm"]) for p in (79, 89, 99)),
         " / ".join(sgn(crowdfund(p, u25[5000])["cm"] - R["c5k"][p]) for p in (79, 89, 99)), "a higher landed cost and a slightly higher reserve"],
        ["Backers to fund delivery, 25 %: $89 / $99", f"{R['n_fund'][89]:,} / {R['n_fund'][99]:,}", f"{n89:,} / {n99:,}",
         f"+{n89 - R['n_fund'][89]:,} / +{n99 - R['n_fund'][99]:,}", "less left per backer and more tooling to pay for"],
        ["Cartridge factory price, 1k / 10k; landed each at the 1k tier", f"{money(R['cart_oem'][0])} / {money(R['cart_oem'][1])}; {money(R['cart_landed'][0])}",
         f"{money(CART_D4_1K)} / {money(CART_D4_10K)}; {money(cons_['1k tier']['landed'])}", f"{sgn(CART_D4_1K - R['cart_oem'][0])} / {sgn(CART_D4_10K - R['cart_oem'][1])}",
         "Ø138 field (more media), larger cap with the 12 nozzle ribs, nozzle gauge"],
        ["Lid mass", f"{R['mass']:,} g (CAD v3)", f"{lid_mass():,.0f} g (CAD V4)", f"{lid_mass() - MASS_V3_G:+.0f} g", "5 mm trim band; heavier rim and lower drum"],
    ]
    A(md(["Number", "D3", "D4", "Change", "Main reason"], rows))

    A("\n### TABLE d4_parts\n")
    rows = []
    for lid, before, built, tool, status in D4_PARTS:
        l = LINE[lid]
        rows.append([lid, SHORT[lid], before, built, money(l["c1k_d3"]),
                     f"{money(l['c1k'])} / {money(line_cost_cm(l, 5000))} / {money(l['c10k'])}", tool, status])
    A(md(["Line", "Part", "What the D3 model assumed", "As built (CAD V4; lead 10 to 12)", "D3 $ @1k", "D4 $ @1k / @5k / @10k", "Tooling", "Status"], rows))

    A("\n### TABLE basket_elements\n")
    rows = []
    for line in (6, 7):
        for e in BASKET_ELEMENTS:
            if e["line"] == line:
                rows.append([line, e["element"], money(e["c1k"]), money(e["c10k"]), e["basis"], e["status"]])
        sub1 = sum(e["c1k"] for e in BASKET_ELEMENTS if e["line"] == line)
        sub10 = sum(e["c10k"] for e in BASKET_ELEMENTS if e["line"] == line)
        rows.append([line, f"Supplier margin {BASKET_MARGIN * 100:.0f} %", money(sub1 * BASKET_MARGIN), money(sub10 * BASKET_MARGIN), "K12 3.3.2", "recalled rate"])
        d3 = (_D3_LINE6 if line == 6 else _D3_LINE7)
        rows.append([line, f"**Line {line}, D4 ({'stepped basket' if line == 6 else 'cone sleeve'})**", f"**{money(BASKET_D4[line][0])}**", f"**{money(BASKET_D4[line][1])}**",
                     f"D3 line {line}: {money(d3[0])} / {money(d3[1])}", "unverified"])
    A(md(["Line", "Step", "$ @1k", "$ @10k", "Basis", "Status"], rows))

    A("\n### TABLE basket_routes\n")
    rows = []
    for r in BASKET_ROUTES:
        d1_ = (r["c1k"] - _LASER_1K) * (1 + BASKET_MARGIN)
        d10_ = (r["c10k"] - _LASER_10K) * (1 + BASKET_MARGIN)
        rows.append([r["route"], f"{money(r['c1k'])} / {money(r['c10k'])}", f"{sgn(d1_)} / {sgn(d10_)}", money(r["tooling"], 0) if r["tooling"] else "-", r["note"]])
    A(md(["Route for the cone holes", "Perforation step @1k / @10k (before margin)", "Basket line 6 against the costed route, @1k / @10k", "Extra hard tooling", "Note"], rows))

    A("\n### TABLE electronics_d4\n")
    A(md(["Part (electronics.md revision 3, Part B)", "Board", "Price class at 1k (B3)", "Status", "In this cost as"],
         [list(x) for x in ELECTRONICS_D4]))

    A("\n### TABLE cost_risks\n")
    rows = []
    for r in res["cost_risks"]:
        ch = "; ".join(f"line {a} {sgn(b[0])} / {sgn(b[1])}" for a, b in r["lines"].items()) or "-"
        rows.append([r["case"], ch, money(r["tooling"], 0) if r["tooling"] else "-",
                     " / ".join(money(r["exw"][v]) for v in (1000, 5000, 10000)), money(r["landed_5k"]),
                     money(r["c89_5k"]), money(r["c99_5k"]),
                     f"{r['n89']:,}" if r["n89"] else "> 100,000", f"{r['n99']:,}" if r["n99"] else "> 100,000"])
    A(md(["Case", "Line change @1k / @10k", "Extra tooling", "Ex-works 1k / 5k / 10k", "Landed 5k, 25 %", "$89 @5k per backer", "$99 @5k per backer",
          "Backers to fund delivery @ $89", "Backers @ $99"], rows))

    A("\n### TABLE price_step\n")
    rows = []
    ps = res["price_step"]
    def nb(x):
        return f"{x['backers']:,}" if x else "> 100,000"
    for p in PRICE_STEP_ROWS:
        d = ps[str(p)]
        rows.append([f"${p}"] + [money(d["cf"][v]) for v in ("1000", "5000", "10000", "10kCD")] + [nb(d["fund_25"]), nb(d["fund_35"]), nb(d["repay_25"]),
                     money(d["own_cd"]), money(d["amz_cd"])])
    d = ps["ladder_up"]
    rows.append(["300 @ $89, rest @ $99", "-", "-", "-", "-", nb(d["fund_25"]), nb(d["fund_35"]), nb(d["repay_25"]), "-", "-"])
    A(md(["Price", "Crowdfund @1k", "Crowdfund @5k", "Crowdfund @10k", "Crowdfund @10k CD", "Backers to fund delivery, 25 %", "Backers to fund delivery, 35 %",
          "Backers to repay everything, 25 %", "Own site CAC $15 @10k CD", "Amazon @10k CD"], rows))

    # --- Headline
    A("\n### TABLE headline\n")
    u = all_units(REF_RATE)
    cons_rows = consumables()["rows"]
    rows = [
        ["Prototype spend, all three stages (required items)", money(t["Overall"]["total_required"], 0),
         f"{100 * t['Overall']['instruments_tools_safety'] / t['Overall']['total_required']:.0f} % reusable instruments, tools, safety gear; "
         f"{100 * t['Overall']['duty_and_handling'] / t['Overall']['total_required']:.0f} % import duty"],
        ["Materials per lid at 1k / 10k (D4 parts: spec D1 prices + lead changes)", f"{money(u[1000]['materials'])} / {money(u[10000]['materials'])}", "recalled base (spec D1 4.1, K12); lead changes unverified"],
        ["Ex-works at 1k / 5k / 10k", f"{money(u[1000]['exworks'])} / {money(u[5000]['exworks'])} / {money(u[10000]['exworks'])}", "spec basis (sum of nominals)"],
        ["Landed at 1k / 5k / 10k, 25 % tariff", f"{money(u[1000]['landed'])} / {money(u[5000]['landed'])} / {money(u[10000]['landed'])}", "tariff unverified"],
        ["Landed at 10k after cost-down, 10 % / 25 %", f"{money(cm_unit(10000, 0.10, cost_down=True)['landed'])} / {money(u['10kCD']['landed'])}", "spec D1 4.3 cost-down path"],
        ["Pilot unit cost, 50 / 300 units, landed at 25 %", f"{money(u[50]['landed'], 0)} / {money(u[300]['landed'], 0)}", "no hard tooling"],
        ["Hard tooling (spec list less the check-skirt, plus five added items; D4 changes)", money(tooling_total(), 0), "+/-30 %"],
        ["Lid mass, D4 parts (CAD V4; CAD v3 was 1,098 g, D1 944 g)", f"{lid_mass():,.0f} g",
         f"{MASS_TARGET_G - lid_mass():.0f} g under the {MASS_TARGET_G:,} g target, {MASS_LIMIT_G - lid_mass():.0f} g under the {MASS_LIMIT_G:,} g limit; "
         f"all-silicone rim {MASS_ALL_SILICONE_G:,.0f} g; 3.2 mm glass with the trim band about {mass_32_glass():,.0f} g (est.)"],
        ["All one-time costs, CM route", money(pre["total"] + pf["total"], 0), "prototypes to first production"],
        ["Contribution per backer at $89, 5k units, 25 %", money(crowdfund(89, u[5000])["cm"]), "after fees, fulfilment, reserve, 10 % marketing"],
        ["Contribution per backer at $99, 5k units, 25 %", money(crowdfund(99, u[5000])["cm"]), "after fees, fulfilment, reserve, 10 % marketing"],
        ["Contribution per backer at $79, 5k units, 25 %", money(crowdfund(79, u[5000])["cm"]), "$79 retail loses money at 1-5k in every retail channel"],
        ["Backers needed to fund delivery at $89 / $99 / lead mix, 25 %",
         " / ".join(f"{res['min_viable_campaign']['0.25'][x]['fund_delivery']['backers']:,}" for x in ("89", "99", "lead_mix")),
         "AirHood reached 3,153, Oilvent 2,054 (R01, R02)"],
        ["Cartridge: landed each at 1k / 10k tier; 3-pack ($24.99) contribution on own site",
         f"{money(cons_rows['1k tier']['landed'])} / {money(cons_rows['10k tier']['landed'])}; "
         f"{money(cons_rows['1k tier']['dtc_3pack'])} to {money(cons_rows['10k tier']['dtc_3pack'])}", "factory price $" + f"{CART_D4_1K:.2f} / ${CART_D4_10K:.2f}"],
    ]
    A(md(["Number", "Value", "Note"], rows))
    return "\n".join(out)



def prose_values(res):
    """Every number quoted in the text of docs/BOM_and_cost.md (revision D4), formatted as it is quoted."""
    V = {}
    t = res["prototype"]["totals"]
    R = D3_REF
    m0 = lambda x: money(x, 0)
    sg = lambda x, d=2: ("+" if x >= 0 else "") + money(x, d)
    near = lambda x, b: f"{int(round(x / b) * b):,}"
    us = all_units(REF_RATE)
    u10 = all_units(0.10)
    mv = res["min_viable_campaign"]
    # prototypes
    for key, st in (("g0", G0), ("ra", RA), ("rb", RB)):
        V[f"{key}_total"] = m0(t[st]["total_required"])
        V[f"{key}_d3"] = m0(R["proto"][st])
    V["proto_total"], V["proto_d3"] = m0(t["Overall"]["total_required"]), m0(R["proto"]["Overall"])
    V["proto_delta"] = sg(t["Overall"]["total_required"] - R["proto"]["Overall"], 0)
    V["rb_duty"] = m0(round(t[RB]["duty_and_handling"], -1))
    V["proto_duty"] = m0(round(t["Overall"]["duty_and_handling"], -1))
    V["proto_instr"] = m0(round(t["Overall"]["instruments_tools_safety"], -1))
    V["ra_delta"] = sg(t[RA]["total_required"] - R["proto"]["Rev A"], 0)
    V["rb_delta"] = sg(t[RB]["total_required"] - R["proto"]["Rev B"], 0)
    # unit cost
    for v, tag in ((1000, "1k"), (5000, "5k"), (10000, "10k")):
        V[f"exw_{tag}"] = money(us[v]["exworks"])
        V[f"exw_{tag}_d3"] = money(R["exw"][v])
        V[f"exw_{tag}_delta"] = sg(us[v]["exworks"] - R["exw"][v])
        V[f"landed_{tag}"] = money(us[v]["landed"])
        V[f"landed_{tag}_d3"] = money(R["landed25"][v])
        V[f"landed_{tag}_delta"] = sg(us[v]["landed"] - R["landed25"][v])
        V[f"landed10_{tag}"] = money(u10[v]["landed"])
        dl = (us[v]["landed"] + us[v]["fulfil"]) * (1 + KS_REPLACE)
        V[f"deliv_{tag}"] = money(dl)
    V["exw_pct_1k"] = f"{100 * (us[1000]['exworks'] / R['exw'][1000] - 1):.0f} %"
    V["exw_pct_10k"] = f"{100 * (us[10000]['exworks'] / R['exw'][10000] - 1):.0f} %"
    V["landed_1k_r"], V["landed_5k_r"] = m0(us[1000]["landed"]), m0(us[5000]["landed"])
    V["cd_after"] = money(us["10kCD"]["exworks"])
    V["landed_cd_10"], V["landed_cd_25"] = money(cm_unit(10000, 0.10, cost_down=True)["landed"]), money(us["10kCD"]["landed"])
    V["mat_1k"], V["mat_10k"] = money(us[1000]["materials"]), money(us[10000]["materials"])
    V["mat_delta_1k"], V["mat_delta_10k"] = sg(us[1000]["materials"] - R["mat_1k"]), sg(us[10000]["materials"] - R["mat_10k"])
    # sub-assembly and line deltas at 1k (D4 - D3)
    def sub_d(sub):
        ls = [l for l in BOM if l["sub"] == sub]
        return sum(l["c1k"] for l in ls) - sum(l["c1k_d3"] for l in ls)
    for sub, key in (("Basket", "basket"), ("Electronics", "elec"), ("Cartridge", "cart"), ("Puck", "puck"), ("Dome", "dome"), ("Hub and nut", "hub")):
        V[f"d_{key}"] = sg(sub_d(sub))
    for lid in (2, "2a", 6, 7, 8, 9, 10, 16, 17):
        V[f"line{lid}_1k"], V[f"line{lid}_10k"] = money(LINE[lid]["c1k"]), money(LINE[lid]["c10k"])
        V[f"line{lid}_d3"] = money(LINE[lid]["c1k_d3"])
        V[f"line{lid}_delta"] = sg(LINE[lid]["c1k"] - LINE[lid]["c1k_d3"])
        V[f"line{lid}_5k"] = money(line_cost_cm(LINE[lid], 5000))
    V["s10_1k"], V["s10_10k"] = money(change_sum("c1k", "s10")), money(change_sum("c10k", "s10"))
    for s_ in ("s3", "s8", "s9"):
        V[f"{s_}_1k"], V[f"{s_}_10k"] = money(change_sum("c1k", s_)), money(change_sum("c10k", s_))
    V["d3_mat_1k"], V["d3_mat_10k"] = money(res["bom"]["materials_d3"]["c1k"]), money(res["bom"]["materials_d3"]["c10k"])
    V["d1_mat_1k"] = money(res["bom"]["materials_spec_d1"]["c1k"])
    # basket and electronics detail
    V["laser_s"] = f"{_LASER_T:.0f} s"
    V["laser_1k"], V["laser_10k"] = money(_LASER_1K), money(_LASER_10K)
    rts = {r["key"]: r for r in BASKET_ROUTES}
    dl = lambda k_: ((rts[k_]["c1k"] - _LASER_1K) * (1 + BASKET_MARGIN), (rts[k_]["c10k"] - _LASER_10K) * (1 + BASKET_MARGIN))
    V["b2_save_1k"], V["b1_save_1k"] = money(-dl("B2")[0]), money(-dl("B1")[0])
    V["slow_add_1k"] = money(dl("A_slow")[0])
    V["deck_high_1k"], V["deck_high_10k"] = money(DECK_HIGH["c1k"]), money(DECK_HIGH["c10k"])
    V["pcba_1k"], V["pcba_d3_1k"] = money(LINE[16]["c1k"]), money(R["pcba_1k"])
    # tooling, one-time
    V["tooling"], V["tooling_d3"] = m0(tooling_total()), m0(R["tooling"])
    V["tooling_delta"] = sg(tooling_total() - R["tooling"], 0)
    V["tooling_k"] = f"${tooling_total() / 1000:.1f}k"
    V["bridge"] = m0(tooling_total("bridge"))
    V["bridge_saving"] = k(tooling_total() - tooling_total("bridge"))
    V["assist"], V["assist_d3"] = money(assist_per_unit()), money(R["assist"])
    V["over_r25"] = f"{100 * (tooling_total() / 85000 - 1):.0f} %"
    first = (tooling_total() - assist_per_unit() * 1000) / 1000 * (REF_RATE + HMF_RATE)
    V["first_ship_duty"] = m0(first)
    pre = pre_campaign()["total"]; post = post_fixed_cm()["total"]
    V["pre_k"], V["post_k"], V["all_k"] = k(pre), k(post), k(pre + post)
    V["all_onetime"], V["all_onetime_d3"] = m0(pre + post), m0(R["one_time"])
    V["post_d3_k"], V["pre_d3_k"] = k(R["post"]), k(R["pre"])
    V["soft300_total"] = m0(pre + post_fixed_300()["total"])
    # pilot
    V["pilot50"], V["pilot300"] = m0(us[50]["landed"]), m0(us[300]["landed"])
    V["ratio50"], V["ratio300"] = f"{us[50]['landed'] / us[1000]['landed']:.1f}", f"{us[300]['landed'] / us[1000]['landed']:.1f}"
    V["pilot_hubnut"] = m0(LINE[3]["c50"] + LINE[4]["c50"])
    # contribution
    cf = lambda p, v: crowdfund(p, us[v])["cm"]
    for p in (79, 89, 99, 109):
        V[f"c{p}_1k"], V[f"c{p}_5k"], V[f"c{p}_10k"] = money(cf(p, 1000)), money(cf(p, 5000)), money(cf(p, 10000))
        V[f"c{p}_5k_r"] = m0(cf(p, 5000))
    for p in (79, 89, 99):
        V[f"c{p}_5k_d3"] = money(R["c5k"][p])
    V["c_drop_5k"] = money(R["c5k"][89] - cf(89, 5000))
    V["c89_1k_before"] = money(crowdfund(89, us[1000])["cm_before_marketing"])
    V["amz99_5k_pct"] = f"{100 * amazon(99, us[5000])['cm'] / 99:.1f} %"
    V["amz99_cd_pct"] = f"{100 * amazon(99, us['10kCD'])['cm'] / 99:.1f} %"
    # campaign size
    f = lambda r, p: mv[r][p]["fund_delivery"]
    for p in ("79", "89", "99", "lead_mix"):
        x = f("0.25", p)
        V[f"n{p}"] = f"{x['backers']:,}" if x else "none below 100,000"
        V[f"n{p}_r"] = near(x["backers"], 100) if x else "none"
        V[f"pledged{p}"] = k(x["pledged_ex_shipping"]) if x else "-"
        y = f("0.35", p)
        V[f"n{p}_35"] = f"{y['backers']:,}" if y else "none below 100,000"
    V["n89_d3"], V["n99_d3"] = f"{R['n_fund'][89]:,}", f"{R['n_fund'][99]:,}"
    V["airhood_ratio89"] = f"{f('0.25', '89')['backers'] / 3153:.1f}"
    V["airhood_ratio99"] = f"{f('0.25', '99')['backers'] / 3153:.1f}"
    ps = res["price_step"]
    V["n109"] = f"{ps['109']['fund_25']['backers']:,}"
    V["n109_35"] = f"{ps['109']['fund_35']['backers']:,}"
    V["n_ladder"] = f"{ps['ladder_up']['fund_25']['backers']:,}"
    V["n_ladder_35"] = f"{ps['ladder_up']['fund_35']['backers']:,}"
    V["airhood_ratio_ladder"] = f"{ps['ladder_up']['fund_25']['backers'] / 3153:.1f}"
    V["own109_cd"], V["amz109_cd"] = money(ps["109"]["own_cd"]), money(ps["109"]["amz_cd"])
    fu = res["funding"]["0.25"]
    V["per_unit_300"] = m0(fu["300"]["cash_to_deliver_all"] / 300)
    def unit_cover(n, p):
        x = fu[str(n)]
        return x["campaign_net_organic"][str(p)] - (x["production"] + x["freight_duty"] + x["fulfil"] + x["replacements"])
    V["cover_1k_89"], V["cover_1k_99"] = k(unit_cover(1000, 89)), k(unit_cover(1000, 99))
    V["cover_3k_89"], V["cover_3k_99"] = k(unit_cover(3000, 89)), k(unit_cover(3000, 99))
    gaps = [fu[n]["campaign_net_organic"][p] - fu[n]["cash_to_deliver_all"] for n in ("1000", "3000") for p in ("89", "99")]
    V["gap_lo"], V["gap_hi"] = k(-max(gaps)), k(-min(gaps))
    V["cash_1k"] = k(fu["1000"]["cash_to_deliver_all"])
    V["pilot_gap"] = k(-(fu["300"]["campaign_net_organic"]["99"] - fu["300"]["cash_to_deliver_all"]))
    cs = [r["vs_post"] for r in res["at_category_size"] if r["price"] in ("89", "99", "lead_mix")]
    V["cat_lo"], V["cat_hi"] = k(-max(cs)), k(-min(cs))
    base = res["levers"][0]
    allten = [r for r in res["levers"] if r["case"].startswith("All three + 10")][0]
    ads = [r for r in res["levers"] if "ad-driven" in r["case"]][0]
    free = [r for r in res["levers"] if "free shipping" in r["case"]][0]
    V["all3ten_99"], V["all3ten_89"] = f"{allten['99']:,}", f"{allten['89']:,}"
    V["ads_89"] = f"{ads['89']:,}" if ads["89"] else "more than 100,000"
    V["ads_99"] = f"{ads['99']:,}" if ads["99"] else "more than 100,000"
    V["free_factor"] = f"{free['89'] / base['89']:.1f}"
    # consumables
    cons = consumables()
    py, rows = cons["per_year"], cons["rows"]
    lo_c = CART["cooks_range"][0]
    V["py_4_30"], V["py_4_lo"], V["py_3_30"] = m0(py[(4, 30)]["cost_3pack"]), m0(py[(4, lo_c)]["cost_3pack"]), m0(py[(3, 30)]["cost_3pack"])
    V["single_alone"] = money(-min(rows["1k tier"]["dtc_single_alone"], rows["10k tier"]["dtc_single_alone"]))
    V["pack3_lo"], V["pack3_hi"] = m0(min(rows["1k tier"]["dtc_3pack"], rows["1k tier"]["amazon_3pack"])), m0(max(rows["10k tier"]["dtc_3pack"], rows["10k tier"]["amazon_3pack"]))
    V["addon_lo"], V["addon_hi"] = m0(rows["1k tier"]["campaign_addon_3pack"]), m0(rows["10k tier"]["campaign_addon_3pack"])
    V["cart_1k"], V["cart_10k"] = money(CART_D4_1K), money(CART_D4_10K)
    V["cart_elements"] = money(CART_D4_ELEMENTS_1K)
    V["cart_delta"] = sg(CART_D4_1K - CART_D3_1K)
    V["cart_landed_1k"], V["cart_landed_10k"] = money(rows["1k tier"]["landed"]), money(rows["10k tier"]["landed"])
    V["pack3_own_1k"], V["pack3_own_1k_d3"] = money(rows["1k tier"]["dtc_3pack"]), money(R["cart_3pack_own"][0])
    V["cart_plus1_3pack"] = money(3 * (1 + REF_RATE + HMF_RATE + MPF_RATE))
    lid1 = cm_unit(1000); exf = (1 + lid1["scrap"] / lid1["materials"]) * (1 + CM[1000]["overhead"])
    V["cart_plus1_lid"] = money(exf * (1.01 * REF_RATE + 1 + HMF_RATE))
    V["cart_pleated"] = f"{CART_PLEATED_M2_D4:.2f} m²"
    subs = res["bom"]["subassemblies"]; m1 = res["bom"]["materials_model"]["c1k"]
    V["dome_asm_1k"] = money(subs["Dome"]["c1k"] + subs["Hub and nut"]["c1k"])
    V["basket_1k"] = money(subs["Basket"]["c1k"])
    top4 = sum(subs[x]["c1k"] for x in ("Electronics", "Dome", "Fan", "Cell pack"))
    V["top4_share"] = f"{100 * top4 / m1:.0f} %"
    V["dome_mass_share"] = f"{100 * subs['Dome']['mass_g'] / res['bom']['mass_lid_g']:.0f} %"
    # mass
    V["lid_mass"] = f"{lid_mass():,.0f} g"
    V["mass_vs_target"] = f"{MASS_TARGET_G - lid_mass():.0f} g"
    V["mass_vs_limit"] = f"{MASS_LIMIT_G - lid_mass():.0f} g"
    V["mass_silicone"] = f"{MASS_ALL_SILICONE_G:,.0f} g"
    V["mass_32"] = f"{mass_32_glass():,.0f} g"
    V["mass_32_margin"] = f"{MASS_LIMIT_G - mass_32_glass():.0f} g"
    # verdict and floors
    own = lambda p, v: dtc(p, us[v], CAC_LOW)["cm"]; amz = lambda p, v: amazon(p, us[v])["cm"]
    V["v79_own_1k"], V["v79_own_5k"] = m0(-own(79, 1000)), m0(-own(79, 5000))
    V["v79_amz_1k"], V["v79_amz_5k"] = m0(-amz(79, 1000)), m0(-amz(79, 5000))
    V["eb_delta"] = m0(cf(89, 1000) - cf(79, 1000))
    V["eb_cost_300"] = f"${300 * (cf(89, 1000) - cf(79, 1000)) / 1000:.1f}k"
    V["eb_cost_300_up"] = f"${300 * (cf(99, 1000) - cf(89, 1000)) / 1000:.1f}k"
    fl = res["price_floors"]["S2"]
    V["cf_floor_5k"], V["cf_floor_10k"], V["cf_floor_cd"] = m0(fl["5000"]["crowdfund_20_per_backer"]), m0(fl["10000"]["crowdfund_20_per_backer"]), m0(fl["10kCD"]["crowdfund_20_per_backer"])
    V["own_floor_5k"], V["own_floor_cd"] = m0(fl["5000"]["dtc_cac15_20pct"]), m0(fl["10kCD"]["dtc_cac15_20pct"])
    V["amz_floor_5k"], V["amz_floor_cd"] = m0(fl["5000"]["amazon_15pct"]), m0(fl["10kCD"]["amazon_15pct"])
    V["own_floor_cd_35"] = m0(res["price_floors"]["S3"]["10kCD"]["dtc_cac15_20pct"])
    V["own_floor_cd_10"] = m0(res["price_floors"]["S1"]["10kCD"]["dtc_cac15_20pct"])
    best = us["10kCD"]["exworks"]
    V["best_exw"] = money(best)
    r79 = res["required_exworks_at_79"]
    lo10, hi10 = sorted([r79["S1"]["dtc_cac15_20pct"], r79["S1"]["amazon_15pct"]])
    lo25, hi25 = sorted([r79["S2"]["dtc_cac15_20pct"], r79["S2"]["amazon_15pct"]])
    V["req10"] = f"{m0(lo10)} to {m0(hi10)}"; V["gap10"] = f"{m0(best - hi10)} to {m0(best - lo10)}"
    V["req25"] = f"{m0(lo25)} to {m0(hi25)}"; V["gap25"] = f"{m0(best - hi25)} to {m0(best - lo25)}"
    V["ml79"] = money(res["max_landed_at_79"]["crowdfund_organic_20"])
    d1 = [(assist_per_unit() - 4.0) * r for _, r, _ in TARIFFS] + [(assist_per_unit() - 0.8) * r for _, r, _ in TARIFFS]
    V["assist_eff_lo"], V["assist_eff_hi"] = money(min(d1)), money(max(d1))
    V["plan_1k"], V["plan_10k"] = m0(46.44 * (1 + K12_PLAN_PREMIUM)), m0(31.66 * (1 + K12_PLAN_PREMIUM))
    V["contrib_range"] = f"{m0(min(cf(89, 1000), cf(99, 1000)))} to {m0(max(cf(89, 5000), cf(99, 5000)))}"
    V["revb_fan_parts"] = m0(sum(i["subtotal"] for i in PROTO if i["id"] in ("RB-19", "RB-20", "RB-21")))
    V["g0_parts"] = m0(t[G0]["parts"])
    # cost risks
    cr = {r["case"].split(":")[0]: r for r in res["cost_risks"]}
    base_r = res["cost_risks"][0]
    both = res["cost_risks"][-1]
    V["risk_both_exw5k"] = sg(both["exw"][5000] - base_r["exw"][5000])
    V["risk_both_n89"], V["risk_both_n99"] = f"{both['n89']:,}", f"{both['n99']:,}"
    b2 = [r for r in res["cost_risks"] if "B2" in r["case"]][0]
    V["risk_b2_exw5k"] = sg(b2["exw"][5000] - base_r["exw"][5000])
    V["risk_b2_n89"], V["risk_b2_n99"] = f"{b2['n89']:,}", f"{b2['n99']:,}"
    dh = [r for r in res["cost_risks"] if r["case"].startswith("125 C")][0]
    V["risk_deck_exw5k"] = sg(dh["exw"][5000] - base_r["exw"][5000])
    slow = [r for r in res["cost_risks"] if "slow" in r["case"]][0]
    V["risk_b2_exw1k"] = money(base_r["exw"][1000] - b2["exw"][1000])
    V["risk_slow_exw1k"] = money(slow["exw"][1000] - base_r["exw"][1000])
    V["n_ladder_r"] = near(ps["ladder_up"]["fund_25"]["backers"], 100)
    V["adj_10k"] = money(change_sum("c10k"))
    V["s3_minus_s2_5k"] = money(cm_unit(5000, 0.35)["landed"] - us[5000]["landed"])
    V["mat_up_1k"], V["mat_up_10k"] = money(us[1000]["materials"] - R["mat_1k"]), money(us[10000]["materials"] - R["mat_10k"])
    b1 = [r for r in res["cost_risks"] if "B1" in r["case"]][0]
    V["risk_b1_n89"] = f"{b1['n89']:,}"
    V["risk_b2_save5k"] = money(base_r["exw"][5000] - b2["exw"][5000])
    V["risk_deck_add5k"] = money(dh["exw"][5000] - base_r["exw"][5000])
    V["risk_both_add5k"] = money(both["exw"][5000] - base_r["exw"][5000])
    return V


def d4_revision_note():
    """The D4 entry for docs/cost_model.json and the CSV, written from the model so it always matches."""
    u = {v: cm_unit(v) for v in (1000, 5000, 10000)}
    t = proto_tables()
    m89, m99 = min_campaign(single_price(89), REF_RATE), min_campaign(single_price(99), REF_RATE)
    return ("2026-11-23, revision D4 (lead sections 10 to 12, CAD V4): stepped basket built up by process step "
            f"(line 6 {money(LINE[6]['c1k'])} / {money(LINE[6]['c10k'])} at 1k / 10k, was {money(LINE[6]['c1k_d3'])} / {money(LINE[6]['c10k_d3'])}); "
            f"cartridge {money(CART_D4_1K)} / {money(CART_D4_10K)}; head and deck boards with 125 C deck parts, soft start and fold-back "
            f"(line 16 {money(LINE[16]['c1k'])} at 1k); 2.6 A flex; 5 mm trim; CAD V4 masses (lid {lid_mass():,.0f} g). "
            f"Ex-works {money(u[1000]['exworks'])} / {money(u[5000]['exworks'])} / {money(u[10000]['exworks'])} (D3 $49.26 / $37.90 / $33.58); "
            f"landed at 25 % {money(u[1000]['landed'])} / {money(u[5000]['landed'])} / {money(u[10000]['landed'])}; tooling {money(tooling_total(), 0)} "
            f"(D3 $94,000); backers to fund delivery {m89['backers']:,} at $89, {m99['backers']:,} at $99 (D3 9,575 / 7,225). "
            f"Prototype lists: RA-30 and RB-12 removed (D3 basket); RA-47 to RA-55 and RB-26 to RB-30 added (S1 heater, NTC test plugs, second logger, "
            f"fog source, seam inserts, 1.5 mm cap, stepped basket blanks, gas hob, CO alarm, hole-ring drill and tape, deck boards and flexes, "
            f"thermocouples, dummy cells); total {money(t['Overall']['total_required'], 0)} (D3 $4,623).")


def revision_notes():
    return REVISION_NOTES + [d4_revision_note()]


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
# 23 Nov 2026, revision D4 (lead sections 10 to 12, CAD V4 as built):
# - BOM lines carry CAD V4 masses (mass) and the CAD v3 masses (mass_v3, the D3 basis). The s8/s9 rows price the
#   CAD v3 masses; new s10 rows carry the step to CAD V4 and the parts of sections 10 to 12. c1k_d3 / c10k_d3 keep
#   the D3 line prices for the comparison tables.
# - BASKET_ELEMENTS: the stepped basket (line 6) and its cone sleeve (line 7) built up by process step on K12 3.3.2
#   rates; BASKET_ROUTES: other ways to make the 717 holes (cost risk 1). CART_ELEMENTS_D3 has a d4 column (Ø138 field).
# - Electronics: deck board, 125 C grades, soft start and fold-back (line 16), the 2.6 A flex (line 17); DECK_HIGH is
#   cost risk 2. ELECTRONICS_D4 and D4_PARTS feed the tables electronics_d4 and d4_parts.
# - HARD_TOOLING is a list of dicts with d3, prod (D4) and bridge values; tooling_total('d3') gives the D3 list.
#   The tooling assist is now a function (assist_per_unit) so the cost-risk scenarios can add tooling.
# - min_campaign() replaces the inline minimum-viable loop; scenario() patches lines and tooling for risk_cases().
# - $109 added to ALL_PRICES; LADDER_UP (300 @ $89, rest @ $99) and the price_step table; verdict rewritten.
# - Prototype lists: RA-30, RB-12 removed; RA-47..RA-55 and RB-26..RB-30 added; D4 revision note written at run time.
