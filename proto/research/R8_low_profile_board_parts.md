# R8: Low-profile parts for the merged main board

Date: 28 November 2026. Status: complete. 30 of 30 web searches used; pages could not be opened, so only search-result text was read.

What this answers: `proto/PROTO_BRIEF.md` section 10.2 item 2 and the head stack of 10.3. One round main board of about 72 mm, 1.0 mm thick, four copper layers, sits in the grip head. The power board M-E02 is merged into it. Parts on its **top face** may be **2.0 mm** tall at most (1.6 mm wanted). Parts on its **underside** may be up to about **9 mm** tall, but only in the two D-shaped spaces beside the 40 x 62 mm battery pack.

Files:
- this report;
- `R8_parts.csv`: one row per part (first choices, alternates, the ICs re-checked, and the bought items), with the columns the task asked for;
- `R8_search_log.txt`: what each of the 30 searches returned.

How facts are tagged:
- **[web: site]**: seen in a search result on 28 November 2026. Stock figures are snapshots with no date shown.
- **[report: file]**: from an earlier project report.
- **[KiCad lib]**: measured here from the footprints and 3D models of the installed KiCad 9.0.7 library. The library's generator builds them from the maker drawing named in each footprint, so they are a second source, not the maker's drawing itself. They go on the check list.
- **[recalled]**: general knowledge, not confirmed here. **UNCONFIRMED**, and on the founder's check list.
- **[est]**: worked out here.

---

## In plain words

1. **Nearly every first choice has an LCSC number, so JLCPCB can fit it.** Two do not yet have confirmed LCSC stock:
   - the USB-C socket (none in stock in one snapshot; JLCPCB can buy it from DigiKey or Mouser, and the old socket is the fall-back);
   - the 1.2 mm inductor for the 3.3 V converter (no LCSC listing seen; search its part number).

   The lowest parts that do the jobs are:
   - two WAGO push-in terminals for the motor's and thermostat's bare wires, 4.5 mm tall;
   - a JST PH battery socket, 5.5 mm;
   - a JST SH socket for the Hall board, 3.0 mm;
   - the 105 C version of the ESP32-C3-MINI-1 module, 2.4 mm;
   - a 1.5 mm push button with a click.
2. **The top face stays at 1.5 mm or less**, which beats the 1.6 mm wish. The button is the tallest part there. This holds only if the 1206 capacitors (1.8 mm) and the eFuse (1.7 mm) go underneath. Everything taller hangs underneath in the two D-spaces. The tallest part underneath is the probe socket, about 6 to 7 mm (not confirmed). Without it, the tallest underneath is the battery socket at 5.5 mm.
3. **The motor's wires push straight into the board.** They must be 24 AWG or thicker. The WAGO terminal takes 24 to 18 AWG stranded wire, stripped 7 to 9 mm: press its button, push the wire in, let go. To take a wire out, press the button and pull. **26 AWG is too thin** for it. The battery's 26 AWG leads therefore stay on their JST plug.
4. **The thermostat's wires go into the same kind of terminal.** Two cautions:
   - its leads are usually only 70 mm long, and the brief wants 100 mm or more, so order the long-lead version;
   - their wire size was not found, so check it is 24 to 18 AWG.
5. **The Hall board's cable can be bought ready-made.** Use a 4-pin JST SH socket at both ends and a "STEMMA QT / Qwiic" cable from Adafruit, SparkFun or Pimoroni (50 to 500 mm). Nobody crimps anything.
6. **One awkward fact: JST makes no 2-pin low (surface-mount, side-entry) socket for the XH plugs that the 100 k probes come with.** The plan:
   - a 4-pin XH socket takes two probes;
   - you move each probe's two metal contacts into a 4-way plastic housing with a pin. That is the same move as the battery-polarity fix in R7. No crimping, no soldering.
7. **Two parts the earlier boards used break the brief's heat rule:**
   - the HRO USB-C socket is rated only to **80 C**. The first choice is now the GCT USB4105-GF-A (85 C, recalled). LCSC showed none in stock, so JLCPCB would buy it from DigiKey or Mouser;
   - the frosted acrylic light ring softens near 100 C (recalled). On gas, frosted polycarbonate is safer.
8. **Most small chips here are 85 C parts:**
   - the 85 C parts are the accelerometer, the charger, the LED driver and the JST connectors. No 105 C accelerometer is stocked at LCSC; the one found has been discontinued;
   - the ESP32 module (105 C), the ADC, the current monitor and the X7R capacitors (125 C) are rated above 105 C;
   - the motor driver, the step-up converter and the eFuse are rated by chip temperature (125 to 150 C), which leaves margin over a 105 C head.
9. **What you buy separately** (section 5): two short SH cables, the 100 k probes, a few XH housings, the 150 C thermostats with long leads, and the battery pack from R7.

---

## 1. The board, and the rules used

| Item | Value | Source |
|---|---|---|
| Board | round, about 72 mm, 1.0 mm FR-4, 4 copper layers | [report: brief 10.2, 10.3; task] |
| Top face | parts 2.0 mm at most, 1.6 mm wanted; then 0.4 mm clearance and a 1.5 mm aluminium top cap | [report: brief 10.3] |
| Underside | parts up to about 9 mm, only in the two D-spaces beside the pack. Each D is about 17.8 mm deep with a 64.9 mm straight side; 12.0 mm from the floor to the board's underside | [report: R7 sections 2.1 and 5; task] |
| Heat | head up to 60 C on induction; 85 C or more for minutes on gas. Prefer 105 C parts; none under 85 C | [report: brief 10.5 item 9; task] |
| Assembly | JLCPCB fits every part. The founder solders and crimps nothing. Wire ends go into push-in terminals 5 mm tall or less; everything else plugs in | [report: brief 10.2] |
| Through-hole parts | **avoid on this board.** A JST XH or PH pin is about 3.4 mm long below the part, so on a 1.0 mm board its tail stands about 2.4 mm above the top face, over the 2.0 mm allowance and against the aluminium cap | [KiCad lib: JST_XH_S2B-XH-A model, pins to z -3.40]; [est] |

**Where nothing suitable is stocked at LCSC**, the two routes are:
- JLCPCB's parts sourcing (they buy from DigiKey or Mouser and fit it, which adds days to weeks) [report: R1 section 4, recalled];
- or a helper hand-fits the part after delivery. This is the last resort, because the brief says the founder solders nothing.

Each such case is named below.

---

## 2. The short list the board designer can adopt as it is

| # | Job | Part | LCSC | Height (mm) | Face |
|---|---|---|---|---|---|
| 1 | Motor's 3 leads | WAGO 2060-453/998-404, push-in, 3 poles | C2765056 | 4.5 | under |
| 1 | Thermostat's 2 leads | WAGO 2060-452/998-404, push-in, 2 poles; or the 3-pole part with one pole empty | C2765055 (or C2765056) | 4.5 | under |
| 2 | Battery | JST S2B-PH-SM4-TB(LF)(SN), side entry | C295747 | 5.5 | under |
| 3, 11 | Hall board, and any small signal | JST SM04B-SRSS-TB(LF)(SN), 4 poles, side entry | C160404 | 2.96 | under |
| 3 | Temperature probes, two per socket | JST S4B-XH-SM4-TB(LF)(SN), side entry | C161861 | about 6.1 to 7.0 (UNCONFIRMED) | under |
| 4 | USB-C | GCT USB4105-GF-A (JLC parts sourcing if LCSC has none) | C3020560 | 3.31 | under, at the edge |
| 5 | User button | XKB TS-1187A-B-A-B (basic part) | C318884 | 1.5 | top |
| 5 | BOOT, RESET | XKB TS-1187A-B-A-B | C318884 | 1.5 | under |
| 6 | Light-ring LEDs | KENTO KT-0603W white, KT-0603R red (basic); Everlight 19-217/Y5C amber | C2290, C2286, C72038 | UNCONFIRMED (allow 1.1) | top |
| 7 | Controller | ESP32-C3-MINI-1-H4X, 105 C (or -H4) | C41349510 (C2934569) | 2.4 (recalled) | under |
| 8 | Accelerometer | ST LIS2DH12TR | C110926 | 1.0 | top or under |
| 9 | Probe inputs | TI ADS1115IDGSR, two of them (8 inputs) | C37593 | 1.1 (recalled) | top or under |
| 10 | Step-up inductor | Sunlord MWSA0603S-3R3MT | C408446 | 2.8 to 3.0 | under |
| 10 | 3.3 V buck-boost | TI TPS63802DLAR + a 0.47 µH 2.5 x 2.0 x 1.2 mm inductor | C2845237 | 1.0 / 1.2 | top |
| 10 | 22 µF 25 V | Samsung CL31A226KAHNNNE, 1206 X5R | C12891 | 1.8 max | under (or top) |
| 10 | 10 µF 25 V | Samsung CL31B106KAHNNNE, 1206 X7R | C14860 | 1.8 max | under (or top) |

The ICs carried over (TPS61088, TPS259621, INA219, MCF8316A, BQ24075, AW9523B) all have LCSC numbers and are 1.7 mm tall or less (section 3.10).

---

## 3. Item by item

### 3.1 Push-in terminals for bare wire ends (motor 3 poles, thermostat 2 poles)

**First choice: WAGO 2060 series, SMD, push-button, Push-in CAGE CLAMP.**

| Item | 2060-452/998-404 (2 poles) | 2060-453/998-404 (3 poles) | Source |
|---|---|---|---|
| LCSC | **C2765055** | **C2765056** | [web: lcsc.com, jlcpcb.com partdetail C2765055] |
| Stock seen | 150, minimum order 5 | 6,957 | [web: cached LCSC pages; date not shown] |
| Other stock | DigiKey (CN site) 208,122; element14 2499130 | Future Electronics 39,000; Buerklin 09H3132 | [web] |
| Size (W x H x D) | **7.9 x 4.5 x 13.1 mm** | **11.9 x 4.5 x 13.1 mm** | 2-pole [web: WAGO data sheet]; 3-pole [est: plus one 4.0 mm pitch] |
| Pitch | 4.0 mm | 4.0 mm | [web: WAGO] |
| Rating | 9 A, 160 V (WAGO; one reseller says 320 V) | same | [web: wago.com] |
| Wire | fine-stranded without ferrule **0.2 to 0.75 mm² = 24 to 18 AWG**; with insulated ferrule 0.25 to 0.34 mm² | same | [web: WAGO data sheet] |
| Strip length | **7 to 9 mm** | same | [web: WAGO] |
| Temperature | -60 to +105 C | same | [report: the lead's earlier search, quoted in the task]; not seen again in this round |
| Wire direction | parallel to the board ("horizontal with board") | same | [web: DigiKey listing title] |

**How a wire goes in and comes out.**
- In: strip 8 mm, press the button, push the wire to the stop, release, then tug to check. For fine-stranded wire, the button is pressed while the wire is pushed in [web: "a push-button is used to operate this terminal block"; method recalled].
- Out: press the button and pull.

**Motor's leads.** Silicone-insulated stranded copper. The flat 20 mm class motors of the R6 search have 22 to 24 AWG leads, 100 to 150 mm long [report: R6_search_log.txt S1, S4, S8, S27].
- 24 to 22 AWG is inside the 2060's range.
- Its current is about 1.5 A against 9 A.

**Is 26 AWG too thin?** Yes. 26 AWG is about 0.13 mm², below the 0.2 mm² minimum [web: WAGO range; 26 AWG area recalled]. Two consequences:
- the motor chosen in R6 must have leads of 24 AWG or heavier;
- the battery's 26 AWG leads [report: R7] stay on their PH plug.

**Tinned ends.** Many motors come with solder-dipped lead ends. Whether WAGO approves solder-dipped ends in the 2060 was not seen: UNCONFIRMED.
- The safe method: cut off the dipped end and strip 8 mm of fresh strands.
- Silicone insulation is thick, about 1.2 to 1.7 mm across for 24 to 22 AWG [recalled]. The 2060's largest insulation diameter was not seen: check it on the WAGO sheet.

**Footprint.** Not in the KiCad 9.0.7 library [KiCad lib: TerminalBlock_WAGO holds 233, 236, 2601 and others, no 2060].
- Fetch it with `easyeda2kicad --full --lcsc_id=C2765056` (and C2765055) on a machine with web access, or draw it from the WAGO drawing.
- Check every pad, including the two fixing pads [report: TOOLING 8.1].

**Stock tip.** The 2-pole part shows only 150 at LCSC. Fitting the **3-pole part in both places** gives one part number, one feeder fee and 6,957 in stock. On the thermostat's terminal, pole 3 stays empty and is marked "NC" on the silkscreen.

**Alternate: DORABO DB2062-4.0-2P-WT (C7435485) and DB2062-4.0-3P-WT (C7435486).** They are WAGO 2060-class clones at LCSC.
- Listing text: "18~24 [AWG], 4 mm, 9 A, -60 C ~ +105 C, 320 V, white" [web: LCSC].
- Height, strip length and button were not seen [web]. Read the DORABO drawing before using them.

**Not for these leads: WAGO 2059** (2.7 mm tall, 3.0 mm pitch, 26 to 22 AWG, 3 A, strip 4 to 5.5 mm).
- It is a PUSH WIRE terminal for **solid** wire; no stranded rating was seen [web: Farnell, DigiKey, Buerklin, elpro].
- Stranded silicone motor leads would not hold reliably in it.

**Phoenix PTSM 0,5** (2.5 mm pitch, 6 A, 0.5 mm²) is in KiCad's library as the vertical SMD form. Its height and an LCSC source were not seen [web: phoenixcontact.com].

**Fall-back, as the brief says:** solder pads beside each terminal.

### 3.2 Battery socket

**First choice: JST S2B-PH-SM4-TB(LF)(SN), LCSC C295747**, side entry, surface mount.

| Item | Value | Source |
|---|---|---|
| Height | **5.5 mm** (JLCPCB's "Z-height") | [web: jlcpcb.com C295747]. The earlier envelope of 4.8 mm [report: TOOLING 10.5, recalled] is **too low: model 5.5 mm** |
| Plan | body 7.9 x 7.6 mm including the fixing tabs; courtyard 9.2 x 10.2 mm | [KiCad lib: Connector_JST:JST_PH_S2B-PH-SM4-TB...] (no 3D model in the library; the project's envelope model is in `lib/panhalo_p1`) |
| Rating | 2 A; -25 to +85 C including its own heating | [web: datasheets.com, flux.ai]. JST's PH sheet gives the 2 A for 24 AWG [report: R7] |
| Stock | LCSC 47,915; from $0.1075 | [web: snapshot] |
| Mating plug | the PHR-2 housing on the pack's leads (R7's USE-104060-3K-PCBJST) | [report: R7] |

The pack's 26 AWG leads and the 2 A plug rating are why the firmware holds the battery at 2.0 A or less [report: brief 10.2, R7]. No JST PH polarity standard exists: meter every pack [report: R7 section 11].

**Higher-current alternative.** Flat packs of the R7 size were all seen with PH 2.0 plugs [report: R7]. A pack with **bare leads of 24 to 18 AWG** can go into a WAGO 2060-452 (9 A).
- JST XH (3 A) is not an option: **JST makes no 2-pole XH side-entry SMD header** (3.3).
- Its through-hole version breaks the 1.0 mm board's top-face limit (section 1).

### 3.3 Small signal sockets (JST SH and GH), and the probe socket

**JST SH, 1.0 mm pitch, side entry ("SMxxB-SRSS-TB(LF)(SN)").**

| Poles | LCSC | Stock seen | Body (W x D x H) | Source |
|---|---|---|---|---|
| 2 | C160402 | about 625 | 4.0 x 4.25 x 2.96 mm | [web: lcsc.com]; size [KiCad lib model] |
| 3 | C160403 | **out of stock** | 5.0 x 4.25 x 2.96 | [web] |
| 4 | **C160404** | about 44,000 in one capture, 2,345 in another | 6.0 x 4.25 x 2.96 | [web] |
| 6 | C160405 (extended at JLCPCB) | not seen | 8.0 x 4.25 x 2.96 | [web] |

- Rating: 1 A per contact with 28 AWG wire, 50 V [web: JST pre-crimped SH leads at RS].
- Temperature: -25 to +85 C [web: LCSC, flux].
- KiCad has every footprint with a 3D model.

**Ready-made SH cables** (the founder crimps nothing):
- **4-pin "STEMMA QT / Qwiic" cables**, SH 4-pin at both ends:
  - Adafruit 4399 (50 mm) and 5384 (300 mm) [web: adafruit.com];
  - Pimoroni 50, 200 and 500 mm [web: shop.pimoroni.com];
  - Adafruit 4210 (100 mm) and 4401 (200 mm), and SparkFun's Qwiic cables [recalled].
  - Wire colours: black GND, red 3.3 V, blue SDA, yellow SCL [web: Pimoroni]. Pimoroni's newer 500 mm cables use other colours [web].
- For other pole counts, no ready-made cable was seen. JST sells **pre-crimped SH leads**, single- or double-ended, 150 or 300 mm, 28 AWG (RS 3116653, 1667293) [web: rs-online]. They push into SHR housings by hand: no tool, no crimping.

**JST GH, 1.25 mm pitch, locking ("SMxxB-GHS-TB(LF)(SN)").**
- Size: 4.25 mm tall; 2-pole 5.75 wide, 4-pole 8.25, 6-pole 10.75 [KiCad lib model].
- Rating: 1.0 A with 26 AWG, 50 V [web: JST GH sheet]; -25 to +85 C [web: Future].
- LCSC: one JLCPCB page, C189895, came back for a GH search, but the result did not say which part it is [web]: UNCONFIRMED.
- Ready-made cables: Adafruit 6-pin GH, 100 mm (ADA5754); SparkFun GHR-04V to GHR-06V, 100 or 150 mm (17854, 17239); Origin Hobbies GH 4-pin to 4-pin, 150 mm [web]. **No 2- or 3-pin GH-to-GH cable was found.**
- GH locks, but it is 1.3 mm taller than SH and its cables are harder to find. SH is the first choice.

**A 105 C option: Molex PicoBlade 53261-xx71** (1.25 mm, side entry SMD).
- Size: 3.40 mm tall; 3-pole body 8.9 x 4.2 mm [KiCad lib model].
- Temperature: **-40 to +105 C** in Molex's sheet, with a PA46 housing [web: Molex 987651-3691]. Some distributors list +85 C (conflict).
- Molex sells ready-made PicoBlade cables (the 15134 series) [recalled].
- No LCSC listing was seen: it would need JLCPCB's parts sourcing.

**The probe plug and its socket.** The 100 k B3950 probes bought for 3D printers come with a white 2-pin 2.54 mm plug of the "XH2.54" type [report: R2 5.1]. Whether it is a true JST-XH housing is still to check [report: R2].
- **JST's XH data sheet lists side-entry SMD headers only in 3, 4 and 6 poles** [web: MIT copy of JST eXH.pdf; also only S3B/S4B/S6B in the KiCad library]. There is no S2B.
- The through-hole versions stand too tall on the top face (section 1).

So:
- **First choice: JST S4B-XH-SM4-TB(LF)(SN), LCSC C161861.**
  - Rating: 3 A, 250 V, -25 to +85 C [web: LCSC]. Stock is "limited" and DigiKey quotes a 16-week factory lead time [web].
  - One socket takes **two probes**: the founder moves each probe's two crimped contacts out of its 2-way housing into a bought JST XHP-4 housing (positions 1-2 and 3-4). A pin lifts each contact's latch, exactly as in R7's polarity fix [report: R7 section 11].
  - Three sockets give six probes.
  - Height: no 3D model exists. About 6.1 to 7.0 mm [est from the right-angle through-hole XH model, 6.10 mm above the board, KiCad lib]: UNCONFIRMED.
  - Plan: about 13.4 x 7.0 mm [est from the KiCad 3-pole outline 10.9 x 7.0 plus one 2.5 mm pitch].
- **Alternate:** if the founder finds 100 k probes sold with JST **PH** 2.0 plugs (not seen in this round), use S2B-PH-SM4-TB (C295747, 5.5 mm) per probe and skip the re-housing.

### 3.4 USB-C socket (16 pins, underside, at the board edge)

| | **First choice: GCT USB4105-GF-A** | Alternate: HRO TYPE-C-31-M-12 | Alternate: SHOU HAN TYPE-C 16PIN 2MD(073) |
|---|---|---|---|
| LCSC | C3020560 | C165948 | C2765186 |
| JLC class | not seen | extended [report: head board BOM] | **extended** (not basic) [web: JLCPCB] |
| Stock seen | **0** in one LCSC snapshot; DigiKey 11198441, Mouser 640-USB4105-GF-A | not seen | not seen |
| Height | **3.31 mm** above the board; shell stakes 0.95 mm below it [KiCad lib model] | 3.16 to 3.26 [recalled; report: TOOLING envelope 3.26]: UNCONFIRMED | not seen |
| Plan | 8.94 x 7.78 mm [KiCad lib model] | 8.94 x 7.3 [web: flux.ai; KiCad lib] | not seen |
| Rating | 5 A (KiCad footprint text) | 5 A, 20 V [web: JLCPCB] | 3 A, 5 V [web] |
| Temperature | -25 to +85 C [recalled]: UNCONFIRMED | **-30 to +80 C** [web: JLCPCB] | not seen |
| Footprint | KiCad `USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal`, with 3D model | KiCad footprint; model missing (project envelope) | easyeda2kicad C2765186 |

- **The head board's HRO socket is rated only to 80 C**, under the brief's 85 C floor. Hence the GCT part.
- If LCSC still has no GCT stock on the order day, JLCPCB's parts sourcing buys it from DigiKey or Mouser.
- If the lead prefers the HRO part, it needs a written waiver. The argument for one: the socket carries no current while the head is hot, because the fan is blocked whenever USB is in and charging waits below 43 C [report: head board DESIGN.md 3.5, 3.12].
- 3.31 mm sits at the task's 3.3 mm figure.
- Mounted upside down on the underside, the shell's 0.95 mm stakes end about flush with the top face of a 1.0 mm board [est].

### 3.5 Push buttons

**User button (top face). First choice: XKB TS-1187A-B-A-B, LCSC C318884 (JLC basic).**

| Item | Value | Source |
|---|---|---|
| Height including the plunger | **1.5 mm** | [web: LCSC] |
| Plan | 5.1 x 5.1 mm body, 6.5 mm over the legs | [web; KiCad lib footprint fab] |
| Force | **160 gf, about 1.57 N**: at the bottom edge of the 1.6 to 2.6 N band | [web: LCSC, JLCPCB] |
| Life | 100,000 cycles | [web] |
| Contact | 50 mA, 12 V | [web: Octopart] |
| Temperature | **-30 to +85 C**. This answers the head board's open question: it is the 85 C class, not 70 C | [web: JLCPCB]; [report: head board DESIGN.md 3.9] |
| Travel | not seen (an unlabelled "0.15 ± 0.05" in one listing) | UNCONFIRMED |
| Footprint | KiCad `Button_Switch_SMD:SW_Push_1P1T_XKB_TS-1187A` (model missing; project envelope 1.5 mm) | [KiCad lib]; [report: TOOLING] |

**Alternate, stiffer click: Alps SKQGADE010.**
- 5.2 x 5.2 x 1.5 mm, **260 gf, about 2.55 N** [web: Future, Jameco, RS].
- The SKQG family is rated -40 to +90 C (seen on the SKQGAFE010 listing at JLCPCB, C202424, which is the 1 N version and too soft) [web].
- KiCad has `SW_SPST_SKQG_WithStem` with a 1.50 mm model.
- No LCSC listing of SKQGADE010 was seen: JLCPCB's parts sourcing.
- SKQGAKE010 is 3.43 N [web]; SKQGAEE010 is discontinued [web: RS].
- Life not seen.

**BOOT and RESET (underside):** the same TS-1187A. They are reached with the board lifted out of the head.
- Normal flashing over the ESP32-C3's own USB port does not need them: the flashing tool resets the chip into download mode by itself [recalled].
- They are for recovery only.

### 3.6 Light-ring LEDs (top face)

| Colour | First choice | LCSC | Data | Source |
|---|---|---|---|---|
| White | KENTO KT-0603W | C2290 (basic) | 360 mcd at 5 mA, 2.6-3.1 V, 120°, -40 to +85 C | [web: JLCPCB] |
| Red | KENTO KT-0603R | C2286 (basic) | -40 to +85 C | [web: JLCPCB page]; temperature [recalled] |
| Amber | Everlight 19-217/Y5C-AM1N2B/3T | C72038 (basic) | | [report: head board BOM, number recalled there] |
| Amber, alternate | KENTO KT-0603Y (yellow 584-594 nm, 2.4 V) | C2287 | -40 to +85 C | [web] |

- **Brightness:** at the 2.5 mA the board runs, the white gives about 180 mcd [est: half of 360 mcd at 5 mA]. That is ample under a diffuser.
- **Height: not confirmed.**
  - The listings give only the 1.6 x 0.8 mm plan [web].
  - KiCad's generic 0603 LED model is 1.10 mm tall [KiCad lib], and 0603 LED drawings usually show 0.6 to 0.8 mm [recalled].
  - **The CAD should allow 1.1 mm** until the KENTO and Everlight drawings are read; it still fits the 2.0 mm top face.
  - If 0.8 mm is truly needed under the ring, read those drawings first.
- **Light-guide material:**
  - Frosted (bead-blasted) or opal **polycarbonate** is the safer material for gas use. PC keeps its shape to about 125 to 140 C [recalled].
  - Clear **acrylic** (the ruling 7.9 choice) softens near 100 C [recalled]. Keep it for induction-only units.
  - Both can be machined by JLCCNC [report: R1].

### 3.7 ESP32-C3 module

| Version | LCSC | Stock seen | Temperature | Source |
|---|---|---|---|---|
| **ESP32-C3-MINI-1-H4X** (first choice) | **C41349510** | 1,619 and 1,061 (two snapshots); Future 0, Mouser 3 | -40 to +105 C (seen for H4; H4X UNCONFIRMED) | [web: lcsc.com, jlcpcb.com] |
| **ESP32-C3-MINI-1-H4** (equal) | **C2934569** | 606 and 1,320; reel of 650 | -40 to +105 C | [web: lcsc.com] |
| ESP32-C3-MINI-1-N4 | C2838502 [recalled] | not seen | -40 to +85 C [recalled] | UNCONFIRMED |
| ESP32-C3-MINI-1U-H4 (u.FL antenna socket) | C3013922 | not seen | | [web: jlcpcb.com] |
| ESP32-C3-WROOM-02-N4 (alternate) | C2934560 | | -40 to +85 C | [report: head board] |

- **Size:** MINI-1 13.2 x 16.6 mm [web: LCSC] x 2.4 mm tall [recalled]: on the underside, in a D-space (17.8 mm deep [report: R7]). WROOM-02: 18.0 x 20.0 x 3.2 mm [KiCad lib model].
- **Footprint:**
  - The MINI-1 is **not in KiCad 9.0.7** [report: TOOLING]. Get it with `easyeda2kicad --full --lcsc_id=C41349510` or from Espressif's own KiCad library [recalled], on a machine with web access.
  - Check every pad against Espressif's recommended land pattern. The pads sit under the module (an LGA).
  - KiCad's ESP32-C6-MINI-1 has the same 13.2 x 16.6 outline but 61 pads [KiCad lib]: **do not reuse it**.
- **Antenna keep-out:**
  - KiCad's sister footprint (ESP32-C6-MINI-1) draws its keep-out 15 mm beyond the antenna end and 15 mm to each side of the module [KiCad lib: courtyard 43.2 x 31.85 mm]. That follows Espressif's guide [recalled].
  - On a 72 mm round board this cannot be kept in full. Put the antenna end at the board's edge, with no copper on any layer under it [report: head board DESIGN.md 3.1].
  - **The aluminium top cap over the board will cut the radio's range.** The radio is off by default [report: head board]. If the optional Bluetooth log is wanted, the MINI-1U with a small outside antenna is the way.
- **Heat:** the 105 C version is what brief 10.5 item 9 asks for.

### 3.8 Accelerometer for balancing the fan wheel

**First choice: ST LIS2DH12TR, LCSC C110926.**
- Package: LGA-12, 2.0 x 2.0 x 1.0 mm [web: ST]. KiCad `Package_LGA:LGA-12_2x2mm_P0.5mm`, with a model.
- Output data rate: 1 Hz to 5.3 kHz (5.376 kHz in its 8-bit low-power mode) [web: ST and ST forum].
- In normal mode the top rate is 1.344 kHz [recalled]. This matches DigiKey's bandwidth of "0.5 Hz ~ 672 Hz", which is half of 1.344 kHz [web: DigiKey 4899838].
- I²C address 0x18 or 0x19 [recalled]. Temperature -40 to +85 C [recalled].

**For a wheel at up to 150 Hz** (9,000 rpm) [est]:
- 1.344 kHz gives about 9 samples per turn.
- At that rate the six data bytes keep a 100 kHz I²C bus about **73 % busy** (1,344 x 6 x 9 bits) [est].
- **So:** run the bus at 400 kHz on the merged board (no cable now; the 100 kHz rule came from the long 12-way cable [report: head board 3.7]). Or sample at 400 Hz, which uses about 22 % of a 100 kHz bus. The firmware then extracts the once-per-turn signal against the speed pulses.
- Read the 32-sample buffer in bursts.

**Alternate: ST LIS3DHTR** (LGA-16, 3 x 3 x 1 mm), same register family and rates [recalled]. LCSC C15134 [recalled]: UNCONFIRMED.

**105 C:** none found at LCSC. The Kionix KX132-1211 (105 C, 25.6 kHz, 2 x 2 x 0.9 mm) is end-of-life [web: ROHM]. The accelerometer stays an 85 C part.

### 3.9 Extra temperature inputs (4 to 6 probes of 100 k)

**First choice: two TI ADS1115IDGSR, LCSC C37593 (extended).**
- Rating: -40 to +125 C [web: JLCPCB]. Stock about 39,000 [web: flux.ai snapshot].
- Package: VSSOP-10 (3 x 3 mm, 4.9 mm over the leads, 1.1 mm tall [recalled]). KiCad `Package_SO:MSOP-10_3x3mm_P0.5mm`.
- Each has four inputs, so two give eight: up to six probes plus the 3.3 V reference (read ratiometrically, as the power board did [report: power board 3.13]).
- Addresses 0x48 to 0x4B by the ADDR pin [recalled]. Use 0x49 and 0x4A if the LM75B stays at 0x48.
- The bus then holds 0x01 (MCF8316A), 0x18/0x19 (LIS2DH12), 0x40 (INA219), 0x48 (LM75B), 0x49 and 0x4A, and 0x58 (AW9523B) [report: power and head boards]: **no clash**.

**Alternates:**
- ADS1015IDGSR, 12 bit, the same pins [recalled]; its LCSC number was not seen.
- A 74HC4051 eight-way analogue switch into one ESP32 analogue pin [recalled]. It needs three spare GPIOs, which the controller does not have today [report: head board 3.1].

### 3.10 Power parts by height, and the ICs checked again

**Step-up inductor for the TPS61088 (2.2 to 4.7 µH, saturation 6 A or more).**

| Choice | Part | LCSC | L x W x H (mm) | Rating | Source |
|---|---|---|---|---|---|
| **First (3.1 mm or less)** | Sunlord MWSA0603S-3R3MT | **C408446** | 7.0 x 6.6 x **2.8** (the power board note said 3.0) | 3.3 µH, Isat 9.5 A, DCR 22 mΩ max, -55 to +125 C including self-heating | size [KiCad lib, from Sunlord's catalogue]; ratings [report: power board 3.2, web DigiKey] |
| Alternate | Sunlord MWSA0603S-2R2MT | not seen | 7.0 x 6.6 x 2.8 | 2.2 µH, Isat 10.0 A, 9.5 A heat rating, DCR 15 mΩ | [web: Sunlord table copy, DigiKey 14121804] |
| **About 4.5 mm** | Sunlord MWSA0604S-3R3MT (or -2R2MT) | not seen | 7.0 x 6.6 x **3.8** | not seen | [KiCad lib]. The MWSA0605S is 4.8 mm, over 4.5 |
| Hotter rating | Coilcraft XAL6030-332 or -222 | not at LCSC | 6.56 x 6.76 x 3.1 | Isat well above 6 A, rated to 165 C [recalled] | [KiCad lib]; JLCPCB parts sourcing |

All the inductors in this table are taller than 2.0 mm, so the step-up inductor goes **underneath**, even though the brief wants the heat parts on top. Its loss is small at the lower motor power [est]. The converter IC (1.0 mm) stays on top, coupled to the cap.

**3.3 V buck-boost, about 1.5 A, 1.2 mm or less.**
- **First: TI TPS63802DLAR, LCSC C2845237** (8,700 on one page) [web].
  - VSON-HR 10, 2 x 3 mm [web], 1.0 mm max tall [recalled]. 2 A class [web: DigiKey title].
  - It uses a 0.47 µH inductor [recalled], for example Murata DFE252012F-R47M (2.5 x 2.0 x 1.2 mm) [recalled].
  - Not in KiCad: use easyeda2kicad C2845237 or TI's land pattern.
- Alternate: the head board's TPS63001DRCR (C28060) with a 2.2 µH 1.2 mm inductor. Its 0.8 to 1.2 A and 85 C rating fall short of the wish [report: head board 3.6].
- 1.2 mm 2.2 µH inductors:
  - **Murata DFE252012F-2R2M#P2**: Isat 3.3 A, rated 2.3 A, 82 mΩ, 2.5 x 2.0 x 1.2 mm [web: Farnell];
  - **TDK TFM252012ALMA2R2MTAA**: 2.6 A, Isat 2.8 A, 84 mΩ max, 1.20 mm max [web: DigiKey].
  - No LCSC listing was seen for either: search the part number, else JLCPCB's parts sourcing. KiCad `L_1008_2520Metric` (model 1.20 mm) fits the size; check the maker's land pattern.

**Ceramic capacitors 1.8 mm or less.**

| Value | Part | LCSC | Height | Rating | Source |
|---|---|---|---|---|---|
| 22 µF 25 V | Samsung CL31A226KAHNNNE, 1206 X5R | **C12891** | **1.80 mm max** | 85 C (X5R) | [web: lcsc.com, DigiKey] |
| 22 µF 25 V, 105 C | Samsung CL31X226KAHN3NE, 1206 X6S | not seen | about 1.6 ± 0.2 [recalled] | 105 C (X6S) [recalled] | [web: Future] |
| 10 µF 25 V | Samsung CL31B106KAHNNNE, 1206 X7R | **C14860** | 1.6 nominal, 1.8 max [recalled] | 125 C | [report: power board] |
| 10 µF 25 V, low | Samsung CL21A106KAYNNNE, 0805 X5R (basic) | C15850 | 1.25 nominal [recalled] | 85 C | [report: head board BOM] |
| 22 µF 25 V, low | Samsung CL21A226MAQNNNE, 0805 X5R (basic) | C45783 | 1.25 nominal [recalled] | 85 C | [report: head board BOM] |

For the **1.6 mm top-face wish**, use 0805 parts on top, or move the 1206 parts underneath.

**The ICs carried over: listed, with package heights.**

| IC | LCSC | Package | Height (max) | Temperature | Source |
|---|---|---|---|---|---|
| TPS61088RHLR (step-up) | C87357 (about 14,600); automotive -Q1 C1850341 (about 10) | VQFN-20 RHL 3.5 x 4.5 | 1.0 [recalled] | TJ 125 C (-Q1: 150 C) | [report: power board 3.2] |
| TPS259621DDAR (eFuse) | C2155774 (220-697); latch-off twin C2155773 | HSOIC-8 DDA 4.9 x 3.9 | **1.7** [recalled] | TJ -40 to +125 C | [report: power board 3.3] |
| INA219AIDCNR | C87469 | SOT-23-8 | 1.45 [recalled] | -40 to +125 C | [report] |
| MCF8316A1VRGFR (motor driver) | C3681167 (about 1,021) | VQFN-40 RGF 7 x 5 | 1.0 [recalled] | TA -40 to +125 C, TJ 150 C | [report: R3, power board 3.7] |
| BQ24075RGTR (charger) | C15464 | VQFN-16 RGT 3 x 3 | 1.0 [recalled] | 85 C ambient | [report: P03 via head board] |
| TPS63001DRCR / TPS63802DLAR | C28060 / **C2845237** | VSON-10 3 x 3 / VSON-HR 10 2 x 3 | 1.0 [recalled] | 85 C / TJ 125 C [recalled] | [report]; [web] |
| AW9523BTQR (LED driver) | **C148077** (19,715) | TQFN-24 4 x 4 | 0.75 [recalled] | 85 C | [web: lcsc.com] |

- The motor driver's supply is now 6 to 9 V [report: brief 10.2]. That is inside the MCF8316A's 4.5 to 35 V [report: power board] and the TPS61088's output range [report].
- Every IC is 1.7 mm or less tall (recalled package heights), so all fit the top face. Only the eFuse (1.7 mm, recalled) is over the 1.6 mm wish; it makes little heat and can go underneath.

### 3.11 The Hall board's connector, and the fire thermostat

**Hall board.** The first choice is the **4-pole JST SH (SM04B-SRSS-TB, C160404) at both ends**, with a ready-made STEMMA QT / Qwiic cable (3.3).
- The 3-pole SH (C160403) was out of stock.
- Pin map at both ends: **1 GND, 2 +3.3 V, 3 OUT, 4 spare**.
- The Hall board M-E03 is 12 mm wide [report: hall_board/DESIGN.md]; the SH 4-pole's courtyard is 7.8 x 6.56 mm [KiCad lib], so it fits where the PH 3-pole sits now. That board is not this job's, so this goes to the lead.
- The Hall board sits in the drum, where any 85 C connector is over its rating on gas [report: hall_board/DESIGN.md]. The PicoBlade (105 C) is the better part there, if JLCPCB can source it.

**Fire thermostat: KSD9700, 150 C, normally closed, automatic reset.**

| Item | Value | Source |
|---|---|---|
| Action | opens at 150 ± 5 C; resets at about 105 C | [report: R2 5.3] |
| Body, plastic | 20 x 8.0 x 4.2 mm (Rui Chi sheet); R2 had 20 x 7 x 3.5 | [web: Shenzhen Rui Chi data sheet via chipdip]; [report: R2] |
| Body, metal can | 20 x 7.4 x 3.6 mm (Rui Chi); R2 had about 20 x 10 x 4 | same |
| **CAD envelope** | **20.5 x 10.0 x 4.2 mm** plus the lead exit | [est: largest of the spread] |
| Rating | 5 A at 250 V AC; DC rating UNCONFIRMED | [report: R2] |
| Leads | "high-temperature lead wire", length customisable. Listings show **70 mm** | [web: Rui Chi; Lowes and Newegg listings] |
| Lead gauge | **not found** | UNCONFIRMED |
| Where to buy | marketplace; buy where the temperature is printed on the part, and test each one on a hot plate (five at 150 C, two each at 140 and 160 C) | [report: R2 5.3] |

**How its bare leads meet item 1.**
- Strip 8 mm, press the WAGO button, push the lead in, release, tug to check.
- Two conditions:
  - the leads must be 24 to 18 AWG. Measure them when the parts arrive; a lead thinner than 24 AWG (0.2 mm²) needs the solder-pad fall-back;
  - **the brief wants 100 mm or more** of lead between the hot motor hat and the board [report: brief 10.3]. The usual 70 mm leads are too short, so ask the seller for 150 mm leads (Rui Chi lists custom leads [web]).

---

## 4. The tallest part on each face

| Face | Tallest part | Height | Condition |
|---|---|---|---|
| **Top** (limit 2.0, wish 1.6) | TS-1187A user button | **1.5 mm** [web: LCSC] | if the 1206 capacitors (1.8 max) and the eFuse (1.7 max, recalled) go underneath. The LEDs are allowed 1.1 mm until their drawings are read |
| **Underside** (limit about 9) | JST S4B-XH-SM4-TB probe socket | **about 6.1 to 7.0 mm** [est]: UNCONFIRMED | without it, the JST PH battery socket at **5.5 mm** [web: JLCPCB] |

The other underside heights:
- WAGO terminals 4.5 [web: WAGO];
- USB-C 3.31 [KiCad lib];
- step-up inductor 2.8 to 3.0 [KiCad lib / report];
- JST SH 2.96 [KiCad lib];
- ESP32-C3-MINI-1 2.4 [recalled].

Every part is inside its face's limit.

---

## 5. What the founder buys separately (JLCPCB does not fit these)

| What | How many | Where | Note |
|---|---|---|---|
| Ready-made JST SH 4-pin cable (STEMMA QT / Qwiic), length to suit the CAD (50 to 300 mm) | 2 per lid plus 1 spare | Adafruit 4399 (50 mm) https://www.adafruit.com/product/4399 ; Adafruit 5384 (300 mm) https://www.adafruit.com/products/5384 ; Pimoroni 50 / 200 / 500 mm https://shop.pimoroni.com/products/jst-sh-cable-qwiic-stemma-qt-compatible | Meter pin 1 to pin 1 before use [report: R2 5.5 practice] |
| 100 k B3950 glass-bead probes, PTFE, 1 m, 2-pin XH2.54 plug | 4 to 6 plus spares (two 5-packs) | Newegg https://www.newegg.com/p/14S-00VA-00146 ; Fruugo 5-pack https://www.fruugo.ca/5pcs-ntc-3950-100k-temperature-sensor-with-1m-cable-for-3d-printer/p-414426966 | [report: R2 5.1]. Check that the plug is a true JST-XH housing |
| JST XHP-4 housings (XHP-3 if 3-pole sockets are used) | 10 | DigiKey, Mouser or LCSC: search "XHP-4" | For re-housing two probes per socket. A sewing pin lifts each contact's latch |
| KSD9700, 150 C, normally closed, **with 150 mm leads** | 5 at 150 C, 2 each at 140 and 160 C | marketplace, as R2 5.3 | Leads must be 24 to 18 AWG for the WAGO terminal |
| Flat battery pack USE-104060-3K-PCBJST | 1 plus 1 spare | Zoro https://www.zoro.com/us-electronics-3000-mah-li-po-battery-use-104060-3k-pcbjst/i/G322842637/ | [report: R7]. Meter the polarity |
| Only if the PicoBlade option is chosen: Molex 15134 ready-made PicoBlade cable | 2 | DigiKey or Mouser | [recalled] |

The motor's leads and the thermostat's leads need no cable: they go straight into the WAGO terminals.

---

## 6. Issues for the lead

1. **USB-C below the heat floor.** The head board's HRO TYPE-C-31-M-12 is rated -30 to +80 C [web: JLCPCB]. Change to GCT USB4105-GF-A, which has a KiCad footprint and 3D model; LCSC stock showed 0, so JLCPCB would source it. Or waive the 85 C floor for an unpowered socket.
2. **No 2-pole JST XH side-entry SMD socket exists**, and through-hole XH pins stand 2.4 mm above the top face of a 1.0 mm board. The probe sockets therefore become 4-pole XH sockets with re-housed contacts, unless probes with PH plugs are found. The same pin-length rule applies to every through-hole part on the new board: **pins longer than about 3.0 mm below the part do not fit**.
3. **The WAGO 2060 2-pole part has only 150 in stock at LCSC.** Use the 3-pole part (6,957) in both places.
4. **26 AWG is below the WAGO 2060's range.** Add "leads 24 AWG or heavier" to R6's motor requirements, and "lead gauge 24 to 18 AWG, length 150 mm" to the thermostat order.
5. **The step-up inductor cannot be on the top face.** It is 2.8 mm or more; no shielded inductor rated 6 A or more of 2.0 mm or less was found. It goes underneath; its loss is small. A lower one would need the TPS61088's current limit set lower.
6. **The I²C bus can run at 400 kHz now that there is no cable.** At 100 kHz, the accelerometer at 1.344 kHz would take about 73 % of the bus. Confirm the MCF8316A's I²C speed limit before raising it [recalled 400 kHz: UNCONFIRMED].
7. **The aluminium top cap shields the ESP32's antenna.** Fine with the radio off; for the optional Bluetooth log, use the MINI-1U with an outside antenna.
8. **The light ring in acrylic softens near 100 C** [recalled]. Frosted polycarbonate is the gas-safe choice.
9. **85 C parts remain:** the LIS2DH12, BQ24075, TPS63001 (if kept), AW9523B, every JST connector, the TS-1187A and the X5R capacitors. No 105 C accelerometer or charger was found at LCSC. The TPS63802 (TJ 125 C, recalled) replaces the TPS63001 as the better part.
10. **The Hall board's connector** should change to the 4-pole SH (or PicoBlade) to match, which is a Hall-board job. Any 85 C connector in the drum is over its rating on gas [report: hall_board].
11. **Footprints to fetch on a machine with web access** (easyeda2kicad cannot reach EasyEDA from here [report: TOOLING]):
    - ESP32-C3-MINI-1 (C41349510 / C2934569);
    - WAGO 2060 (C2765055 / C2765056);
    - TPS63802 (C2845237);
    - the S4B-XH-SM4-TB 3D model;
    - the KENTO and Everlight LED heights.

---

## 7. Not confirmed: the founder's check list

Each line says what to open or measure.

1. WAGO 2060: the -60 to +105 C range, the largest insulation diameter, whether solder-dipped ends are allowed, and the 3-pole width (11.9 mm, est.). Read WAGO's data sheet for 2060-453/998-404.
2. LCSC stock and JLC class (basic or extended) of every part, on the order day (snapshots only here).
3. JST S2B-PH-SM4-TB height: JLCPCB says 5.5 mm. Confirm on JST's PH drawing; the CAD should use 5.5.
4. JST S4B-XH-SM4-TB height (est. 6.1 to 7.0 mm) and footprint. Read JST's XH drawing. Also confirm that the probes' plug is a true JST-XH housing whose contacts move into an XHP-4.
5. JST SH height 2.96 mm and GH height 4.25 mm (KiCad models): confirm on JST's drawings. Also which part C189895 is.
6. GCT USB4105-GF-A: temperature range (recalled -25 to +85 C) and LCSC stock. HRO TYPE-C-31-M-12 height (3.16 to 3.26 mm).
7. TS-1187A-B-A-B travel; Alps SKQGADE010's life and an LCSC source.
8. LED heights (KENTO KT-0603W, KT-0603R, KT-0603Y; Everlight 19-217/Y5C), and that C72038 is the amber Everlight part.
9. ESP32-C3-MINI-1 height (2.4 mm recalled); the H4X's temperature rating; the N4's LCSC number (C2838502 recalled); Espressif's antenna keep-out for the MINI-1.
10. LIS2DH12 ODR table (1.344 kHz normal mode) and temperature range; LIS3DH LCSC number (C15134 recalled); the MCF8316A's I²C speed.
11. ADS1115 addresses; ADS1015 and 74HC4051 LCSC numbers.
12. Sunlord MWSA0603S height (2.8 mm in KiCad vs 3.0 mm in the power-board note); the MWSA0604S ratings; LCSC numbers for MWSA0603S-2R2MT, MWSA0604S, DFE252012F and TFM252012.
13. TPS63802's inductor value (0.47 µH recalled) and package height; every IC package height in section 3.10 (recalled from TI's package outlines).
14. Capacitor heights: CL31B106KAHNNNE, CL21A106KAYNNNE, CL21A226MAQNNNE, CL31X226KAHN3NE.
15. KSD9700 150 C: lead gauge, a long-lead source, DC rating.
16. Molex PicoBlade: LCSC source and the 15134 cable assemblies.
17. Adafruit 4210 and 4401 lengths (100 and 200 mm recalled) and that SH 4-pin cables are wired pin 1 to pin 1.
18. Polycarbonate and acrylic softening temperatures for the light ring.

---

## 8. Sources

The full search log, with what each result said, is in `R8_search_log.txt`. The main pages:

- WAGO 2060:
  - [WAGO 2060-452/998-404 product page](https://www.wago.com/us/pcb-interconnect/smd-pcb-terminal-block/p/2060-452_998-404)
  - [WAGO data sheet (Octopart copy)](https://datasheet.octopart.com/2060-452-998-404-WAGO-datasheet-140898746.pdf)
  - [LCSC C2765055](https://lcsc.com/product-detail/Spring-Clamp-System-Terminal-Block_WAGO-2060-452-998-404_C2765055.html)
  - [LCSC C2765056](https://lcsc.com/product-detail/Spring-Clamp-System-Terminal-Block_WAGO-2060-453-998-404_C2765056.html)
  - [JLCPCB C2765055](https://jlcpcb.com/partdetail/Wago-2060_452_998404/C2765055)
- WAGO 2059:
  - [WAGO 2059-302/998-403](https://www.wago.com/global/pcb-terminal-blocks-and-pluggable-connectors/smd-pcb-terminal-block-in-tape-and-reel-packaging/p/2059-302_998-403)
  - [Farnell 2452831](https://uk.farnell.com/wago/2059-302-998-403/terminal-block-wire-to-brd-2pos/dp/2452831)
- DORABO clone:
  - [LCSC C7435485 data sheet](https://lcsc.com/datasheet/lcsc_datasheet_2410181056_DORABO-DB2062-4-0-2P-WT_C7435485.pdf)
  - [LCSC C7435486 data sheet](https://lcsc.com/datasheet/lcsc_datasheet_2410181056_DORABO-DB2062-4-0-3P-WT_C7435486.pdf)
- JST PH: [JLCPCB C295747](https://jlcpcb.com/partdetail/JST-S2B_PH_SM4_TB_LF_SN/C295747)
- JST SH:
  - [LCSC C160402](https://www.lcsc.com/product-detail/C160402.html)
  - [LCSC C160404](https://www.lcsc.com/product-detail/C160404.html)
  - [JLCPCB C160405](https://jlcpcb.com/partdetail/SM06B-SRSS-TB(LF)(SN)/C160405)
  - [RS JST pre-crimped SH leads](https://uk.rs-online.com/web/p/products/3116653)
- JST GH:
  - [JST GH data sheet (Mouser copy)](https://www.mouser.com/datasheet/2/564/eGH-3476810.pdf)
  - [SparkFun GH cable](https://www.sparkfun.com/products/17239)
  - [Adafruit GH 6-pin cable](https://thepihut.com/collections/adafruit-cables/products/jst-gh-1-25mm-pitch-6-pin-cable-100mm-long)
  - [Origin Hobbies GH 4-pin cable](https://originhobbies.com/shop/radio-control/gyro/radiomaster-nexus/jst-gh-to-jst-gh-1-25mm-pitch-4-pin-cable-150mm/)
- JST XH:
  - [JST XH data sheet (MIT copy)](https://pcb.mit.edu/labs/lab_01_KiCAD/eXH.pdf)
  - [LCSC C161861](https://lcsc.com/product-detail/Wire-To-Board-Connector_JST-S4B-XH-SM4-TB-LF-SN_C161861.html)
- Molex PicoBlade: [Molex data sheet 987651-3691](https://www.content.molex.com/dxdam/5c/5c20cf0c-dc16-4dca-8b42-a3ce2f6e0bce/987651-3691.pdf)
- Ready-made SH cables:
  - [Adafruit 4399](https://www.adafruit.com/product/4399)
  - [Adafruit 5384](https://www.adafruit.com/products/5384)
  - [Pimoroni](https://shop.pimoroni.com/products/jst-sh-cable-qwiic-stemma-qt-compatible)
- USB-C:
  - [JLCPCB C165948](https://jlcpcb.com/partdetail/C165948)
  - [LCSC C3020560](https://www.lcsc.com/product-detail/C3020560.html)
  - [DigiKey USB4105-GF-A](https://www.digikey.com/en/products/detail/gct/USB4105-GF-A/11198441)
  - [JLCPCB C2765186](https://jlcpcb.com/partdetail/C2765186)
- Buttons:
  - [JLCPCB C318884](https://jlcpcb.com/partdetail/C318884)
  - [Jameco SKQGADE010](https://www.jameco.com/z/SKQGADE010-Alps-Alpine-Low-Profile-Tactile-Switch-SPST-NO-5-2mm-Square-Surface-Mount-260gf_2345359.html)
  - [JLCPCB C202424](https://jlcpcb.com/partdetail/ALPSALPINE-SKQGAFE010/C202424)
- LEDs:
  - [JLCPCB C2290](https://jlcpcb.com/partdetail/C2290)
  - [LCSC C2287](https://www.lcsc.com/product-detail/C2287.html)
- ESP32:
  - [LCSC C41349510](https://www.lcsc.com/product-detail/C41349510.html)
  - [JLCPCB C2934569](https://jlcpcb.com/partdetail/C2934569)
  - [JLCPCB C3013922](https://jlcpcb.com/jp/partdetail/3522392-ESP32_C3_MINI_1UH4/C3013922)
- Accelerometer:
  - [ST LIS2DH12](https://www.st.com/en/mems-and-sensors/lis2dh12.html)
  - [LCSC C110926](https://www.lcsc.com/product-detail/Motion-Sensors-Accelerometers_STMicroelectronics_LIS2DH12TR_STMicroelectronics-LIS2DH12TR_C110926.html)
  - [DigiKey LIS2DH12TR](https://www.digikey.com/en/products/detail/stmicroelectronics/LIS2DH12TR/4899838)
  - [ROHM KX132-1211](https://www.rohm.com/products/sensors-mems/accelerometer-ics/kx132-1211-product)
- ADC: [JLCPCB C37593](https://jlcpcb.com/partdetail/C37593)
- Inductors:
  - [DigiKey MWSA0603S-2R2MT](https://punchouttest.digikey.com.mx/en/products/detail/shenzhen-sunlord-electronics-co-ltd/MWSA0603S-2R2MT/14121804)
  - [Farnell DFE252012F-2R2M](https://uk.farnell.com/murata/dfe252012f-2r2m-p2/inductor-2-2uh-2-3a-20-wirewound/dp/2871456)
  - [DigiKey TFM252012ALMA2R2MTAA](https://www.digikey.com/en/products/detail/tdk-corporation/TFM252012ALMA2R2MTAA/7795251)
- Capacitors:
  - [LCSC C12891](https://www.lcsc.com/product-detail/C12891.html)
  - [DigiKey CL31A226KAHNNNE](https://www.digikey.ca/en/products/detail/samsung-electro-mechanics/CL31A226KAHNNNE/3888705)
- ICs:
  - [LCSC TPS63802DLAR C2845237](https://lcsc.com/product-detail/C2845237.html)
  - [LCSC AW9523BTQR C148077](https://lcsc.com/product-detail/Interface-ICs_AW9523BTQR_C148077.html)
- Thermostat: [Rui Chi KSD9700 data sheet (chipdip copy)](https://static.chipdip.ru/lib/634/DOC009634768.pdf)
- KiCad 9.0.7 library on this machine (`/opt/kicad9-root/usr/share/kicad/`): footprints and STEP models of JST SH, GH, PH and XH, Molex PicoBlade 53261, GCT USB4105, Alps SKQG, Sunlord MWSA, Coilcraft XAL, LGA-12, ESP32-C3-WROOM-02 and ESP32-C6-MINI-1. Bounding boxes were measured with CadQuery 2.8.
- Earlier project reports:
  - `proto/PROTO_BRIEF.md` section 10;
  - `proto/pcb/TOOLING.md`;
  - `proto/pcb/head_board/DESIGN.md` and its BOM;
  - `proto/pcb/power_board/DESIGN.md` and `make_schematic.py`;
  - `proto/pcb/hall_board/DESIGN.md`;
  - `proto/research/R1_jlc_processes.md` section 4, `R2_bought_parts.md` section 5, `R3_fan_motor_driver.md`, `R6_search_log.txt`, `R7_flat_battery.md`.
