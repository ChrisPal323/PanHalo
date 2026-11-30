# PanHalo: hand-off to the next working session (29 November 2026)

You are continuing an engineering project that an earlier session took from concept to a nearly orderable prototype ("P1"). This file is your starting point. Read it fully, then the files it names, before you change anything.

## 1. The founder's notes for the next round (verbatim; these are the job)

> For the order cart i need the EXACT link for the parts, for screws link the exact mcmaster part and quanitity, for amazon link the actual product and make sure it exists and makes the most sense, like for the motors when i press ur search button, the first result is a nice 4 pack of them for 38, this is cheap and looks like it works. The button on the top should be reworked, this is easy to press and if stored in a drawer or something cause cause issues, so maybe lets just make it smaller and make sure the button feels good, it looks like right now it would wobble around! The LEDs should look more like from the PanHalo v2 design review, like that lightup chamfer instead of flat ontop, this is a diffcult engineering challenge but makes the product look a lot more preimum and shouldnt cost extra! We need to do a better job of hiding bolt heads as we should not be able to see them (this may require some redesign!) Also in the STEP file make sure you model the exact bolt you use for assembly, also the PCB is not color accurate so please fix this too). The exhaust lip where the filter gas comes from has the trapped nuts showing, this isnt professional, so do like heated inserts instead and include the exact one you modeled off of in the BOM. Lets improve the way the upper lid twist and locks into place too. Right now the tabs coming from the lower lid are absouletly gonna break, these need to be super rigid and provide a twist fit that isnt too hard to twist apart again. also make this gap that lets air in more intentional, right now it just looks like a missing gap on the bottom. Also cannot have glass fiber near food! could break off parts etc, filters need to be reasonably safe. The rubber plug for the usbc port looks good but when its removed you can see inside the PCB and stuff too much so fix this. Yeah overall just make sure parts are structurally sound and actually required. For PCBs make sure all the models are generated and if they dont have a model look at the drawing and make it! Make sure again the parts that get dirty are cleanable and that we can make replacment filter cartirages and what that looks like. Also definitly need to remove the visible bolt heads espically around the rim!
>
> The new agent working on this full redesign should have these notes verbatum basically so nothing is confused!

Earlier standing wishes of the founder that still apply (their words, shortened):
- "This needs to be low profile!! Cant be taller than review page, if anything it must be shorter": head top no more than 133.0 mm above the pan-rim seat plane; P1 is 127.6 nominal. Nothing may raise it.
- "make sure that it will remove the heat! and not steam meat on gas too."
- One push button, light showing Low / Medium / High; suction always, never blowing steam onto food; washable parts removable; rim seals 10 to 12.5 in pans; "not too tall where it looks weird".
- "I'd rather do quality engineering and raise the price 10 dollars than the opposite."
- Everything ordered from JLC (JLCPCB assembled boards, JLC3DP, JLCCNC) plus bought parts; assembly with screws, snaps and plugs, no soldering; every electronic part on a circuit board except the motor, the button and the battery; basic hand tools only (the founder has hex keys, screwdrivers, a knife, a ruler, a multimeter and an FDM printer at home; no calipers, no gauges).
- Simplify: no temperature sensors, magnets, thermostat or extras the product does not need (brief section 10.12). The purchase list must be short and every link exact and working.
- "This needs to be foolproof COMPLETELY ... have this work the first time the parts are ordered since lead times are long."
- The founder has ordered a clear SLA lid from JLC3DP before (8001 resin, 320 x 320 mm) and may print the dome in resin for fit and airflow tests (standard resin softens at about 45 to 70 C; real cooking needs the glass dome).

## 2. Where things are

- **`proto/START_HERE.md`**: the founder's one-page entry to the order package.
- **`proto/PROTO_BRIEF.md`**: the binding brief. Section 10 holds every ruling made since the low-profile request; the newest win: **10.14 (appearance), 10.13, 10.12 (simplification), 10.11, 10.10, 10.9 (lower lid), 10.8 (joint between lids, gas, driver chip)**. Add your own rulings as 10.15 onward.
- **Design definitions**: `proto/docs/P1_architecture_r2.md` (upper lid: drum, motor, neck, head, boards; script `P1_r2_checks.py`) and `proto/docs/P1_r2_lid_group.md` (lower lid: glass dome, rim, hub, clamp nut, cartridge, basket; `P1_r2_lid_checks.py`, `P1_r2_lid_numbers.json`). Where they disagree with brief 10.12 to 10.14, the brief wins.
- **3D model (CadQuery, python3)**: `proto/cad/p1/`. Read its `README.md`, `STATUS.md` (log of the last sessions, newest at the bottom) and `INTERFACES.md`. `params.py` holds every dimension; `lid_*.py` lower lid; `puck_*.py` upper lid; `boards.py`; `harness.py`; `assembly.py`; `checks.py` (about 400 checks); `export.py` (part STEPs, `out/P1_assembly_r3.step` with names and colours; `python3 export.py --only puck|lid`); `review/write_assembly_only.py` rewrites only the whole-lid STEP; `renders_simple.py` makes shaded pictures without OpenGL. Revision r3 = after the appearance corrections; the large assembly STEPs are not in git (regenerate them; `out/P1_assembly_r3_step.zip` is).
- **Known STEP pitfall (fixed once, watch for it):** a curved face whose trimmed range crosses the seam of a periodic surface (a round cutter end facing the global +x direction) came back from a STEP round trip as an inverted face and made M-T01 invalid. The fix in `puck_top.lock_cutter` splits the tool's curved faces at 90 degrees (`ShapeUpgrade_ShapeDivideAngle`). After any export, re-import every part and the assembly and assert every solid is valid.
- **Circuit boards (KiCad 9 driven by Python)**: `proto/pcb/head_board/` (M-E01) and `proto/pcb/fan_board/` (M-E02) are released; `proto/pcb/SIMPLIFIED_BUILD.md` says which parts are not placed for the simplified build and the two hand tie-offs on the fan board; `proto/pcb/REVIEW.md` is the independent board review with the datasheet checks the founder must make; `proto/pcb/TOOLING.md` is the proven board flow; `proto/pcb/for_cad/` holds board STEPs and outline notes; `proto/pcb/_r1_*` and `hall_board`, `probe_board` are not used. Driver chip facts: `proto/research/R10_mcf8316a_open_designs.md` and `R10_mcf8316a_regs.h`.
- **Order package**: `proto/order/` (PURCHASE_LIST.md and purchase_list.csv; ORDER_GUIDE.md; JLC3DP, JLCCNC, sheet_metal, JLCPCB folders; glass_dome with the factory drawing and quote request, already sent to the founder).
- **Guides**: `proto/guide/ASSEMBLY.md`; `proto/VERIFICATION.md`.
- **Research**: `proto/research/R1` (JLC processes), `R2` (bought parts), `R4` (glass dome sources), `R5` (filter media), `R6` (flat motor FlyFishRC Flash 2004 1800KV), `R7` (battery packs), `R8` (board parts), `R9` (lower-lid parts and JLCCNC facts).
- **Air path and heat**: `analysis/cfd/fix/fix_final.md` and pictures (`medium_velocity.png`, `medium_velocity_full_section.png`), `analysis/cfd/gas/` (gas hob study). Raw case data is not in git.
- **The V2 design review** the founder refers to (the light-up chamfer of the LED ring): `page/` (the published review page's source), `cad/panhalo_v4.py`, `cad/out_v4/` (CAD V4 renders and checks), `docs/`.

## 3. State of P1 at hand-off

- Height 127.6 mm nominal, 132.98 worst case (limit 133.0). Mass about 1.41 kg with 3 mm glass.
- Air path: fresh air enters a gap at the drum's foot just above the glass, goes down the hub, leaves a 2.0 mm nozzle as a jet along the inside of the glass; fumes enter the basket's slotted cone, pass the grease mesh, the pleated filter and the carbon, the fan, and leave through the seam round the drum aimed 30 degrees up.
- Not done: firmware for the two boards; an independent check of the r3 appearance changes (head cap with light slits, USB cover, collar, rim band); order guide and assembly page fully updated to r3; exact purchase links (the founder's notes above).
- The filter media in the list (glass-fibre paper, or the media of a MERV 13 furnace filter for a first build) must be replaced per the founder's note: no glass fibre near food.

## 4. How to work

- The founder is a mechanical-engineering student: plain words, short sentences, numbers with units, say what is unconfirmed. Treat their name, email and the product name as private: never put them in web searches or requests to outside services.
- Verify on the exported files, not on intentions: build, export, re-import, measure, render and look at the pictures before reporting.
- Commit and push your work to this repository as you go, so the founder can pull it from another session.
- Never write AI model names into project files.

## 5. Usage limits: more than one session will do this work

The founder's accounts have usage limits, and this redesign will probably take more than one session. A session can be cut off at any moment, mid-task, with no warning. Work so that nothing is ever lost and the next session can pick up exactly where you stopped:

1. **Keep `PROGRESS.md` at the top of the repository** (create it at the start). It is the single record of the redesign: one line per item of the founder's notes in section 1 (status: not started / in progress / done and verified), the decisions taken with their reasons (also written into `proto/PROTO_BRIEF.md` as 10.15 onward), what is half-done and exactly what the next step is, and the files changed. Update it every time you finish a piece of work, before you start the next.
2. **Commit and push to `main` often**: after every finished piece and at least every 20 to 30 minutes of work, even when a piece is only half done (say so in the commit message and in PROGRESS.md). Never hold more than half an hour of work unpushed. Use small commits; push with `git push origin main`; if the push is refused because the remote moved, `git pull --rebase origin main` first.
3. **Order the work so the most valuable items are finished first**, each one fully (designed, modelled, exported, re-imported valid, pictured, documented) before starting the next, rather than many half-finished items. Suggested order: (a) the purchase list with exact links (no CAD needed); (b) food-safe filter media and the replacement filter cartridge; (c) the twist-lock between the upper and lower lid and the fresh-air inlet; (d) hidden fasteners everywhere, heat-set inserts at the exhaust lip, the rim; (e) the top button; (f) the LED light-up chamfer; (g) the USB-C port; (h) PCB colours and part models in the STEP; (i) the full assembly STEP, checks, order package and guides.
4. **If you run multi-agent workflows,** have each agent write its results to files in the repository and commit them as it finishes, so a cut-off loses at most one agent's unfinished work. Keep each workflow small enough to finish in about an hour.
5. **When you notice the session is near its end** (or every couple of hours regardless): stop starting new work, make sure the model files and scripts are in a consistent state (a half-edited module that no longer builds must be fixed or reverted), update PROGRESS.md with the precise next step, commit and push.
6. **A session that continues this work** reads HANDOFF.md, then PROGRESS.md, then `git log --oneline -30`, checks that the model still builds (`python3 proto/cad/p1/assembly.py` or the checks named in PROGRESS.md), and carries on from the next step recorded there. It does not redo finished items.
7. Large regenerable outputs (whole-assembly STEP files over 50 MB, raw CFD data) stay out of git (see `.gitignore`); push the zipped assembly (`proto/cad/p1/out/P1_assembly_r3_step.zip` or its successor) instead.

## 6. Which model does what (the founder's wish: Fable where it matters, not everywhere)

- The main session runs on the model the founder selects with `/model` (planned: Fable). Sub-agents and workflow agents **inherit that model unless their call names another one**.
- So in every Workflow script and Agent call, choose the model per agent on purpose:
  - **Fable (omit `model`, i.e. inherit the main session's model):** the hard design decisions and the final independent checks, where a mistake costs an order: the twist-lock and its strength, hidden fasteners and the rim, the LED chamfer light guide, the replacement filter cartridge, the final whole-package check.
  - **Opus (`model: 'opus'`, `effort: 'xhigh'` or `'high'`):** bulk and mechanical work: web searches for purchase links, re-modelling to a decided design, exports, re-import checks, pictures, documents, order sheets, first-round reviews.
- If the founder says to stop using Fable, set `model: 'opus'` on every agent and tell the founder that the main session itself still uses whatever `/model` is set to.
