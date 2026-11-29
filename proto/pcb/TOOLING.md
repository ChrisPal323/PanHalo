# PanHalo P1 board tool chain (TOOLING)

Revision 1, 24 November 2026. This file is kept current after each step of the work, so that a
restart of the machine loses nothing. The progress log (section 12) says what was done when.

## 1. In plain words

**What this machine can do now.** It can design circuit boards from scripts and check them, then
write the files JLCPCB needs to make and assemble them. The tools are:
- KiCad 9.0.8, the current KiCad release line, with its command-line tool and its Python module;
- KiCad's symbol, footprint and 3D-model libraries;
- Freerouting 2.5.0, which routes the tracks automatically;
- a set of PanHalo scripts that check every output before anything is ordered.

**How it was proven.** A small test board has gone all the way through:
- the parts: a USB-C socket, a 3.3 V regulator, an LED, a push button, a JST XH and a JST PH
  connector, and two mounting holes;
- the schematic check (ERC) found nothing;
- the board was laid out and routed automatically, and the board check (DRC) against JLCPCB's
  rules found nothing;
- the Gerbers, drill files, parts list (BOM) and placement file (CPL) were written in JLCPCB's
  formats;
- a STEP file of the board with its parts was written, and CadQuery imports it.

A second program re-read the Gerbers and drill files and found them equal to the board. The whole
test runs from nothing in under a minute (`_flow_test/run_flow.sh`).

**The checks were tested too.** 13 deliberately broken copies of the test board were made, and each
check caught its fault. Two of those tests found traps in KiCad, now guarded against:
- **A broken or missing rules file is ignored without a word.** KiCad's command-line board check
  then runs without the JLCPCB rules: it says nothing and reports success. The release script now
  proves the rules are in force before it trusts the board check.
- **The board check does not compare part numbers.** KiCad checks that the board matches the
  schematic, but it ignores the LCSC part numbers. The release script compares them itself.

**What could not be proven here** (no web access, section 10):
- JLCPCB's current rule values are from memory, so the rules used are looser than the remembered
  limits;
- the LCSC part numbers, stock and prices;
- whether JLCPCB's upload accepts the files as they are;
- the rotation JLCPCB's machines need for each part;
- the KiCad window itself (there is no display here).

The founder (or whoever orders) must open each part number on jlcpcb.com/parts, and check every
part's position and rotation in JLCPCB's online placement preview before paying. The release
checklist (section 9) says exactly what to look at.

**Parts for P1.** KiCad's libraries already hold most of what P1 needs (section 8): the
ESP32-C3-WROOM-02 module (but not the smaller ESP32-C3-MINI-1), the BQ24075 charger, buck-boost
and boost converters, DW01A protection, JST, screw-terminal headers, switches and LEDs.

About half of KiCad's footprints name a 3D model that is not installed. Every such part needs a
model before the board's STEP is complete, and the release script refuses to pass without one.

## 2. What is installed (checked 24 November 2026)

| Piece | Version | Where | Source |
|---|---|---|---|
| Host system | Ubuntu 24.04.5 LTS | - | - |
| KiCad's system ("chroot") | Ubuntu 26.04 LTS "resolute", minimal | /opt/kicad9-root | archive.ubuntu.com (debootstrap) |
| KiCad: eeschema, pcbnew, kicad-cli, pcbnew Python module | 9.0.8+dfsg-1 | chroot | Ubuntu 26.04 archive |
| KiCad symbol library | 9.0.7-1 (22,583 symbols) | chroot /usr/share/kicad/symbols | Ubuntu 26.04 archive |
| KiCad footprint library | 9.0.7-1 (15,415 footprints) | chroot /usr/share/kicad/footprints | Ubuntu 26.04 archive |
| KiCad 3D models | 9.0.7-1 (7,200 STEP, 4.6 GB) | chroot /usr/share/kicad/3dmodels | Ubuntu 26.04 archive |
| KiCad templates | 9.0.0-1 | chroot /usr/share/kicad/template | Ubuntu 26.04 archive |
| Java for Freerouting | OpenJDK 25.0.5.1, headless | chroot | Ubuntu 26.04 archive |
| Freerouting (autorouter) | 2.5.0 | chroot /opt/freerouting | Maven Central, checked against Maven's SHA-1 |
| KiKit (panels, fabrication helpers) | 1.8.1 | chroot venv /opt/kicad-venv | PyPI |
| gerbonara (reads Gerbers without KiCad, for the checks) | 1.5.0 | chroot venv | PyPI |
| easyeda2kicad (LCSC part to KiCad symbol, footprint, 3D) | 0.8.0 | chroot venv | PyPI; installs and runs, but fetching a part needs EasyEDA's servers, which this workspace may not reach (not tried) |
| gerbv (draws Gerbers as pictures) | Ubuntu 26.04 package | chroot | Ubuntu 26.04 archive |
| CadQuery (STEP import check) | 2.8.0 | host Python 3.13 | already on the host; the install script adds it if missing |

**Why a chroot.** Ubuntu 24.04 offers only KiCad 7.0.11, whose command-line tool cannot run ERC, DRC
or BOM export. KiCad 9 needs a newer C library (glibc 2.43) than this host has. So KiCad 9 runs in its
own small Ubuntu 26.04 system folder that shares /home/user and /tmp with the host. Paths are the
same inside and outside.

**Host commands** (installed in /usr/local/bin from `tools/bin/`):
- `kicad-cli ...`: KiCad 9's command-line tool.
- `kpython script.py`: Python 3.14 inside the chroot, with `pcbnew`, KiKit, gerbonara and
  easyeda2kicad importable.
- `freerouting -de board.dsn -do board.ses -mp 40`: the autorouter. It runs headless, with telemetry,
  analytics and its network API switched off, and with no proxy passed in, so it cannot reach the
  internet.
- `k9root <cmd>`: any command inside the chroot. It mounts /proc, /sys, /dev, /home/user and /tmp.
  `k9root --umount` removes those mounts.

**Warning: never delete /opt/kicad9-root without running `k9root --umount` first** and checking
that `grep kicad9-root /proc/mounts` prints nothing. Otherwise the delete would go through the bind
mounts into /home/user.

**What does not work here:** the KiCad window (no display) and the ray-traced 3D render
(`kicad-cli pcb render`). The render is not needed, and it was running when the second
interruption happened. Use the STEP file and the 2D plots instead.

## 3. Rebuilding after a wipe

One script does all of it. Each step checks whether it is already done, so it is safe to re-run:

    sudo bash /home/user/panhalo/proto/pcb/tools/install_toolchain.sh
    bash /home/user/panhalo/proto/pcb/_flow_test/run_flow.sh        # proves the flow (about 1 min)

It needs only the Ubuntu archive, PyPI and Maven Central. Its steps:
1. install debootstrap on the host;
2. build an Ubuntu 26.04 chroot;
3. apt-get install KiCad 9 with its libraries, Java and gerbv;
4. set up the global library tables;
5. download the Freerouting jar from Maven Central and check its SHA-1;
6. write Freerouting settings with telemetry off;
7. make a Python venv with KiKit, gerbonara and easyeda2kicad;
8. install CadQuery on the host if it is missing;
9. run a smoke test of every tool.

The first build took most of an earlier session (estimate: 20 to 40 minutes, mostly the 4.6 GB of
3D models). A re-run on a complete install takes about 15 seconds (section 12).

## 4. How a board is made here (the flow)

Everything is a script, so a board can be rebuilt and re-checked at any time:

| Step | Command (run in the project folder) | What it does |
|---|---|---|
| 1. Project | `python3 ../tools/jlc/make_project.py . <name> --layers 2` (or 4) | writes `<name>.kicad_pro` with JLC minimums and net classes, `<name>.kicad_dru` (JLC rules), library tables |
| 2. Library | `python3 ../tools/models3d/make_models.py; python3 ../tools/make_lib.py` | project footprints that need a change (today: a 3D model), envelope 3D models |
| 3. Schematic | `kpython make_schematic.py` (uses `tools/kicadgen/kisch.py`) | places symbols from KiCad's libraries, wires every pin, sets the LCSC and other fields |
| 4. ERC | `kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json <name>.kicad_sch` | schematic check |
| 5. Netlist | `kicad-cli sch export netlist --format kicadsexpr -o <name>.net <name>.kicad_sch` | |
| 6. Board | `kpython make_board.py` (uses `tools/kicadgen/kipcb.py`) | loads footprints, places them where the script says, draws the outline, sets the drill/place origin, routes with Freerouting, pours ground |
| 7. Release | `python3 ../tools/jlc/jlc_fab.py <name>.kicad_pro` | ERC, DRC, rules guard and canary, Gerbers, drill, BOM, CPL, STEP, 2D plots, and every check in section 6; `reports/fab_report.md` |

Rules for project folders:
- Each project sits **directly in proto/pcb/** (as `_flow_test/` does). The shared footprints point
  at `${KIPRJMOD}/../lib/3d/`.
- The placement is decided by a person (in the script or in the KiCad window on a machine with a
  display). The autorouter is the only automatic step, and DRC judges its result.
- Power and radio parts of a real board should be routed by hand: short switching loops,
  antenna keep-out. Freerouting is good for the signals.

## 5. JLCPCB design rules (tools/jlc/)

**JLCPCB's limits below are recalled, not read on jlcpcb.com in this workspace.** The values used are
deliberately looser, so a small error in memory does not make a board unbuildable. Check them on
JLCPCB's capabilities page before the first order, and change `jlc_rules.json` and the two `.kicad_dru`
master files, never one project alone. The rules guard warns if a project's copy differs.

| Rule | JLC limit (recalled) | Used, 2 layers | Used, 4 layers |
|---|---|---|---|
| Track width | 0.127 mm (2 layers), 0.09 mm (4+ layers) | 0.15 mm | 0.127 mm |
| Copper gap | 0.127 mm / 0.09 mm | 0.15 mm | 0.127 mm |
| Via drill / pad | 0.3 mm / about 0.5 mm (0.2 mm drill at extra cost on 4+ layers) | 0.3 / 0.6 mm | 0.3 / 0.6 mm |
| Annular ring (via and plated hole) | about 0.13 mm | 0.15 mm | 0.15 mm |
| Plated hole, smallest | 0.2 mm | 0.3 mm | 0.3 mm |
| Plain (non-plated) hole, smallest | 0.5 mm | 0.5 mm | 0.5 mm |
| Plated slot width, smallest | 0.5 mm | 0.5 mm | 0.5 mm |
| Largest drill | 6.3 mm | 6.3 mm | 6.3 mm |
| Hole to hole | 0.5 mm | 0.5 mm | 0.5 mm |
| Hole to copper | about 0.2 mm | 0.25 mm | 0.25 mm |
| Copper to routed edge | 0.2 mm (0.4 mm for V-cut) | 0.3 mm | 0.3 mm |
| Silkscreen text | 1.0 mm high, 0.15 mm stroke | same | same |
| Power-class track (GND, VBUS, +3V3, +5V, +12V, VBAT*, VSYS, VIN*, PACK*) | (a current rule, not JLC's) | at least 0.3 mm | same |
| HighCurrent-class track (BAT_*, VBAT_SW, FAN_12V, SW_*) | (a current rule, not JLC's) | at least 0.8 mm | same |

The class rules exist because Freerouting narrows tracks at small pads. DRC knows only the global
minimum unless it is told. An estimate (IPC-2221, outer layer, 1 oz copper, about 10 K rise): 0.3 mm
carries about 1 A and 0.8 mm about 2.5 A. **The class rule is a floor, not a design:** the real width
of every power path is set in the power-tree check (section 9, B2).

Net classes and default widths (from `jlc_rules.json`):

| Class | Track | Gap | Via |
|---|---|---|---|
| Default | 0.2 mm | 0.2 mm | 0.6 / 0.3 mm |
| Power | 0.5 mm | 0.2 mm | 0.8 / 0.4 mm |
| HighCurrent | 1.0 mm | 0.25 mm | 0.8 / 0.4 mm |
| USB | 0.2 mm, pair gap 0.15 mm | 0.15 mm | 0.6 / 0.3 mm |

Every DRC finding that matters for manufacture is set to "error" in the project, and none is ignored.
The release script fails on DRC warnings too (silkscreen over copper and the like): a warning is
fixed or the rule is changed in the master files with a written reason.

## 6. The files JLCPCB receives, and the checks on them (tools/jlc/jlc_fab.py)

All files share one origin, the **bottom-left corner of the board outline**. That covers the
Gerbers, the drill files, the placement file and the STEP. Coordinates are mm with Y up, so every
number is positive and the files line up however JLCPCB aligns them.

| File (in `<project>/fab/`) | Content and format |
|---|---|
| `<name>_gerbers.zip` | Gerbers with Protel names: .gtl, .gbl (and .g1/.g2 inner layers on 4-layer boards), .gto, .gbo, .gts, .gbs, .gtp, .gbp, .gm1 (outline). Format 4.6 mm, X2 attributes off, netlist attributes off, mask subtracted from silkscreen. Excellon drill files: mm, decimal, absolute, slots in "alternate" mode (G85), plated and plain holes in separate files. These follow JLCPCB's KiCad instructions as remembered (unconfirmed) |
| `<name>_bom_jlc.csv` | `Comment, Designator, Footprint, LCSC Part #`, grouped by value, footprint and LCSC number |
| `<name>_cpl_jlc.csv` | `Designator, Mid X, Mid Y, Layer, Rotation` (mm without units, Layer Top/Bottom) |
| `<name>_bom_full.csv` | every field, for people: MPN, maker, JLC tier, LCSC status, assembly flag |
| `<name>.step` | the board with its parts, board corner at (0, 0), for the CAD |
| `plots/` | board top and bottom (SVG), fabrication layer and schematic (PDF), and gerbv pictures of the Gerbers themselves (PNG) |

Fields each schematic symbol carries:
- **LCSC**: the C-number;
- **MPN** and **Manufacturer**;
- **JLC_Tier**: basic or extended;
- **LCSC_Status**: "unverified ..." until a person has checked it, then "verified YYYY-MM-DD";
- **JLC_Rotation**: degrees added to KiCad's rotation in the CPL;
- **JLC_Offset**: "dx dy" in mm, in the footprint's own frame;
- **JLC_Assemble**: "no" keeps the part out of the JLC order.

Corrections go into these fields and the files are regenerated. The CSV files are never edited by hand.

**Placement centre.** In KiCad's library an SMD footprint's origin is the body centre, and a
through-hole footprint's origin is pin 1. JLCPCB places parts by their centre. So the CPL uses the
origin for SMD parts and the pad-box centre for through-hole parts. Every part where the two differ
by more than 0.5 mm is listed in the report for a check in JLCPCB's placement preview.

**The checks** (each PASS, WARN for a person, or FAIL; any FAIL stops the release):

| Group | Checks |
|---|---|
| Rules | the rules file exists, parses, and equals the master copy; the board-setup minimums are not looser than `jlc_rules.json`; **rules canary**: a copy of the board gets one 0.25 mm Power-class track, and DRC must flag it |
| Schematic | ERC: no errors and no warnings |
| Board | DRC: no findings, every connection routed, board equals schematic; copper layer count; drill/place origin at the outline's corner; every pour filled |
| Gerbers (read back by gerbonara and a separate drill reader, not KiCad) | all layer files present and nothing extra; outline size and origin equal the board file; copper at least 0.3 mm from the edge; thinnest copper line not below the rule; paste openings present if SMD parts are; drill files present; every board hole found in the drill files at the same place, size and plating; drill sizes within the rules; every hole inside the outline; slot widths |
| BOM | every assembled part has an LCSC number; numbers not yet verified (WARN); BOM and board hold the same parts; the LCSC number is the same in schematic and board; basic vs extended count (INFO) |
| CPL | the same parts as the JLC BOM; every placement inside the outline; one side only (unless allowed); through-hole parts in the order (WARN); parts whose origin is not their centre (WARN); every part with a polarity or pin 1 listed for the orientation check (WARN) |
| STEP | every assembled part has a 3D model file; export without missing-model messages; it imports into CadQuery; enough solids; box covers the board; board body thickness; board corner at (0, 0); every part's model sits over its placement position |

## 7. The flow test (proto/pcb/_flow_test)

**Board:** 46 x 30 mm, 2 layers, 1.6 mm FR-4, all parts on top. 11 assembled parts plus 2 M2 holes.
103 track segments and 6 vias were placed by Freerouting in about 4 s, with ground poured on both
sides.

**Parts.** The USB-C socket is the HRO TYPE-C-31-M-12. The rest are 0603 resistors, 0805
capacitors, an AMS1117-3.3, a green 0603 LED, an XKB TS-1187A switch, a JST B4B-XH-A
(through-hole) and a JST S2B-PH-SM4-TB. The LCSC numbers are recalled and marked unverified.

**Latest run: 24 November 2026, 01:00 to 01:01** (`run_flow.sh`, 48 s in all; the first full run at
00:50 gave the same results; full report in `_flow_test/reports/fab_report.md`):

| Step | Result |
|---|---|
| ERC | 0 errors, 0 warnings |
| Autoroute | 0 connections left unrouted |
| DRC with schematic parity | 0 findings, 0 unconnected, 0 differences |
| Release checks | 39 PASS, 4 WARN, 0 FAIL, 2 INFO |
| WARN 1 | 11 LCSC numbers not yet verified on the website |
| WARN 2 | J2 is a through-hole part (JLCPCB's standard assembly fits it at extra cost; recalled) |
| WARN 3 | J1 and J2: footprint origin is not the pad centre (check in JLCPCB's preview) |
| WARN 4 | 6 parts' orientation to confirm in JLCPCB's preview (D1, J1, J2, J3, SW1, U1) |
| Gerbers re-read | outline 46.000 x 30.000 mm at (0, 0); 18 holes match the board one for one (14 plated, 4 of them the USB-C shell slots; 4 plain); copper 0.300 mm from the edge |
| STEP | 0.77 MB, 13 solids in CadQuery 2.8.0, box 46.00 x 30.00 x 10.40 mm, board corner at (0, 0), each model over its part; tallest part 7.09 mm above the board (the XH header, which is 7.0 mm tall by the KiCad model) |

**Negative tests** (`_flow_test/negative_tests.py`): 13 of 13 faults caught.

| Fault seeded into a copy | Caught by |
|---|---|
| USB-C pin A8 left open | ERC `pin_not_connected` |
| VBUS with no source flag | ERC `power_pin_not_driven` |
| signal track 0.12 mm | DRC `track_width` |
| VBUS track 0.25 mm (above 0.15 mm, below the 0.3 mm Power rule) | DRC `track_width` (class rule) |
| via 0.1 mm from another net's track | DRC `clearance` |
| one track removed | DRC unconnected items |
| track 0.1 mm from the edge | DRC `copper_edge_clearance` |
| via drill 0.2 mm | DRC `drill_out_of_range` |
| footprint deleted from the board | DRC parity `missing_footprint` |
| rules file broken + thin VBUS track | **kicad-cli: nothing, exit 0.** Caught by the rules guard |
| rules file missing + thin VBUS track | **kicad-cli: nothing, exit 0.** Caught by the rules guard |
| R3 without an LCSC number | release script (and the schematic/board LCSC comparison) |
| R3 moved to the bottom side | release script "one side only" (and DRC) |

### 7.1 The same board on 4 layers (proto/pcb/_flow_test_4layer, built by `_flow_test/run_flow_4layer.sh`)

Same schematic and placement; 4 copper layers, routed by Freerouting on all four, ground poured on
both inner layers; `jlc_fab.py --layers 4`: **43 PASS, 4 WARN (the same four), 0 FAIL**. The
4-layer rules file, the rules canary, inner-layer Gerbers (`In1_Cu.g1`, `In2_Cu.g2`, read back by
gerbonara, 0.300 mm from the edge) and the zip all pass.

The first run found two errors in the checks themselves, both now fixed:
- the inner-layer Gerbers are named .g1 and .g2, not .g2 and .g3;
- the STEP board body is the full thickness minus outer copper and masks (1.51 mm on 4 layers too),
  not minus all four copper layers.

## 8. Real parts: what the libraries hold, and how they are tied to JLCPCB without web access

### 8.1 How a part is tied to JLCPCB here

1. **Symbol and footprint** come from KiCad's libraries when they exist (table below). Otherwise they
   are drawn into the project library `lib/panhalo_p1.kicad_sym` / `lib/panhalo_p1.pretty` from
   the maker's datasheet. Each pad is checked against the datasheet's recommended land pattern.
2. **The LCSC number** goes in the symbol's LCSC field. Some come from the earlier web research.
   P03 tags BQ24075RGTR C15464, TPS61022 C915088, BQ25185 C19725033 and IP2312 C605432 as seen on
   the web. It also lists TPS61088 C87357 and XB8089D C79928 / C2760005, without a web tag. None
   was checked now. Others come from R2 (TS-1187A C318884 and HRO TYPE-C-31-M-12 C165948, both
   recalled), or from memory. Every number is marked `LCSC_Status = unverified` until a person
   opens it on jlcpcb.com/parts. That person checks:
   - the part behind the number;
   - its package against the footprint;
   - its stock;
   - basic or extended.

   They then set the status to "verified YYYY-MM-DD". The release script warns until every part is
   verified.
3. **JLCPCB's own footprint and rotation** can only be seen in JLCPCB's online placement preview,
   after upload. Any correction goes into JLC_Rotation or JLC_Offset, and the files are regenerated.
4. **With web access** (the founder's computer, or a later workspace):
   `easyeda2kicad --full --lcsc_id=C15464` fetches LCSC's own symbol, footprint and 3D model for
   a C-number. It is installed here but cannot reach EasyEDA. Use it to compare, or for parts
   KiCad does not have. Every pad of an imported footprint must still be checked against the
   datasheet, because these are community-drawn.
5. **No offline copy of JLCPCB's parts list** can be installed from the package registries this
   workspace may use (not found; unconfirmed).

### 8.2 What the installed libraries hold for P1's likely parts

From `tools/lib_survey.py` (output in `lib/library_survey.json`). "Model missing" means the footprint
names a 3D model that is not installed.

| Part role | Symbol in KiCad 9.0.7 | Footprint | 3D model | To draw from a datasheet |
|---|---|---|---|---|
| ESP32-C3-MINI-1 (or -1U) module | **none** | **none** | none | **symbol, footprint (LGA, 13.2 x 16.6 mm class, recalled) and 3D model**: Espressif datasheet |
| ESP32-C3-WROOM-02 (or -02U) module | RF_Module:ESP32-C3-WROOM-02 | RF_Module:ESP32-C3-WROOM-02 | shipped | nothing (antenna keep-out to confirm) |
| USB-C 16-pin socket | Connector:USB_C_Receptacle_USB2.0_16P | HRO TYPE-C-31-M-12 (model missing; envelope model made), GCT USB4105 (shipped), Amphenol 12401610E4-2A (shipped), others | see left | nothing for HRO; check the LCSC part is the same HRO drawing |
| Single-cell charger with power path | Battery_Management:BQ24072/3/4/5/9RGT | VQFN-16 3 x 3 mm | **model missing** | 3D envelope only |
| Simple linear charger | TP4056-42-ESOP8, MCP73831 | ESOP-8 (model missing), SOT-23-5 (shipped) | | TP4056 3D envelope |
| Protection IC | Battery_Management:DW01A (SOT-23-6), BQ297xy (WSON-6) | yes | shipped | nothing |
| Protection dual FET FS8205A | **none** (the generic dual-FET symbols have other pin orders) | TSSOP-8 exists | shipped | **symbol** (pin-out from the datasheet) |
| Protection single chip XB8089D | **none** | an ESOP-8 footprint probably fits (unconfirmed) | | **symbol**, footprint check |
| 3.3 V buck-boost | TPS63000/1/2 (VSON-10 3 x 3), TPS63030/31 (WSON-10), TPS63060/61 | yes | TPS6300x and TPS6306x: **model missing**; TPS6303x shipped | 3D envelope |
| 3.3 V buck-boost TPS63020 or TPS63802 | **none** | not found under these names | | **symbol and footprint** (TI land pattern) |
| 12 V boost able to give 1 A | TPS61089 / TPS610891 (7 A switch, VQFN-11 RNR) | Texas_VQFN-RNR0011A-11 | **model missing** | 3D envelope; TPS61088 (10 A switch): **symbol**; its footprint Texas_VQFN-RHL-20 exists (package match recalled) |
| 5 V boost TPS61022 (V2 part) | Converter_DCDC:TPS61022 | VQFN-7 2 x 2 | **model missing** | 3D envelope |
| MT3608 (too weak for 12 V at 1 A, P03) | yes | SOT-23-6 | shipped | |
| 4-pin fan header | Motor:Fan_4pin | FanPinHeader_1x04_P2.54mm, Molex KK-254 4-pin | shipped | nothing. R2 says the blower has bare leads, so P1 uses a 4-way screw terminal instead |
| Pluggable screw-terminal header 5.08 mm (battery, blower, thermostat, reed) | Connector:Screw_Terminal_01x02 or Conn_01x0n | Phoenix MSTBA / MSTBVA 2,5 (2- and 4-way) | shipped | **check** the JLCPCB-stocked clone (Kefa or Degson type, recalled) against its datasheet: pin diameter, body, locking side. Draw a project copy if it differs |
| Pluggable screw-terminal header 3.81 mm | as above | Phoenix MC / MCV 1,5 (2- and 4-way) | shipped | same check |
| JST PH 2.0 mm | Connector_Generic | B2B-PH-K, S2B-PH-K, B3B/S3B (shipped); B2B-PH-SM4-TB, S2B-PH-SM4-TB (**model missing**; S2B envelope made) | | nothing |
| JST XH 2.5 mm (probes, 10-way board-to-board cable) | Connector_Generic | B2B, S2B, B4B, B10B, S10B (shipped) | shipped | nothing |
| Tactile switch | Switch:SW_Push | XKB TS-1187A (model missing; envelope made), TL3342, KMR2, B3U-1000P, EVQP0, 6 mm THT (shipped) | | nothing |
| Addressable LED | LED:WS2812B, WS2812B-2020, SK6812, SK6812MINI | yes | WS2812B and SK6812 shipped; 2020 and MINI **model missing** | 3D envelope for the small ones |
| Plain LED | Device:LED | 0603, 0805 (shipped); side-view: Kingbright APA1606 (shipped), APFA3010 (model missing) | | **side-view LED for the light ring**: check the JLCPCB-stocked part's land pattern against its datasheet |
| NTC (on board, and probe input) | Device:Thermistor_NTC | R_0603 (shipped); probe through JST XH 2-pin | shipped | nothing |
| Reverse-polarity / load-switch P-MOSFET | AO3401A, DMP3099L (SOT-23), DMP3013SFV (PowerDI3333) | yes | shipped | nothing (pick by on-resistance and current) |
| USB ESD | Power_Protection:USBLC6-2SC6, USBLC6-2P6 | yes | shipped | nothing |
| Hall switch (reed fallback) | DRV5033 (SOT-23), AH1806 (SC-59) | yes | shipped | nothing |
| Reed switch input | Switch:SW_Reed (the sensor is off-board, into a terminal) | terminal | | nothing |
| Power inductors | Device:L | Bourns SRP6060FA, Wuerth HCI-7040, HCI-1050 (shipped); many others | mixed | the chosen inductor's footprint if not listed |
| Fuse | Device:Fuse | 1206 (shipped), 1812 (model missing) | | |
| 3.3 V LDO (fallback only: it does not hold 3.3 V at the bottom of the cell range) | ME6211C33M5, AP2112K-3.3, XC6206 | SOT-23-5 / -3 | shipped | |

**3D models missing in general.** Of the 14,805 footprints that name a 3D model, 7,343 (about half)
have no model file in this installation. The worst libraries are Connector_Molex (724),
Package_DFN_QFN (510) and Connector_JST (400). Whether the upstream KiCad 9.0.7 library lacks them
too is unconfirmed. Each missing model gets one of two fixes:
- an envelope model from `tools/models3d/make_models.py`: a box from the footprint's fabrication
  outline plus the datasheet height, marked as an envelope;
- the maker's STEP file, from the maker or LCSC, on a machine with web access.

The release script fails any assembled part without a model, so the CAD never silently loses a part.

### 8.3 Footprints that must be drawn or checked from a datasheet before P1's boards

1. **ESP32-C3-MINI-1(U)**, if the head board uses it: symbol, footprint and 3D model are all missing.
   The ESP32-C3-WROOM-02 is complete in the library. It is larger (18 x 20 mm class, recalled) but
   its pads run along its edges, where a solder joint can be seen (recalled), while the MINI-1's
   pads sit under the module. The choice belongs to the board layout and the head's
   space.
2. **Pluggable screw-terminal headers** of the make JLCPCB stocks: check against the Phoenix
   footprints.
3. **Side-view LEDs** of the make JLCPCB stocks, for the light ring.
4. **TPS61088** (if chosen for the 12 V boost) and **TPS63020 / TPS63802** (if chosen for 3.3 V):
   symbols, and for the TPS63020/TPS63802 the footprints.
5. **FS8205A / XB8089D** only if the head board carries its own protection. The P1 pack has a
   15 A protection board (R2 2.2), so this may not be needed: lead to decide.
6. 3D envelope models for every chosen part whose model is missing (QFN chargers and converters,
   the small LEDs, JST SM4 headers).

## 9. Release checklist: what a board must pass before it is ordered

Each line names who or what checks it. "Script" means `jlc_fab.py`, whose report must say no FAIL.
Each WARN must be closed by a person, in writing, in the board's release note.

**A. Schematic (before layout)**
1. Script: ERC with no errors and no warnings. Never silence a finding without a written reason
   in the schematic.
2. Person, second engineer: net-by-net review. For each net: every pin on it, its driver, its
   default state with the MCU erased or held in reset, pull-ups and pull-downs, and voltage limits
   of every pin on it.
3. Person: each IC against its datasheet's application circuit, pin by pin:
   - capacitor values and voltage ratings, with the DC-bias loss of ceramics;
   - resistor values for set-points (charge current, output voltage, current limit, timers),
     recomputed from the datasheet formula;
   - the exposed pad's connection.
4. Person: ESP32-C3 specifics:
   - strapping pins (GPIO2, GPIO8, GPIO9, recalled) at the right level at reset, with nothing on
     them that fights it;
   - native USB D-/D+ on GPIO18/19 (recalled; check the datasheet);
   - EN with an RC delay;
   - bulk capacitance for the radio's current peaks;
   - NTC and battery inputs on ADC1 pins (ADC2 is not usable while Wi-Fi runs; recalled);
   - the boot and reset buttons.
5. Person: power tree. For each rail:
   - source, worst-case load, the regulator's rating and margin (at least 30 %);
   - the voltage at the lowest cell voltage (3.0 V under load) and the highest (4.2 V);
   - the voltage on USB alone, and with a faulty 20 V USB source (input protection rating);
   - inrush, soft start, and the state of every enable pin at power-up.
6. Person: protection chain. Cell over-current, over-voltage and under-voltage (the pack's board),
   reverse polarity at the battery terminal, fuse rating against wire and track, the fire
   thermostat in series with the fan supply, and the blower held off until the firmware says.
7. Person: firmware pin map. The firmware's pin table is compared with the schematic's netlist
   (a script, to write with the firmware).

**B. Layout**
1. Script: DRC with no findings, every connection routed, board equals schematic. The rules guard
   and rules canary pass.
2. Person: current paths. Width and via count of every power path from the power-tree currents:
   - battery: 2.8 A at 3.2 V with the blower held to 8 W at High, about 3.0 A at 3.0 V (R2 1.4
     and 1.8, estimates);
   - 12 V blower: about 0.67 A at the 8 W hold (R2 1.4). The boost is sized for the brief's 1 A,
     which would draw about 4.5 A from the cell at 3.0 V (estimate, 88 % efficiency);
   - charger: 1 A.

   Use 1 oz outer copper, about 10 K rise (IPC-2221), and at least two vias per amp (estimate:
   one 0.3 mm via about 1 A).
3. Person: switching converters laid out as in the maker's example:
   - input capacitor at the IC;
   - small switching loop;
   - feedback divider away from the switch node;
   - solid ground under the converter;
   - inductor rated for the peak current.
4. Person: thermal. Estimated loss and temperature of each warm part:
   - charger: about 1.2 W at 1 A, linear (E1 B2.2, estimate);
   - boost losses;
   - blower driver.

   Check each against its rating at the hottest ambient expected. The power board sits in the fan's
   air: 63 to 80 C exhaust (R2 1.7). Keep heat away from the cell (decision record 12.6). Check
   connectors against their 85 C rating (JST, recalled).
5. Person: radio. The ESP32 module's antenna at the board edge, with no copper, parts or screws
   under or near it, as Espressif's guide requires, and clear of the metal in the CAD.
6. Person, with the CAD: mechanical fit. Import the board's STEP into the assembly and check:
   - outline and mounting holes against the housing;
   - each connector's mating direction, and room for the plug and the screwdriver;
   - the button under the cap's plunger;
   - the LEDs under the light ring;
   - the USB-C socket in its opening;
   - the tallest parts against the lid;
   - the board's real thickness, 1.6 mm +-10 % (JLCPCB tolerance, recalled). The STEP's board body
     is only the 1.51 mm dielectric.
7. Person: connector pin check against the mating part. For each connector, the pin order on the
   board against:
   - the mating plug or the bought part's datasheet (blower wire colours from the CBM-75BF
     drawing, battery red +, probe plugs, the 10-way cable pin 1 to pin 1);
   - the silkscreen label (+12V / GND / TACH / PWM and so on);
   - what happens if it is plugged in the wrong way round.
8. Person: silkscreen:
   - pin 1 and polarity marks visible after assembly;
   - every connector labelled;
   - board name, revision and date;
   - text at least 1.0 mm high.
9. Person: test points for the first power-on on every rail, ground, and the USB/serial lines.

**C. Fabrication and assembly files**
1. Script: every check of section 6 passes. A person looks at the gerbv pictures and the SVG
   plots: outline, holes, copper and silkscreen as intended.
2. Person, on jlcpcb.com/parts, the day of the order: every LCSC number shows
   - the intended part;
   - its package matching the footprint;
   - enough stock for the order plus spares;
   - basic or extended.

   Then set LCSC_Status to "verified YYYY-MM-DD".
3. Person, in JLCPCB's placement preview after upload, every part:
   - sits on its pads;
   - has pin 1 and polarity right (LEDs, diodes, ICs, connectors, electrolytics);
   - faces the board edge where it should (USB-C, screw terminals, side-entry JST).

   Corrections go into JLC_Rotation / JLC_Offset, then regenerate and re-upload.
4. Person: through-hole parts. Either JLCPCB fits them (standard assembly, extra cost; recalled), or
   they are marked JLC_Assemble = no and the release note says who fits them. For P1, "no
   soldering" means JLCPCB fits all of them.
5. Person: order options written in the release note:
   - layers, 1.6 mm, 1 oz;
   - surface finish (lead-free HASL or ENIG);
   - colour;
   - assembly side and service level;
   - quantity;
   - where JLCPCB may print its order number, or the option to leave it off.
6. Script: the fab report lists every file with its SHA-256. The exact files uploaded are the ones
   listed, and they are kept with the release note.

**D. After the boards arrive.** The first-power-on checklist belongs to the assembly guide:
- current-limited bench supply;
- rails measured at the test points before the MCU is flashed;
- then USB flashing;
- then each output, one at a time.

## 10. What could not be proven here (unconfirmed)

1. **JLCPCB's rule values** are recalled. The rules used are looser on purpose, but none was read
   on jlcpcb.com in this workspace.
2. **JLCPCB accepting the files.** The Gerber, drill, BOM and CPL formats follow JLCPCB's KiCad
   instructions as remembered. They have not been uploaded to JLCPCB's viewer or quote page.
3. **LCSC numbers**, stock, prices, basic/extended tier, and the parts behind the numbers. All are
   recalled or from earlier web research, and all are marked unverified.
4. **Rotation and centre corrections** for JLCPCB's own footprints: visible only in their
   placement preview.
5. **Envelope 3D model heights** (recalled, marked in `make_models.py`): TS-1187A 1.5 mm, JST
   S2B-PH-SM4-TB 4.8 mm, HRO USB-C 3.26 mm. Their outlines come from the KiCad footprints.
6. **easyeda2kicad** installs and runs, but fetching a part needs EasyEDA's servers, which this job
   may not contact. Not tried.
7. **The KiCad window** (no display). The files are KiCad 9 format and need KiCad 9.0 or later to
   open (not KiCad 8).
8. **Freerouting on a dense board.** The test board is easy. The P1 head board (module, buck-boost,
   charger, light-ring LEDs on a small round board) will need careful placement and hand-routed
   power and radio parts. Freerouting is then used for the signals, with DRC as the judge.
9. **4-layer boards** were proven on a copy of the test board (section 7.1). The 4-layer
   rules are the 2-layer rules with a finer track and gap (recalled JLCPCB limit 0.09 mm), and
   no 4-layer price or stack-up option was checked.
10. **Whether the upstream KiCad 3D library also lacks the 7,343 missing models**, or only the
    Ubuntu package does.
11. **A rebuild from a wiped machine** was not run: it would delete and re-download several GB
    (4.6 GB of 3D models alone). The install script was re-run on the complete install (15 s, all
    steps found done; section 12). The chroot was built in the earlier sessions; whether it was
    built by exactly this script, start to finish, is not recorded.

## 11. Findings and issues for the lead

1. **kicad-cli DRC silently drops a broken or missing custom rules file** (KiCad 9.0.8): exit 0, no
   message, no JLC rules. Guarded by `rules_guard.py` and the rules canary in every release. Anyone
   who runs DRC by hand must not trust it without them.
2. **DRC's schematic parity ignores the LCSC field.** A board not updated from the schematic can
   order the wrong part. The release script compares the two.
3. **About half of KiCad's footprints have no 3D model installed**, including common QFN, JST and
   Molex parts. P1's charger, converters and small LEDs will need envelope or maker models before
   the board's STEP is complete in the CAD.
4. **ESP32-C3-MINI-1 is not in KiCad's library**; WROOM-02 is. Using MINI-1 means drawing and
   checking an LGA footprint from the datasheet (a risk on a first order). WROOM-02 avoids that but
   is larger. Decide with the head's space.
5. **12 V at 1 A from one cell** draws about 4.5 A from the cell at 3.0 V (estimate, 88 % efficiency).
   In use the blower is held to 8 W (about 0.67 A at 12 V, 3.0 A from the cell at 3.0 V; R2 1.4).
   A boost rated for the full 1 A needs a switch of 7 A or more: the TPS61089 is in the library;
   the TPS61088's symbol must be drawn. It also needs the battery path built for about 5 A peaks.
   An MT3608 cannot do it (P03). The lead should say whether 1 A or the 8 W hold, plus a start-up
   margin, sets the boost.
6. **The STEP board body is the dielectric only** (1.51 mm for a 1.6 mm board). CAD fits must use
   1.6 mm plus JLCPCB's tolerance.
7. **Through-hole parts** (screw-terminal headers, vertical JST XH) need JLCPCB's standard assembly
   for a no-soldering build. Cost is extra per joint (recalled).

## 12. Progress log (newest last)

- (before 00:33) Previous two sessions installed the chroot, KiCad 9.0.8, the libraries, Freerouting
  2.5.0 and KiKit 1.8.1, and wrote the generators and the first flow-test board (ERC and DRC clean).
- 00:33 This file written first from what existed.
- 00:36 Board origin for drill and placement files set at the outline's bottom-left corner
  (kipcb.outline_rect). Board rebuilt and rerouted; 0 unrouted.
- 00:38 gerbonara 1.5.0 added to the chroot venv (and to install_toolchain.sh) to read Gerbers
  without KiCad. It cannot read KiCad's slot syntax (G85) in drill files, so check_gerbers.py
  has its own small Excellon reader.
- 00:39 KiCad's 3D library names models for the XKB TS-1187A switch and the JST S2B-PH-SM4-TB
  header that it does not ship. Envelope models were made (tools/models3d/make_models.py), and the
  two footprints were copied into lib/panhalo_p1.pretty, pointing at them (tools/make_lib.py).
- 00:41 Rebuilt: ERC 0, DRC 0 / 0 unconnected / 0 parity. Gerbers, drill, BOM and position
  files exported by hand once; check_gerbers.py passes 13 of 13 checks on them.
- 00:42 Freerouting narrows tracks at small pads (0.15 mm on signals, 0.375 mm on VBUS and GND).
  Per-class rules added: Power >= 0.3 mm, HighCurrent >= 0.8 mm, plated slots >= 0.5 mm.
- 00:43 First negative tests: 9 DRC/ERC faults caught.
- 00:44 FOUND: kicad-cli DRC silently ignores a missing or malformed .kicad_dru. Guard written:
  rules_guard.py, plus a live rules canary in the release script.
- 00:46 Release script jlc_fab.py with board_info.py, check_gerbers.py, check_step.py,
  rules_guard.py, seed_fault.py. First full run: 37 PASS, 4 WARN, 1 FAIL. The FAIL was the STEP
  body thickness: KiCad exports the dielectric only. The check was corrected to expect that.
- 00:48 Placement centre rule: SMD at the origin, through-hole at the pad centre; JLC_Offset field.
- 00:49 STEP exported from the drill/place origin; check that every model sits over its part.
  gerbv pictures of the Gerbers added (plain 2D, low memory).
- 00:50 Release-script negative tests (no LCSC number, part on the bottom) caught. FOUND: DRC
  parity ignores the LCSC field; the release script now compares it.
- 00:51 run_flow.sh: whole flow in one command, 47 s; 39 PASS, 4 WARN, 0 FAIL; 13 of 13
  negative tests caught.
- 00:55 Library survey (tools/lib_survey.py, lib/library_survey.json). easyeda2kicad 0.8.0 added.
  install_toolchain.sh updated (apt-get update before debootstrap on a fresh host, easyeda2kicad,
  CadQuery on the host if missing, pointer to run_flow.sh).
- 00:58 This file rewritten in full (sections 1 to 11).
- 01:00 4-layer copy proven (section 7.1). k9root now passes FLOW_* and PANHALO_* variables into
  the chroot (it starts with a cleared environment). BoardBuilder takes a layer count.
- 01:01 2-layer flow re-run after these changes: 39 PASS, 4 WARN, 0 FAIL; 13 of 13 negative tests;
  48 s.
- 01:02 install_toolchain.sh re-run on the complete install: 15 s, every step found done, smoke
  test passes (log: _flow_test/reports/install_rerun.log). Every KiCad, Java and gerbv package is
  the newest in the 26.04 archive. 33 base-system packages of the chroot (libc6, apt, coreutils and
  the like) have updates that the script does not apply; KiCad is not among them.
- 01:03 Checked by hand: the glibc versions (host 2.39, chroot 2.43; KiCad 9 needs 2.43 or
  later), Ubuntu 24.04's KiCad (7.0.11), the schematic PDF (readable), and no AI model names
  in any file. This file proofread; P1 currents in the checklist taken from R2 1.4
  and 1.8. Work complete for this step.

## 13. File index (all under proto/pcb/)

| File | What it is |
|---|---|
| TOOLING.md | this file |
| tools/install_toolchain.sh | builds the whole tool chain (section 3) |
| tools/bin/k9root, kicad-cli, kpython, freerouting | host wrappers |
| tools/jlc/jlc_rules.json | rule values in one place (recalled limits, values used, net classes, class minimums) |
| tools/jlc/jlcpcb_2layer.kicad_dru, jlcpcb_4layer.kicad_dru | KiCad custom-rule master files |
| tools/jlc/base_kicad9.kicad_pro, make_project.py | new project with the JLC set-up |
| tools/jlc/jlc_fab.py | release package and checks (section 6) |
| tools/jlc/board_info.py, check_gerbers.py, check_step.py, rules_guard.py, seed_fault.py | its helpers |
| tools/kicadgen/sexp.py, kisch.py, kipcb.py | KiCad file reader/writer, schematic writer, board builder and router driver |
| tools/make_lib.py, tools/models3d/make_models.py | project library and envelope 3D models |
| tools/lib_survey.py | the library survey (section 8.2) |
| lib/panhalo_p1.pretty, lib/panhalo_p1.kicad_sym, lib/3d/ | shared P1 footprints, symbols, models |
| lib/library_survey.json | survey output |
| _flow_test/run_flow.sh | the whole flow test in one command |
| _flow_test/run_flow_4layer.sh | the 4-layer copy (builds proto/pcb/_flow_test_4layer/) |
| _flow_test/make_schematic.py, make_board.py, negative_tests.py | the test board's scripts |
| _flow_test/flow_test.* | the test project (schematic, board, rules, netlist) |
| _flow_test/fab/ | its JLCPCB package, STEP and plots |
| _flow_test/reports/ | ERC, DRC, fab report, Gerber and STEP checks, negative tests, logs |
- 28 Nov 2026 (power and Hall board job, rev C): two fixes in the release checks, both found on the Hall tab.
  check_step.py picks the board body as the solid whose plan size matches the outline (it took the largest solid by
  volume, which on a 24 x 12 x 0.8 mm board is a connector's envelope); board_info.py leaves keep-out rule areas out
  of the "copper pours filled" count (a rule area is never filled). Re-run on the flow test: see below.
  Flow test re-released after the fix: 39 PASS, 4 WARN, 0 FAIL (unchanged). Hall board M-E03: 40 PASS, 2 WARN, 0 FAIL.
- 28 Nov 2026 (power board rev C, first 4-layer routing): Freerouting 2.5.0 lessons, all handled in
  `power_board/route_power.py` (prepare_dsn, fix_thin_tracks):
  1. Taking a net out of the DSN (the head board's edit_dsn) also takes out its vias and tracks: Freerouting then
     routes other nets straight through them (93 shorts on the first try). Keep the net and its wiring in the DSN.
  2. `--router.autorouter.ignore_net_classes=<class>` did not stop Freerouting routing that class (seen in the SES).
  3. A `wire_keepout` over a whole layer also keeps vias out (129 "pre-existing violations", 160 unrouted). To stop
     routing on a plane layer, declare the layer's net as a `(plane <net> (polygon <layer> ...))` instead.
  4. Freerouting keeps 0.2 mm (its clearance) from the outline and cut-outs; the JLC rule is 0.3 mm: inset the DSN
     boundary and grow the cut-out keep-outs by 0.12 mm.
  5. It necks a track down where it enters a pin narrower than the track (to 0.1 mm here); there is no working
     switch for it in 2.5.0. Fix after import: remove the neck if it lies inside same-net copper, else widen it to
     the class floor, and re-check with DRC.
  6. It counts a connection only where track ends meet or end inside a pad: a scripted track whose end lies in the
     middle of another track (a T) or in the gap between two pads is "unconnected" to it, and the router adds its
     own thin link. Draw scripted joins through pin centres and split them where branches start.
- 28 Nov 2026 (power board, more findings): (1) rules_guard.py accepts `(constraint min_resolved_spokes (min 1))`,
  but kicad-cli 9.0.8 rejects that form and then ignores the whole .kicad_dru without a word (seen as 11 netclass
  clearance findings that the JLC rule normally overrides); the valid form is `(constraint min_resolved_spokes 1)`.
  The release script's rules canary would have caught it. (2) In pcbnew's Python, keep a reference to every item
  removed with BOARD.Remove(): letting Python free it led to a corrupted footprint list and a segfault.
  (3) KiCad 9's PCB_TEXT.GetBoundingBox() is about 30 % larger than the drawn text; TransformShapeToPolygon gives
  the real outline (used for label placement).
- 28 Nov 2026 (head board M-E01 r2, routing): (1) KiCad 9.0.8 imports Freerouting's vias of a DSN with an inner
  layer declared as a plane as BLIND vias spanning F.Cu-B.Cu (97 on one run): turn them into through vias after
  `ImportSpecctraSES` (`head_board/routing.py`, `through_vias`). (2) A grid-router route that ends in the middle of
  an autorouted track (a T) is cut loose when KiCad's dangling test later trims the old track's dead half: split
  the old track at the junction (`head_board/maze.py`, `split_tees`). (3) The first revision's footprint
  `VQFN-16_3x3_BQ24075_Vias` carries NO vias despite its name: any board using it needs ground vias in pad 17.
- 28 Nov 2026 (sensor boards M-E03 r2 / M-E04 r1): `seed_fault.py` fix. On a board with no GND net (the probe board
  M-E04 has only T_SENSE and T_RETURN) the canary's fallback track was added with no net, so it was not in the Power
  class and the canary FAILED although the rules were in force. The seeder now creates a GND net in the copy when the
  board has none (its name puts it in the Power class). Boards that have a GND net are unaffected. Also noted: the
  Gerber copper-to-edge check is a box test, so on a non-rectangular outline (M-E04's neck) the DRC's
  copper_edge_clearance (0.3 mm, in force) is the check that counts.
