# Power board M-E02 (fan power and motor driver): what it is and how to order it

Revision C, 28 November 2026. Design note: `DESIGN.md` (every part, number and source). Release report:
`reports/fab_report.md`. Interface notes for the CAD: `../board_interfaces.md` (section "Power board").

## What it does

The round 50 mm board on the aluminium plate in the drum's neck. It takes the battery's 3-4 V from the head
(12-way cable) and:

- makes **12 V** for the fan (boost converter U1), switched on and off by the head's FAN_EN wire;
- holds the fan to **about 8 W** in hardware (eFuse U2: it limits the current and cuts a short);
- passes the 12 V through the **fire thermostat** (J3): if the exhaust gets too hot, the fan has no power;
- **measures the fan's power** (INA219 U3) and the **board's temperature** (LM75B U4), and reads the **exhaust
  probe** (J5) and the thermostat's state (ADS1115 U5), all over I2C to the head;
- **drives the fan motor** (MCF8316A U6, a three-phase motor driver that needs no position sensor): speed from
  the head's FAN_PWM wire, start/stop from FAN_EN, speed pulses back on FAN_TACH, settings and faults over I2C;
- passes the **cartridge switch** (Hall board, J4) to the head: no cartridge, no fan.

Two headers are for the bench only: **J2** (the old 4-wire blower, as a spare) and **J8** (a hobby ESC, the
fall-back if the motor driver chip does not work for this motor).

![Power board, top side, labelled](reports/power_board_labelled.png)

| Connector | What plugs in | Pin 1 |
|---|---|---|
| J1 "CABLE" (12-way, JST XH) | the 12-way cable to the head (pin 1 to pin 1) | pin 1 = VBAT_SW, marked "1" on the silkscreen (right end) |
| J3 "TSTAT" (2-way plug-in screw terminal) | the fire thermostat's two leads (either way round) | - |
| J7 "MOTOR U V W" (3-way plug-in screw terminal) | the motor's three leads (any order: the order only sets the direction, the firmware can reverse it) | U at the left |
| J4 "HALL" (3-way JST PH) | the Hall board cable: 3V / G / O | 1 = 3V |
| J5 "PROBE" (2-way JST XH) | the exhaust probe's plug | - |
| J2 "BLOWER" (4-pin header, bench) | spare blower: +12 / G / T / P (female jumper wires) | 1 = +12 |
| J8 "ESC" (3-pin header, bench) | an ESC's servo plug: S / (open) / G | 1 = S |

The two screw-terminal plugs (DEGSON 15EDGK-3.5-02P and -03P, or Phoenix MC 1,5/2-ST-3,5 and /3-ST-3,5) are
**bought separately** (JLC fits only the headers on the board).

## How to order it at JLCPCB (with assembly)

1. Go to jlcpcb.com, "Order now", upload `fab/power_board_gerbers.zip`. JLC should read **4 layers, 50 x 50 mm**.
2. Board options:
   - Base material FR-4, **layers 4**, **thickness 1.6 mm**, **material TG155 or higher** if offered (the board
     sits on a plate that can reach about 125 C on gas; TG135 is too close);
   - layer stack: JLC's default 4-layer stack (JLC04161H-7628 class); outer copper 1 oz, inner 0.5 oz;
   - surface finish **ENIG** (flat pads for the 0.5 mm-pitch chips);
   - via covering: **"Tented"** is fine; if JLC offers **"Epoxy filled and capped" (via-in-pad)** for free or a
     small fee, take it (the 24 vias in the motor chip's thermal pad then cannot drain solder);
   - quantity 5, colour green (any), "Remove order number": **choose the option that leaves it off** if there is
     no room (small fee) - or let JLC put it where it likes;
   - everything else as offered.
3. Turn on **PCB Assembly**: **Standard** (not Economic: parts are on **both sides**), **"Assemble both sides"**,
   quantity 2 (or 5), tooling holes "Added by JLC", confirm parts placement: yes.
4. Upload `fab/power_board_bom_jlc.csv` (BOM) and `fab/power_board_cpl_jlc.csv` (placement).
5. On the parts page, check every line: the part behind the LCSC number, its package and its stock. The numbers
   marked LOW confidence in `DESIGN.md` section 13 are the ones to look at first. **If a part is out of stock**, do
   not let JLC substitute it silently: the "Second choice" column in the BOM file names an alternative; put its
   number into `make_schematic.py`, re-run the release, upload again.
6. Through-hole parts (J1-J5, J7, J8): JLC solders them (hand or selective); they appear in the BOM, so accept them.
7. Pay. Keep the files you uploaded (their SHA-256 are in `reports/fab_report.md`).

### What to check in JLC's preview before paying

- **Outline:** a 50 mm circle with the 10 x 7 mm notch at the bottom, three round holes and one small slot
  (3 x 5 mm, right of centre, for the motor leads). Nothing else cut.
- **Layers:** 4 copper layers; the second (In1) is almost solid copper (ground).
- **Top side placement**, rotate and zoom on each of these:
  - **U6** (the motor chip, 7 x 5 mm, 40 pins): its pin-1 dot at the corner marked on the silkscreen (top left of
    the chip as the picture shows it); its 24 thermal vias under the centre pad;
  - **U1** (the boost, 3 x 4 mm): pin-1 dot at the corner marked on the silkscreen;
  - **J1**: the header's open side and its pin 1 at the "1" mark;
  - **J3 and J7**: the openings (where the plugs go) face the notch (down in the picture);
  - **L1, L2** (inductors) and the capacitors (all ceramic) have no polarity.
- **Bottom side placement:** U2 (eFuse), U3 (INA219), U5 (ADS1115) and Q1-Q5: pin 1 at the silkscreen dot. The
  bottom side is shown as seen from below: compare with the bottom-side plot in `fab/plots/`.
- Parts JLC marks as "not placed" should be only the test pads, the holes and the two net ties (none in the BOM).

## What it costs (estimate, not a quote)

For 5 bare boards with 2 assembled (all figures estimated from recalled JLC prices and R1; shipping and taxes not
included): boards (4 layers, ENIG, TG155) about $20-30; Standard assembly set-up for two sides about $51 [R1];
stencils about $15; about 11 extended surface-mount part types at about $3 each plus the 7 through-hole
connectors (about $25-55 in loading fees together); parts about $10-15 per board. **About $140-180 for the order,
or about $70-90 per assembled board.** The two terminal plugs per board are extra (about $1-2 each, est.).
The price JLC shows after the BOM upload is the one that counts.

## First checks when it arrives (bench, before it goes into the lid)

You need: a bench supply (3.7 V, current limit 0.5 A at first, then 3 A), a second 3.3 V supply or the head
board, a multimeter. **Feed it through J1 with a cable made pin 1 to pin 1** (check with the meter first).

| Step | Do | Test pad (silkscreen number) | Expect |
|---|---|---|---|
| 1 | Nothing connected. Meter (resistance) from J1 pin 1 to pin 3 | - | more than 1 kOhm (no short on the battery input) |
| 2 | Supply 3.7 V on J1 pins 1-2 (+) and 3-4 (-), 3.3 V on pin 12; FAN_EN (pin 5) left open | TP1 VBAT_SW | 3.7 V |
| 3 | | TP7 +3V3_SW | 3.3 V |
| 4 | | TP2 +12V_BOOST | about 3.2-3.6 V (est.: the boost is off and its output follows the input through the chip's rectifier) |
| 5 | | TP3 TSTAT_A, TP4 +12V_FAN | 0 V (the eFuse is off) |
| 6 | | TP11 MOT_AVDD | 0 V (the motor chip has no supply) |
| 7 | Supply current with FAN_EN open | - | under 5 mA |
| 8 | Raise FAN_EN: 3.3 V through 1 kOhm onto J1 pin 5 | TP5 FAN_EN | 2.7-3.3 V |
| 9 | | TP2 +12V_BOOST | **11.75-12.56 V** (12.15 V nominal) |
| 10 | Thermostat (or a wire link) in J3 | TP3 TSTAT_A, TP4 +12V_FAN | both 11.75-12.56 V; without the thermostat: TP3 12 V, TP4 0 V |
| 11 | | TP11 MOT_AVDD | 3.3 V (the motor chip is awake) |
| 12 | | TP12 MOT_NFAULT | 3.3 V (no fault; 0 V = the chip reports a fault: read it over I2C) |
| 13 | | TP6 EFUSE_FLT | 3.3 V (0 V = eFuse fault) |
| 14 | Supply current, FAN_EN high, no motor | - | under 60 mA (est.) |
| 15 | Hall board on J4, magnet near it / away | TP9 CART | 0 V / 3.3 V |
| 16 | Exhaust probe on J5 at room temperature, head board connected | TP10 NTC_EXH | about 2.2 V at 25 C (100 k probe, 47 k pull-up at the head); 3.3 V = probe open |
| 17 | Head board connected: I2C scan, then a direct read of address 0x01 | - | 0x40 (INA219), 0x48 (LM75B), 0x49 (ADS1115) answer; the motor chip answers at 0x01 only while FAN_EN is high |
| 18 | Motor on J7, FAN_EN high, the firmware's motor bring-up (DESIGN.md section 10) at the lowest speed | TP8 FAN_TACH | pulses; current limit of the bench supply at 3 A |

Ground for the meter: TP13 or TP14 (silkscreen numbers 13 and 14). TP1, TP2, TP3, TP4, TP5, TP7 and TP14 sit in the
top-right corner beside the cable header and are reachable with every plug in; the others (TP6, TP8-TP13, TP15) sit
under the two terminal plugs (unplug them to reach). Each pad's number is printed beside it.

If step 9 fails: check U1's orientation and L1 first. If step 11 fails with step 10 good: check U6's orientation
and Q3 (DRVOFF). If the supply current jumps at step 8 with 0 V at TP2: short on the 12 V side (C13, C30-C32).

## What is not confirmed

See `DESIGN.md` sections 3 and 13: the motor driver's few unverified pins and land pattern (marked in its pin
table), several LCSC numbers and stock figures, the plugs' heights, and the parts whose temperature rating is
below 125 C (issue for the lead: the plate on gas).
