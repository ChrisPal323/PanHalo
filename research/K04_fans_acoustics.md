# K04 — Fan / blower selection and quiet-fan engineering for PanHalo V2

Date: 23 November 2026. Scope: Part A, fan selection with P-Q data for 3 / 5 / 7.5 L/s at about 80 / 150 / 250 Pa in a round puck; Part B, acoustics.

**How this was written.** No web access was available. Everything here comes from engineering knowledge and from calculations made for this report (scripts in /home/user/panhalo/analysis/k04_fans/, formulas reproduced in section 18). Nothing in it has been checked against a live datasheet or vendor page.

**Confidence tags**

| Tag | Meaning |
|---|---|
| [HIGH] | Standard physics or engineering practice, or arithmetic on stated inputs. Safe to design on. |
| [MED] | Recalled from datasheets, catalogs or handbooks. Plausible and internally consistent, but must be confirmed before it is used in a purchase or a claim. |
| [LOW] | Uncertain recall or an educated guess at a catalog value. Treat as a lead only. |
| "calc" after a tag | Computed in this report. Its confidence is that of its inputs, which is the tag shown. |

Every recalled part number is a lead to verify, not a verified part. Section 19 (VERIFY-NEXT) lists exactly what to confirm.

The body of the report uses the duty given in the brief (3 / 5 / 7.5 L/s at about 80 / 150 / 250 Pa). Two reports written in parallel were read at the end and are reconciled here: K03 (its bottom-up system curve, section 5.4) and K08 (its 5 V fan rail, section 7.3).

Units: 1 L/s = 2.119 CFM = 3.6 m3/h. 1 mmH2O = 9.81 Pa. 1 inH2O = 249 Pa. Air at 20 C: density 1.20 kg/m3, viscosity 1.81e-5 Pa.s, sound speed 343 m/s [HIGH].

---

## 0. Bottom line

1. **The duty is small in power but awkward in shape.** 3 / 5 / 7.5 L/s at 80 / 150 / 256 Pa is 0.24 / 0.75 / 1.9 W of air power [HIGH calc]. The Cordier diagram puts the best machine for it squarely in the low-pressure radial class: a wheel of about 80 mm turning at about 4,000 to 5,000 RPM at Normal (tip speed 17 to 21 m/s) and 5,200 to 6,800 RPM at Boost [MED calc]. An axial fan matched to the same duty would be about 34 mm at about 17,000 RPM, and a CPAP-type blower is designed for 20 to 40 times the pressure.
2. **The V1 blower is most probably a generic 75 x 75 x 30 mm ("7530") forward-curved scroll blower** with a wheel of about 60 mm [MED calc]. Through the V1 holes and filter stack it moved about 1.7 L/s (3.5 CFM), which is 19% of its advertised free-air flow (plausible range 0.9 to 2.3 L/s) [MED calc]. It ran deep in the stall region of its curve while making its full catalog noise.
3. **No off-the-shelf 75 mm scroll blower covers Normal and Boost.** On the provisional V2 system curve a 7515 gives about 2.4 L/s, a 7530 "H" (the V1 class) about 3.2 L/s, and the fastest common 7530 ("HH", 4,300 RPM) about 4.4 L/s at 100% speed and 6 to 7 W [MED calc for the 7530 figures, LOW for the 7515]. A 97 x 33 mm blower can do the whole range but has a 135 mm diagonal and needs about 7 W at Normal and 16 W at Boost.
4. **Efficiency decides the battery.** Small forward-curved scroll blowers convert only about 7 to 11% of electrical power to air power [MED calc; corrected by auditor: the report's own recalled Delta data give 6.5 to 8.3% peak air power over rated input, and its own 7530 operating points about 7 to 9%; the earlier "10 to 14%" was optimistic]. A small backward-curved wheel on a decent brushless motor should reach about 18 to 28% [MED; corrected by auditor: 26% is the optimistic end at 80 mm, carry the range]. For this duty that is about 2.9 W (up to about 4.2 W) against 7 to 11 W at Normal, and 6.9 W (up to about 10 W) against 17 to 27 W at Boost [MED calc, corrected by auditor]. One 18650 cell is workable with the first and not with the second.
5. **Production recommendation:** a custom scroll-less backward-curved motorized impeller, 80 to 85 mm diameter, exit width 7 to 11 mm depending on the final system curve, 7 or 11 blades, three-phase sine-drive brushless motor on the closed (back-plate) side, two ball bearings, rated to 85 C, about 21 to 25 mm tall and about 60 g. Typical terms from a Chinese fan maker: MOQ about 1,000, impeller tooling $2,500 to $6,000, $4 to $7 each at 1,000 to 3,000 pieces, 8 to 12 weeks to first tooled samples [MED, typical industry figures, to be confirmed by quotation].
6. **Prototype recommendation (buy all three, about $60 to $110 together):** (1) a 3D-printed 80 to 82 mm backward-curved wheel on an off-the-shelf brushless motor, in the real round plenum; (2) a 7530 "HH" blower as the in-puck fallback and noise benchmark; (3) a 97 x 33 mm high-static PWM blower used outside the lid as a bench suction source. Use (3) first: it measures the true system curve, which is the most important number still missing.
7. **Noise is set by the duty, not by the fan's size.** To first order, sound power follows 10 log Q + 20 log dp [MED]. Catalog small blowers obey LpA(1 m) = 1 + 10 log Q[L/s] + 20 log dp[Pa] within about 2 dB [MED calc]. That gives 44 / 51.5 / 58 dBA for a bare catalog-grade fan at Low / Normal / Boost. A well-matched backward-curved wheel is about 3 dB better, and containing the inlet side plus a lined exhaust path is worth 6 to 9 dB, or 4 to 9 dB net of residual casing radiation (section 10.4) [corrected by auditor].
8. **Predicted installed level at 1 m (table-top, hemi-free field): Low 32 to 38, Normal 40 to 46, Boost 47 to 53 dBA** [MED calc]. The 45 dBA Normal target is reachable, but at 150 Pa the margin is about 2.5 dB at the central estimate and anywhere from -1 to +5 dB across the stated range, so a miss is plausible (roughly one case in four) [corrected by auditor; the earlier "zero to four decibels" did not match the 40 to 46 range]. In a real hard-surfaced kitchen the same unit reads about 2 to 4 dB higher at 1 m.
9. **The strongest quieting lever belongs to the filter team.** At fixed flow, every 30% cut in system pressure is worth about 3 dB and 30% of the power. Request 110 to 120 Pa or less at 5 L/s with a clean filter (170 Pa or less when loaded). Dropping Normal from 5 to 4 L/s on the same system curve is worth 3.4 dB [HIGH calc].
10. **Heat:** mainstream fans are rated to 70 C, so a "70 C exhaust" leaves no margin. Bearing life is not the constraint (about 180 h of running per year). The constraints are the rated limit, condensation at start-up, and heat soak when the fan stops over a hot pan. Specify 85 C, ball bearings with wide-temperature grease, coated electronics, back-vane cooling of the motor, and a firmware run-on that reserves battery for cool-down.
11. **The system curve is not settled, and it decides the wheel width.** K03 derives a flatter curve than the one in my brief: 6.0 actual L/s at 92 Pa clean and 137 Pa loaded at Normal. On that curve the same 80 mm wheel wants an exit width of 10.5 to 11 mm instead of 7 to 8 mm and turns at about 3,700 RPM at Normal; the predicted installed level is about 39 dBA clean and 42.5 dBA loaded; and a 7530 "HH" reaches about 5.6 L/s (section 5.4) [MED calc]. Measure the real curve before freezing the wheel.
12. **Acoustic traps specific to this product:** the glass dome and pan act as a soundboard and a resonant cavity (rim-flexing "bell" modes of the glass from a few hundred hertz upward, air modes at about 690 to 1,560 Hz, a Helmholtz mode at roughly 100 to 240 Hz with the air-wash annulus as the neck) [MED calc for the air modes, LOW for the glass]. Avoid nine blades with three-fold symmetric features, a rear-only outlet without a proper collector, single-phase motors, and long uniform thin slots.

---

# PART A — FAN SELECTION

## 1. The duty

### 1.1 Operating points and the provisional system curve

The first two points in the brief are fitted exactly (two coefficients, two points), and the third then comes out at 256 Pa rather than the brief's "about 250" [corrected by auditor: the earlier text said all three were fitted exactly], by a mixed laminar-plus-turbulent law, which is what a pleated filter (laminar, dp proportional to Q) in series with slots and orifices (turbulent, dp proportional to Q squared) gives:

**dp_sys = 21.67 Q + 1.667 Q^2** (dp in Pa, Q in L/s) [HIGH calc; the three input points themselves are provisional]

| Mode | Q (L/s) | Q (CFM) | dp clean (Pa) | Air power (W) | dp with loaded filter, x1.35 (Pa) | Air power loaded (W) |
|---|---|---|---|---|---|---|
| Low | 3.0 | 6.4 | 80 | 0.24 | 108 | 0.32 |
| Normal | 5.0 | 10.6 | 150 | 0.75 | 203 | 1.01 |
| Boost | 7.5 | 15.9 | 256 | 1.92 | 346 | 2.59 |

The x1.35 loading factor is my placeholder for an end-of-life cartridge; the filter team owns the real value. All later operating points are computed on this curve, so they shift when the curve does. Section 5 gives the fan data in a form that can be re-solved in minutes.

### 1.2 Hot, humid exhaust changes the numbers

At 70 C the air is 15% less dense and 13% more viscous than at 20 C [HIGH]. The fan's pressure at a given speed falls with density, while the laminar part of the filter resistance rises with viscosity. For the same volumetric flow:

| Fan inlet temperature | Density ratio | Viscosity ratio | Extra fan speed needed | Shaft power vs cold |
|---|---|---|---|---|
| 20 C | 1.00 | 1.00 | 0 | 1.00 |
| 50 C | 0.91 | 1.08 | +6 to 7% | x1.07 to 1.12 |
| 70 C | 0.85 | 1.13 | +10 to 12% | x1.13 to 1.21 |
| 85 C | 0.82 | 1.16 | +13 to 16% | x1.17 to 1.27 |

[HIGH calc on the provisional curve.] Size the motor and the top speed for the hot case. A closed-loop RPM controller set from cold-bench data will deliver roughly 10% less volumetric flow when hot unless the set-points are raised with temperature, and the mass flow is a further 15% lower because of the density.

**[Auditor note]** The table holds *volumetric* flow. If the 3 / 5 / 7.5 L/s duty is really a standard or mass flow (K03 converts it to 3.9 / 6.0 / 8.7 actual L/s at the fan), then at 70 C on this curve the fan must deliver about 17% more volume against about 28% more pressure. That is about 1.5 times the cold air power: roughly 4.3 W at Normal and 10 W at Boost at the report's own efficiencies, before the efficiency range of section 2.5 is applied. The brief must say whether its flows are actual or standard. Until it does, every power, RPM and noise figure computed on the provisional curve (sections 2.5, 5.3, 10.3 and 16) is a cold-air figure.

---

## 2. The ideal fan from first principles

### 2.1 Cordier sizing

Dimensionless specific speed and specific diameter, with Y = dp_total / rho:

- Ns = omega * sqrt(Q) / Y^0.75
- Ds = D * Y^0.25 / sqrt(Q)

The Cordier line of best-efficiency machines, in the curve fit I recall from Wright's fluid machinery text [MED]: Ns = 3.25 Ds^-1.126 for Ds above 2.84 (radial machines) and Ns = 9.0 Ds^-2.103 below it (axial machines).

Fan total pressure taken as 1.2 x static (exit velocity pressure and internal loss), air at 1.20 kg/m3:

| Wheel diameter | Low: RPM | Normal: RPM | Boost: RPM | Tip speed L / N / B (m/s) | Ns at Normal |
|---|---|---|---|---|---|
| 75 mm | 3,100 | 4,300 | 5,600 | 12.2 / 16.9 / 22.0 | 0.74 |
| **80 mm** | **2,880** | **4,000** | **5,200** | **12.1 / 16.7 / 21.8** | **0.69** |
| 85 mm | 2,690 | 3,730 | 4,860 | 12.0 / 16.6 / 21.6 | 0.65 |
| 90 mm | 2,520 | 3,500 | 4,560 | 11.9 / 16.5 / 21.5 | 0.60 |
| 100 mm | 2,240 | 3,110 | 4,050 | 11.7 / 16.3 / 21.2 | 0.54 |

[MED calc.] Reading: the required tip speed is nearly independent of diameter (about 12 / 17 / 22 m/s). Diameter only trades RPM against size. Ns of 0.5 to 0.8 is the home of narrow backward-curved radial wheels.

The Cordier line assumes a well-diffused machine. A small scroll-less wheel in a puck throws away most of its exit velocity pressure, so the practical numbers are 10 to 20% higher in speed. A velocity-triangle check on a concrete wheel (section 2.4) gives **4,500 to 5,000 RPM at Normal and 6,100 to 6,800 RPM at Boost for an 80 to 82 mm wheel** [MED calc]. I use 4,500 / 6,130 RPM as the optimized-design target in the tables that follow.

### 2.2 Why not an axial, mixed-flow or high-pressure machine

Holding the Normal duty and walking along the Cordier line:

| Ns | Machine type | Diameter | RPM | Tip speed |
|---|---|---|---|---|
| 0.3 | narrow high-pressure radial | 168 mm | 1,740 | 15.2 m/s |
| 0.5 | radial | 107 mm | 2,890 | 16.1 m/s |
| **0.7** | **radial, backward-curved** | **79 mm** | **4,050** | **16.8 m/s** |
| 1.0 | radial / mixed boundary | 58 mm | 5,790 | 17.4 m/s |
| 1.5 | mixed flow | 47 mm | 8,680 | 21.5 m/s |
| 2.0 | mixed flow | 41 mm | 11,580 | 25.0 m/s |
| 3.0 | axial | 34 mm | 17,370 | 31.0 m/s |
| 4.0 | axial | 30 mm | 23,150 | 36.0 m/s |

[MED calc.] Sound power rises with roughly the fifth to sixth power of tip speed, so an axial solution starts about 13 dB behind (50 log (31 / 16.8)) and puts its blade tone at 2 kHz or above. Off-the-shelf examples of that class are the 40 x 28 mm server fans, which are rated at roughly 55 to 63 dBA [LOW]. A larger axial fan (60 or 80 mm) would sit at 10 to 15% of its free-air flow, far inside its stall dip. Mixed-flow fans of 40 to 50 mm are not catalog items. **Radial is the right family.**

**CPAP-type and other high-pressure micro blowers** (for example the 70 mm "7040" class: about 24 V, 20,000 to 40,000 RPM, 4 to 7 kPa shut-off, roughly 15 to 20 m3/h free flow, 40 to 80 W, 60 dBA or more, $25 to $90) [LOW for the specific figures]: their specific speed is about 0.3 to 0.4 at about 30,000 RPM, designed for pressures 20 to 40 times ours. Flow scales with speed, so slowing one down to our pressure leaves 1 to 2 L/s. Reaching 5 L/s needs nearly full speed, with a high-pitched whine and tens of watts. Reject.

### 2.3 Forward-curved versus backward-curved, in numbers

Pressure coefficient psi = dp_static / (rho u^2 / 2), u = tip speed.

| Wheel type | psi at shut-off | psi near best efficiency | Tip speed for 150 Pa | Overall efficiency at this size | Needs a scroll |
|---|---|---|---|---|---|
| Forward-curved in scroll (5015 to 9733 blowers) | 1.5 to 2.2 [MED calc from catalog data] | 0.9 to 1.3 | 14 to 17 m/s | about 7 to 11% [MED calc, corrected by auditor from 10 to 14%] | Yes. 60 to 70% of the wheel's output is velocity pressure that only a scroll recovers |
| Backward-curved, scroll-less | about 1.0 [MED] | 0.55 to 0.70 [MED calc] | 19 to 21 m/s | 22 to 30% [MED] | No. Most of the rise is static at the wheel exit |
| Axial | 0.25 to 0.35 | 0.15 to 0.25 | 30 m/s or more | 15 to 30% | No |

At equal tip speed and diameter a backward-curved wheel is roughly 9 dB quieter than a forward-curved one, but it needs about 25 to 35% more tip speed for the same pressure, which costs 5 to 6 dB back. At equal duty the net advantage is about 3 dB, plus a less rumbly spectrum [MED calc, section 10]. The decisive advantages of backward-curved for PanHalo are different ones:

- about half the electrical power for the same air power;
- no scroll, so the package is round, flat and symmetric, with a natural 360-degree outlet and no scroll tongue to generate a blade-passing tone;
- a stable curve with no stall dip in the working range, and motor power that does not run away if the filter is removed;
- a few large blades that tolerate a grease film, where the 30 to 60 small blades of a forward-curved wheel clog and lose flow.

### 2.4 A concrete starting wheel (for the printed prototype and as an RFQ reference)

| Parameter | Value | Note |
|---|---|---|
| Outer diameter D2 | 82 mm | 80 to 85 acceptable |
| Blade leading-edge diameter D1 | 46 mm | D1/D2 = 0.56 |
| Inlet eye (shroud bore) | 46 to 48 mm | stationary bellmouth overlaps into it |
| Blade width at inlet b1 | 10 mm | |
| Blade width at exit b2 | 7.5 mm | tapered shroud keeps meridional velocity roughly constant |
| Exit blade angle (from tangent) | 40 degrees, backward | 35 to 50 is the sensible range |
| Inlet blade angle | 22 to 25 degrees | flow angle 17.7 degrees at Normal plus incidence and blockage allowance |
| Blade shape | single circular arc, radius about 56 mm, 1.0 to 1.2 mm thick, rounded leading edge | thin cambered plates beat thick aerofoils at chord Reynolds number about 2e4 [HIGH] |
| Blade count | 7 for the printed prototype, 11 for a moulded production wheel | prime numbers; see section 11.4 |
| Shroud | closed (rotating shroud), 0.5 to 0.8 mm running gap to the inlet ring with 2 to 3 mm overlap | |

Velocity triangles at Normal (5 L/s, 4,500 RPM): u2 = 19.3 m/s, u1 = 10.8 m/s, meridional velocity 3.5 m/s at inlet and 2.6 m/s at exit. With Stodola slip, c_u2/u2 = 0.55 (7 blades), 0.62 (9) or 0.66 (11). Euler total pressure 247 / 276 / 294 Pa. Exit velocity pressure 72 / 89 / 101 Pa. With 70% hydraulic efficiency and 30% recovery of the exit velocity pressure in a vaneless radial gap, static rise is about 122 / 131 / 136 Pa [MED calc]. So a first hand-designed wheel will need about 4,700 to 5,000 RPM for 150 Pa; an optimized one (steeper exit angle, more blades, better diffusion) can meet 4,500.

Machine Reynolds number u2 D2 / nu is 0.7e5 to 1.4e5, blade-chord Reynolds number 2e4 to 3e4, tip Mach number 0.04 to 0.075 [HIGH calc]. Centrifugal stress is negligible: rho_material u^2 is about 0.7 MPa at Boost [HIGH calc].

**Do not print the wheel in PLA or PETG.** PETG softens near 75 to 80 C, which is the exhaust temperature. Use ASA or ABS, polycarbonate, a filled nylon, or outsourced MJF/SLS PA12 [HIGH].

### 2.5 Efficiency, power, torque, runtime

Assumed for a good 80 mm wheel: aerodynamic (total-to-static) efficiency 38 to 40% (range 30 to 48%); motor plus drive 55% at Low, 65% at Normal, 70% at Boost [MED].

| Mode | Air power (W) | Shaft power (W) | Electrical (W) | Overall efficiency | Shaft torque (mN.m) | Runtime on a 10 Wh cell |
|---|---|---|---|---|---|---|
| Low, 3 L/s | 0.24 | 0.63 | 1.2 | 21% | 1.9 | 5.8 h |
| Normal, 5 L/s | 0.75 | 1.9 | 2.9 | 26% | 4.0 | 2.5 h |
| Boost, 7.5 L/s | 1.92 | 4.8 | 6.9 | 28% | 7.5 | 1.1 h |
| Normal, loaded filter | 1.01 | 2.5 | 3.8 | 27% | 4.8 | 2.0 h |
| Boost, loaded filter | 2.59 | 6.5 | 9.0 | 29% | 9.4 | below 1 h |

[MED calc. Runtime assumes 90% usable energy, 88% converter efficiency and 0.25 W for electronics and LEDs.] The provisional "2 to 5 W Normal, up to about 8 W Boost" budget is right for a backward-curved fan and only for one. Boost with a loaded filter breaks 8 W; cap the electrical power in firmware and accept about 7 L/s at end of filter life.

**[Auditor note]** The 38 to 40% aerodynamic and 65 to 70% motor-plus-drive figures are the optimistic end for an 80 mm wheel at a machine Reynolds number near 1e5 and a 2 to 5 W brushless drive. At 20% overall the table becomes about 1.2 / 3.75 / 9.6 W at Low / Normal / Boost, and Boost with a clean filter then exceeds the 8 W budget. Carry 18 to 28% overall as the range until the mule is measured.

The same duty with a forward-curved scroll blower at about 7 to 11% overall: 2.2 to 3.4 W at Low, 7 to 11 W at Normal, 17 to 27 W at Boost [MED calc; corrected by auditor from "10 to 14%: 1.7 to 2.4 / 5.4 to 7.5 / 14 to 19 W". The report's own data give 7 to 9%: the 7530 "H" at 3.2 L/s and 87 Pa is 0.28 W of air for about 4 W, and the "HH" at 4.45 L/s and 129 Pa is 0.57 W for 6 to 7 W].

### 2.6 Fan laws for scaling

For one fan on a fixed, purely quadratic system [HIGH]:

- flow proportional to n; pressure proportional to rho n^2; power proportional to rho n^3
- between geometrically similar fans: flow proportional to n D^3; pressure to rho n^2 D^2; power to rho n^3 D^5
- sound power level change = 50 log (n2/n1) + 70 log (D2/D1) (AMCA fan sound law [HIGH]; measured small fans show 50 to 55 for the speed term)

Rule of thumb around Normal: plus or minus 10% speed gives plus or minus 10% flow, 21% pressure, 33% power and about 2.1 dB.

Because the PanHalo system curve has a large laminar term, flow is not exactly proportional to speed. Solving the model fan of section 5 on the provisional curve gives speed ratios of 0.70 (Low) and 1.36 (Boost) relative to Normal, with the fan sitting at 43%, 50% and 55% of its free-air flow in the three modes. That is a narrow, healthy band just on the low-flow side of best efficiency (about 55 to 57% of free air).

### 2.7 Sensitivity: what the system team can buy with pressure and flow

Change in sound level and power at Normal, from L = constant + 10 log Q + 20 log dp:

| Change | Sound level | Air power |
|---|---|---|
| 5 L/s at 200 Pa (loaded filter, flow held) | +2.5 dB | 1.00 W |
| 5 L/s at 150 Pa (reference) | 0 | 0.75 W |
| 5 L/s at 120 Pa | -1.9 dB | 0.60 W |
| 5 L/s at 100 Pa | -3.5 dB | 0.50 W |
| 5 L/s at 75 Pa | -6.0 dB | 0.38 W |
| 4.5 L/s on the same system curve (131 Pa) | -1.6 dB | 0.59 W |
| 4.0 L/s on the same system curve (113 Pa) | -3.4 dB | 0.45 W |
| 3.0 L/s (Low) | -7.7 dB | 0.24 W |
| 7.5 L/s (Boost) | +6.4 dB | 1.92 W |

[HIGH calc on the stated law; the law itself is MED.]

---

## 3. What the V1 blower is, and why it choked

### 3.1 Identification

Advertised: 12 V, 0.25 A, 3 W, 3,300 RPM, 18.5 CFM (8.73 L/s) free air, 12.35 mmH2O (121 Pa) shut-off, 48 dBA.

Shut-off pressure and speed fix the wheel diameter once the shut-off pressure coefficient is known. From recalled tier-1 data, forward-curved scroll blowers have psi at shut-off of about 1.8 (50 mm frame), 1.9 to 2.2 (75 mm frame) and 1.5 to 1.8 (97 mm frame) [MED calc]. Then:

| Assumed psi at shut-off | Tip speed for 121 Pa | Wheel diameter at 3,300 RPM |
|---|---|---|
| 2.0 | 10.0 m/s | 58 mm |
| 1.76 | 10.7 m/s | 62 mm |
| 1.5 | 11.6 m/s | 67 mm |
| 1.2 (a poor design) | 13.0 m/s | 75 mm |

A 58 to 67 mm wheel at 3 W is the **75 x 75 x 30 mm "7530" frame** (wheel about 60 mm), one of the commonest blower sizes on Amazon. A 97 x 33 mm frame (wheel 71 to 76 mm) at 3,300 RPM would make about 160 Pa and draw about 8 W, and a 97 x 94 mm body does not fit the "5 inch or less" module the earlier chats describe. The advertised 18.5 CFM is 30 to 50% above what a tier-1 7530 delivers at that speed (I recall 12.4 CFM at 3,400 RPM for the Delta equivalent [MED]), which is normal optimism for a generic listing. The one item that does not fit is the "inlet about 60 mm" note in the chat summary; on a 7530 that is the wheel diameter, not the inlet opening. **Measure the frame; if it is 75 x 75 x 30 mm the question is closed.**

Peak air power of this blower, from its curve: about 0.33 W at 4.75 L/s and 70 Pa, which is 11% of its 3 W input [MED calc].

### 3.2 The V1 system and the operating point

Flow path: 16 holes of 5 mm in 3 mm polycarbonate, then the 95 mm stack (20-mesh screen, 4 mm 40 PPI foam, 3 mm "100 micron" polyester pad, 2 mm carbon sheet), then the blower, then the radial slots in the housing.

- Hole area 16 x 19.6 = 314 mm2. With a discharge coefficient of 0.70 (thickness/diameter 0.6): dp = (rho/2) (Q / (0.70 x 314 mm2))^2.
- Effective filter face about 57 cm2 (80% of a 95 mm disc).
- Pad: Davies' fibrous-filter relation, dp = mu v t 64 a^1.5 (1 + 56 a^3) / df^2 [HIGH for the relation], with solidity a = 0.10, fibre diameter 25 micron, thickness 3 mm: 186 Pa per m/s of face velocity (range 73 to 600 for 30 micron / 0.07 to 20 micron / 0.15) [LOW for the pad's actual properties].
- Carbon sheet about 40 Pa per m/s [LOW]. Foam and screen are negligible (under 1 Pa).

Solving against the blower curve (advertised end points, typical forward-curved shape):

| Case | Through-flow | Share of advertised free air | Fan pressure | Where the pressure goes |
|---|---|---|---|---|
| Central estimate | **1.67 L/s (3.5 CFM)** | **19%** | 106 Pa | holes 35 Pa, pad 55, carbon 12, slots 4 |
| Open pad, Cd 0.8 | 2.3 L/s (5.0 CFM) | 27% | 99 Pa | holes 52, pad 30, carbon 8, slots 7 |
| Dense pad, Cd 0.62 | 0.9 L/s (1.8 CFM) | 10% | 113 Pa | holes 12, pad 91, carbon 9 |
| Central, plus rim leakage equal to the hole area | 2.0 L/s (4.3 CFM) | 23% | 102 Pa | holes 15, pad 67, carbon 14, slots 6 |

[MED calc.] Using a realistic free-air flow (about 6 L/s) instead of the advertised one changes the answer by less than 0.1 L/s, because the curve is nearly flat near shut-off.

What it would take to push real flow through the V1 path: **245 Pa at 3 L/s and about 550 Pa at 5 L/s** (2.7 W of air power) [MED calc]. The holes alone need 112 Pa at 3 L/s and 310 Pa at 5 L/s. The blower's shut-off pressure is 121 Pa. No speed setting could have rescued V1; the path had to open up, which V2 does.

### 3.3 Why "choked" is the right word: the stall region

A forward-curved wheel has its pressure peak at roughly 35 to 45% of free-air flow. To the left of the peak the blade passages are partly separated and the inlet recirculates; the curve flattens or dips, and low-frequency broadband noise rises by typically 3 to 6 dB compared with the best-efficiency point at the same speed [MED]. V1 sat at 10 to 27% of free air. Three more things made it loud for the little it delivered:

- the catalog 48 dBA is for free air; a forward-curved motor is unloaded at low flow and speeds up, so the installed speed was probably above 3,300 RPM;
- the blower inlet sat close above the filter stack, giving distorted inflow;
- air crossed sharp 5 mm holes at about 5 to 9 m/s, where a hole-tone Strouhal number of 0.25 to 0.35 on the 3 mm thickness gives 450 to 1,050 Hz, on top of the first acoustic modes of the pan cavity at about 700 Hz (section 12). I cannot confirm a whistle without a spectrum, but the conditions for one were present [LOW].

### 3.4 Can the V1 blower be reused?

On the provisional V2 system curve it would deliver about 3.3 L/s at 89 Pa if the advertised figures are honest, and about 2.9 to 3.2 L/s if it is a typical 7530 [MED calc]. That is the V2 Low point and nothing more. It is adequate for the first low-flow experiments and for the "scrappy" motor-donor experiment in section 8.1.

---

## 4. Fan technology survey and candidates

### 4.1 Forward-curved scroll blowers by frame size (12 V versions)

Class-typical ranges are [MED]. Individual part numbers are leads from memory and are [LOW] unless stated; none has been checked against a current catalog. All of these are rated -10 to +70 C, and I recall no catalog scroll blower in these sizes rated to 85 C [MED].

| Frame (mm) | Lead part numbers | Wheel | RPM | Free air | Shut-off | Power | Noise at 1 m | Mass | Price each |
|---|---|---|---|---|---|---|---|---|---|
| 50 x 50 x 15 ("5015") | Delta BFB0512HH; Sunon MF50151V1-1000U-A99; NMB BM5115; generic WINSINN / GDSTIME | 42 mm | 5,000-6,500 | 4.2-5.6 CFM (2.0-2.6 L/s) | 100-190 Pa | 1.2-3.8 W | 37-45 dBA | 25-30 g | $2-4 generic, $8-12 tier-1 |
| 60 x 60 x 15 ("6015") | Sunon MF60151V1; NMB BM6015 | 50 mm | 4,000-5,500 | 5-7 CFM (2.4-3.3 L/s) | 70-130 Pa | 1.2-2.4 W | 36-43 dBA | 30-40 g | $3-10 |
| 60 x 60 x 25 / 28 ("6025", "6028") | Sunon MF60251V1; NMB BM6025-04W; generic 6028 | 50 mm | 4,000-5,500 | 7-11 CFM (3.3-5.2 L/s) | 130-260 Pa | 2-4.5 W | 40-48 dBA | 45-60 g | $4-14 |
| 75 x 75 x 15 ("7515") | generic GDSTIME / Wathai | 60 mm | 2,800-3,500 | 7-10 CFM (3.3-4.7 L/s) | 80-140 Pa | 2-3 W | 38-44 dBA | 50-60 g | $6-10 |
| 75 x 75 x 30 ("7530") | Delta BFB0712H, BFB0712HH; Sunon PMB1275PNB1-AY; Sanyo Denki 109BF12HC2; NMB BG0703; Orion ODB7530-12HB; generic GDSTIME / Wathai | 60 mm | 3,300-4,300 | 12.4-15.6 CFM (5.8-7.4 L/s) | 150-250 Pa | 4.3-8.4 W | 43.5-49.5 dBA | 75-95 g | $9-13 generic, $14-22 tier-1 |
| 80 to 85 mm frames ("8025", "8530") | none recalled with confidence | — | — | — | — | — | — | — | rare; the industry steps from 75/76 mm to 97 mm [LOW] |
| 97 x 94 x 33 ("9733") | Delta BFB1012L / M / H / VH / EH; Sunon PMB1297PYB1-AY; Sanyo Denki 109BM12GC2 and high-static 9BMB12P2K01; NMB BG0903, BG1002; Orion ODB9733-12HB | 71-76 mm | 2,400-5,100 | 21-45 CFM (10-21 L/s) | 85-380 Pa (high-static types 780-1,000 Pa [LOW]) | 3.5-30 W | 42-59 dBA | 150-190 g | $11-15 generic, $18-35 tier-1, $35-60 high-static |
| 120 x 120 x 32 ("12032") | Delta BFB1212H / VH; Sunon PMB1212PLB1-A; generic Wathai / GDSTIME | 98 mm | 2,400-3,300 | 38-55 CFM (18-26 L/s) | 180-350 Pa | 8-24 W | 48-57 dBA | 250-310 g | $13-17 generic, $25-45 tier-1 |

Bearings and life: Delta "BFB" and NMB "BG/BM" are ball-bearing types, typically 50,000 to 70,000 h L10 at 40 C [MED]. Sunon "MF" types use the MagLev/Vapo bearing (any orientation, about 50,000 h at 40 C, 70 C limit) [MED]. Generic Amazon blowers are sold as "sleeve/hydraulic" (about 30,000 h at 25 C claimed) or "dual ball" (50,000 h claimed) [MED]. PWM and tach: tier-1 parts exist as 2-wire, 3-wire (tach) and 4-wire (PWM plus tach) variants with different suffixes; most generic blowers are 2-wire and are speed-controlled by supply voltage (roughly 6 to 12 V) [MED].

AC Infinity: I recall no small 12 V scroll blower in their range, which is axial and inline [MED]. Other makers with equivalent frames, all to be verified: AVC (BA-series blowers, mostly OEM supply to consoles and graphics cards), Nidec (Gamma series), Mechatronics (B5015, B7530, B9733 lines), ADDA, and CUI Devices / Same Sky (CBM series) [LOW]. Delta's BUB prefix denotes its sleeve-type blowers and Sunon's EF / EB prefixes other MagLev fan and blower lines [LOW].

**Recalled grade data for the two most relevant Delta families.** The H rows are direct recall. Rows marked LOW were filled in from the H row with the fan laws and partial recall, so they are consistent by construction and need the datasheet.

| Part | RPM | Free air, CFM (L/s) | Shut-off, inH2O (Pa) | Rated current (power) | Noise | Confidence |
|---|---|---|---|---|---|---|
| BFB0712H | 3,400 | 12.36 (5.83) | 0.611 (152) | 0.36 A (4.3 W) | 43.5 dBA | MED |
| BFB0712HH | 4,300 | 15.63 (7.38) | about 1.0 (250) | about 0.70 A (8.4 W) | 49.5 dBA | MED |
| BFB1012L | 2,400 | about 21 (10.0) | about 0.34 (85) | about 0.3 A | about 42 dBA | LOW |
| BFB1012M | 3,000 | about 26.6 (12.6) | about 0.53 (132) | about 0.5 A | about 47 dBA | LOW |
| BFB1012H | 3,600 | 31.9 (15.05) | 0.76 (189) | about 0.9 A (10.8 W) | 51 dBA | MED |
| BFB1012VH | 4,200 | about 37 (17.5) | about 1.03 (257) | about 1.4 A (17 W) | about 54.5 dBA | LOW |
| BFB1012EH | 5,100 | about 45 (21.3) | about 1.5 (379) | about 2.5 A (30 W) | about 58.6 dBA | LOW |
| BFB0512HH | 6,000 | 5.25 (2.48) | 0.756 (188) | 0.32 A (3.8 W) | 44.5 dBA | LOW |

A cross-check that supports these recollections: between the H and HH grades of the 7530, flow scales as speed (12.36 x 4300/3400 = 15.63), pressure as speed squared (0.611 x 1.60 = 0.98), current as speed cubed (0.36 x 2.02 = 0.73 A) and noise as 50 log (43.5 + 5.1 = 48.6). All four match. [Auditor note: this is weak evidence. The HH shut-off and current are themselves "about" figures and may have been recalled through the same fan laws, so the agreement may be circular. Different speed grades also use different windings, so current need not follow n^3. Treat the HH row as unverified (VERIFY-NEXT item 1).]

### 4.2 Backward-curved motorized impellers and radial fans

| Type | Leads | Size | Recalled data | Confidence |
|---|---|---|---|---|
| ebm-papst DC radial impellers (no housing) | RER 100-25/12-class, RER 101-36/18, RER 125-19/12, RER 160-28/12; flat REF 100-11/12 | 100 mm diameter and up | 100 x 25 mm class: 12 or 24 V, about 5 W, about 3,000 RPM, about 90 m3/h (25 L/s) free air, 150-190 Pa shut-off, -20 to +60/70 C, ball bearings, $50-90 | LOW |
| ebm-papst radial blowers with housing | RG 90-18/12 N (about 40 m3/h), RG 125-19/12 N (about 70-80 m3/h), RG 160-28/12 N; RL 48-19/12, RL 65-21/12, RL 90-18/12; flat RLF 35-8/12 N and RLF 100-11/12 (about 127 x 127 x 25 mm) | 51 to 220 mm housings | 12 V, 2-12 W, roughly 2,500-3,000 RPM in the larger sizes | LOW |
| Sanyo Denki San Ace centrifugal fans | 100 x 25 mm class and larger, mostly 24 / 48 V | 100 mm and up | pressure class 150-300 Pa in the smallest size | LOW |
| Chinese EC backward-curved "plug" fans | sold as "BC 100x25", "BC 120x25/32", "BC 133", 12 or 24 V | 100 to 133 mm | 3,000-5,500 RPM, 60-150 m3/h free air, 150-400 Pa, 5-20 W, PWM and FG common, $8-18 single piece, 1 to 3 weeks | LOW to MED |
| Automotive seat-ventilation blowers | ebm-papst RLF 100 family; aftermarket "seat cooling fan / seat blower" parts | about 100 mm x 20-25 mm, 12 V | built to push a few L/s through 100-200 Pa of cushion; cabin-quiet; -40 to +85 C automotive rating; $15-40 as spare parts, no public curves | LOW |

Why a catalog 100 mm backward-curved wheel is not the answer for production: its free-air capacity (about 25 L/s) is five times our Normal flow, so we would run it at about 20% of free air, well left of its best-efficiency point (45 to 55%). It works and it is stable, and because the curve is flat there it reaches 150 Pa at only about 3,050 RPM. But efficiency is roughly half of peak (4 to 6 W at Normal, 9 to 12 W at Boost [LOW calc]) and part-load stall noise appears. The wheel we want has the same diameter class but a third of the width.

### 4.3 Other fan families considered

| Family | Verdict | Reason |
|---|---|---|
| High-static axial, 40 x 28 mm server type | Reject | Needs about 11,000 RPM at Normal and 15,000 at Boost; 52 to 59 dBA with tones near 1.5 to 2 kHz; 8 to 18 W [LOW calc] |
| Axial 60 to 80 mm, 25 to 38 mm thick | Reject | 5 L/s is 10 to 15% of free air, inside the stall dip; shut-off pressure of 25 mm types is below 150 Pa |
| Mixed flow, 40 to 50 mm | Reject for now | Not a catalog item at this size; 9,000 to 12,000 RPM |
| CPAP / "7040" high-pressure blowers | Reject | Section 2.2 |
| Robot-vacuum fan modules | Reject | 2 kPa class at 15,000 RPM or more; at our pressure they deliver about 3 L/s |
| Graphics-card and console blower wheels (65 to 90 mm radial, 12 V, 4-wire PWM, $10-20 as spares) | Experiment only | Right diameter and electronics, but the wheels expect the card's shroud as a scroll and there are no curves [LOW] |
| Cross-flow (tangential) | Reject | 20 to 50 Pa class |
| Several small blowers in parallel (for example 3 x 5015) | Reject | At 150 Pa each delivers about 0.7 L/s; total 2 L/s |

### 4.4 Scoring against the requirement

"Fits" means inside a round puck of 110 to 120 mm with 20 to 30 mm for the fan. Flows are on the provisional system curve, clean filter. Bare noise is the catalog free-air figure scaled by 50 log of speed (free field, 1 m); for the custom wheel it is the estimate of section 10.3.

| Option | Flow at 100% rated speed | Normal 5 L/s reachable | Boost 7.5 L/s reachable | Est. electrical W, Normal / Boost | Fits | Bare noise at Normal | Verdict |
|---|---|---|---|---|---|---|---|
| 5015 | 2.0 L/s | no (needs 13,600 RPM) | no | — | yes | — | reject |
| 6025 / 6028 | 2.7 L/s | no (7,900 RPM) | no | — | yes | — | reject |
| 7515 | 2.4 L/s | no (5,850 RPM) | no | — | yes | — | reject |
| 7530 "H" (V1 class) | 3.2 L/s | no (4,760 RPM) | no | 4 at 3.2 L/s | yes, 106 mm diagonal, 30 mm tall | 43 dBA at 3.2 L/s | Low mode only |
| 7530 "HH" | 4.45 L/s | marginal (4,720 RPM, 10% over rated) | no (6,560 RPM) | 6-7 at 4.45 L/s | yes, as above | 49-50 dBA at 4.45 L/s | prototype fallback |
| 9733 H / VH / EH | 4.9 / 6.1 / 8.0 L/s | yes at 3,640 RPM | yes at 4,860 RPM (EH grade) | 7 / 16-17 | no, 135 mm diagonal | 51 / 58 dBA | bench tool |
| 12032 | 6.5 L/s | yes at 2,430 RPM | yes at 3,230 RPM | 5 / 12 | no, 170 mm diagonal | 48 / 54 dBA plus stall noise | no |
| COTS backward-curved 100 x 25 | 4.9 L/s at 3,000 RPM | yes at 3,060 RPM | yes at 4,030 RPM if the part allows it | 4-6 / 9-12 | needs a 130 mm puck | 46 / 52 dBA | optional mule |
| **Custom backward-curved 80-85 mm** | **5.0 L/s at 4,500 RPM** | **yes** | **yes at 6,130 RPM** | **2.9 / 6.9** | **yes, about 22 mm tall** | **45-48 / 52-55 dBA** | **production choice** |
| Axial 40 x 28 | 6.2 L/s at 13,000 RPM | yes at 11,100 RPM | yes at 15,000 RPM | 8 / 18 | yes | 52 / 59 dBA, tonal | reject |

[MED calc for the Delta-based rows, LOW for the others.]

---

## 5. P-Q data for curve fitting

### 5.1 How the tables were built, and how good they are

I do not have digitized datasheet curves. Each table is the recalled free-air flow and shut-off pressure at rated speed, combined with a normalized curve shape typical of the fan type. **Expect errors of 15 to 25% in the mid-range.** Replace with digitized datasheet curves as soon as web access returns (section 19).

Normalized shapes, x = Q / Q_free-air, y = dp / dp_shut-off:

| Type | Points (x, y) | Polynomial fit (maximum error) |
|---|---|---|
| Forward-curved scroll blower | (0, 1.00) (0.15, 0.90) (0.30, 0.80) (0.45, 0.68) (0.60, 0.52) (0.75, 0.34) (0.90, 0.14) (1.00, 0) | y = 1 - 0.535 x - 0.415 x^2 - 0.049 x^3 (0.010) |
| Backward-curved, scroll-less | (0, 1.00) (0.20, 0.93) (0.40, 0.80) (0.50, 0.71) (0.60, 0.60) (0.80, 0.33) (1.00, 0) | y = 1 - 0.170 x - 0.830 x^2 (0.003) |
| High-static axial | (0, 1.00) (0.15, 0.80) (0.30, 0.62) (0.40, 0.58) (0.50, 0.56) (0.60, 0.50) (0.80, 0.28) (1.00, 0) | use the points; the stall dip does not fit a low-order polynomial |

Maximum air power occurs at x = 0.54 (forward-curved), 0.57 (backward-curved) and 0.60 (axial), where x times y is 0.315, 0.361 and 0.300.

To use at another speed n: **dp(Q, n) = dp_so (n/n0)^2 y( Q / (Q_fa n/n0) )**. For another air density multiply dp by rho / 1.20.

### 5.2 Tables (Q in L/s, dp in Pa, at the rated speed shown)

| # | Fan | Rated RPM | Point 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5015, Delta BFB0512HH class | 6,000 | 0, 188 | 0.37, 169 | 0.74, 150 | 1.12, 128 | 1.49, 98 | 1.86, 64 | 2.23, 26 | 2.48, 0 | LOW |
| 2 | 6025, class-typical | 4,800 | 0, 170 | 0.60, 153 | 1.20, 136 | 1.80, 116 | 2.40, 88 | 3.00, 58 | 3.60, 24 | 4.00, 0 | LOW |
| 3 | 7515, class-typical | 3,300 | 0, 110 | 0.63, 99 | 1.26, 88 | 1.89, 75 | 2.52, 57 | 3.15, 37 | 3.78, 15 | 4.20, 0 | LOW |
| 4 | 7530 "H", Delta BFB0712H | 3,400 | 0, 152 | 0.87, 137 | 1.75, 122 | 2.62, 103 | 3.50, 79 | 4.37, 52 | 5.25, 21 | 5.83, 0 | MED |
| 5 | 7530 "HH", Delta BFB0712HH | 4,300 | 0, 250 | 1.11, 225 | 2.21, 200 | 3.32, 170 | 4.43, 130 | 5.54, 85 | 6.64, 35 | 7.38, 0 | MED |
| 6 | V1 blower, as advertised | 3,300 | 0, 121 | 1.31, 109 | 2.62, 97 | 3.93, 82 | 5.24, 63 | 6.55, 41 | 7.86, 17 | 8.73, 0 | MED for shut-off, LOW for flow |
| 7 | 9733 "H", Delta BFB1012H | 3,600 | 0, 189 | 2.26, 170 | 4.51, 151 | 6.77, 129 | 9.03, 98 | 11.29, 64 | 13.55, 26 | 15.05, 0 | MED |
| 8 | 9733 "VH", Delta BFB1012VH | 4,200 | 0, 257 | 2.62, 231 | 5.25, 206 | 7.88, 175 | 10.50, 134 | 13.12, 87 | 15.75, 36 | 17.50, 0 | LOW |
| 9 | 9733 "EH", Delta BFB1012EH | 5,100 | 0, 379 | 3.19, 341 | 6.39, 303 | 9.59, 258 | 12.78, 197 | 15.98, 129 | 19.17, 53 | 21.30, 0 | LOW |
| 10 | 12032 "H", Delta BFB1212H class | 2,900 | 0, 260 | 3.30, 234 | 6.60, 208 | 9.90, 177 | 13.20, 135 | 16.50, 88 | 19.80, 36 | 22.00, 0 | LOW |
| 11 | Backward-curved 100 x 25 plug fan, COTS class | 3,000 | 0, 155 | 5.0, 144 | 10.0, 124 | 12.5, 110 | 15.0, 93 | 20.0, 51 | 25.0, 0 | — | LOW |
| 12 | **Custom backward-curved 80 mm, design target** | 4,500 | 0, 211 | 2.0, 196 | 4.0, 169 | 5.0, 150 | 6.0, 127 | 8.0, 70 | 10.0, 0 | — | target, not data |
| 13 | Axial 40 x 28 server fan, class | 13,000 | 0, 366 | 1.74, 293 | 3.48, 227 | 4.64, 212 | 5.80, 205 | 6.96, 183 | 9.28, 102 | 11.6, 0 | LOW |

Row 12 corresponds to psi = 0.99 at shut-off and 0.70 at the design point, and a free-air flow coefficient of 0.106 (based on wheel disc area and tip speed), typical of a narrow backward-curved wheel with exit width about 10% of diameter.

### 5.3 Results the systems team will want first

Flow available at fixed back-pressure, rated speed (L/s):

| # | Fan | at 100 Pa | at 150 Pa | at 200 Pa |
|---|---|---|---|---|
| 1 | 5015 | 1.5 | 0.8 | 0 |
| 2 | 6025 | 2.1 | 0.7 | 0 |
| 3 | 7515 | 0.6 | 0 | 0 |
| 4 | 7530 "H" | 2.7 | 0.1 | 0 |
| 5 | 7530 "HH" | 5.2 | 3.9 | 2.2 |
| 6 | V1 as advertised | 2.3 | 0 | 0 |
| 7 | 9733 "H" | 8.9 | 4.6 | 0 |
| 8 | 9733 "VH" | 12.4 | 9.5 | 5.7 |
| 9 | 9733 "EH" | 17.2 | 15.0 | 12.6 |
| 10 | 12032 "H" | 15.7 | 12.0 | 7.4 |
| 11 | Backward-curved 100 x 25 at 3,000 RPM | 14.0 | 2.3 | 0 |
| 12 | Custom backward-curved 80 at 4,500 RPM | 6.9 | 5.0 | 1.5 |
| 13 | Axial 40 x 28 at 13,000 RPM | 9.3 | 7.9 | 6.1 |

Operating point on the provisional V2 system curve at rated speed, and the speed each fan would need for the three duty points:

| # | Fan | Clean filter | Loaded filter (x1.35) | RPM for Low / Normal / Boost | Share of free-air flow at Normal | Implied bare noise L / N / B (dBA at 1 m) |
|---|---|---|---|---|---|---|
| 4 | 7530 "H" | 3.2 L/s at 87 Pa | 2.8 L/s at 99 Pa | 3,230 / 4,760 / 6,610 | 0.61 | 42 / 51 / 58 |
| 5 | 7530 "HH" | 4.45 L/s at 129 Pa | 3.9 L/s at 149 Pa | 3,200 / 4,720 / 6,560 | 0.62 | 43 / 51.5 / 59 |
| 6 | V1 as advertised | 3.3 L/s at 89 Pa | 2.7 L/s at 96 Pa | 3,100 / 4,400 / 5,950 | 0.43 | 47 / 54 / 61 |
| 7-9 | 9733 family | 4.9 / 6.1 / 8.0 L/s | 4.1 / 5.1 / 6.7 L/s | 2,600 / 3,640 / 4,860 | 0.33 | 44 / 51 / 58 |
| 10 | 12032 "H" | 6.5 L/s at 209 Pa | 5.3 L/s at 218 Pa | 1,750 / 2,430 / 3,230 | 0.27 | 41 / 48 / 54 |
| 11 | Backward-curved 100 x 25 | 4.85 L/s at 144 Pa | 3.9 L/s at 147 Pa | 2,220 / 3,060 / 4,030 | 0.20 | 39.5 / 46 / 52 [LOW] |
| 12 | Custom backward-curved 80 | 5.0 L/s at 150 Pa | 4.2 L/s at 164 Pa | 3,150 / 4,500 / 6,130 | 0.50 | see section 10 |
| 13 | Axial 40 x 28 | 6.2 L/s at 198 Pa | 5.1 L/s at 209 Pa | 8,000 / 11,100 / 15,000 | 0.50 | 45 / 52 / 59 |

[MED calc for rows 4, 5, 7; LOW for the rest.]

Two things to notice. First, every conventional fan, whatever its size, lands within about 3 dB of 51 dBA when it is run at the speed that delivers Normal. That is the duty law of section 10 showing through. Second, the 9733 and 12032 reach the duty only at 27 to 33% of free air, which for a forward-curved wheel is the stall side of the pressure peak; their real noise there is higher than the scaled catalog figure.

### 5.4 Cross-check against the K03 system curve

K03 (emissions and airflow, written in parallel with this report) builds the system curve from the bottom up in its section 3.10, and it works in actual hot volumetric flow at the fan: 3.9 / 6.0 / 8.7 L/s for 3 / 5 / 7.5 standard L/s. Its "optimised" layout with a 70 Pa cartridge needs 49 / 92 / 162 Pa clean and 79 / 137 / 227 Pa loaded; the layout "as drawn" needs 59 / 117 / 215 Pa clean. Fitted here: dp = 7.42 Q + 1.319 Q^2 (optimised, clean), 15.47 Q + 1.227 Q^2 (optimised, loaded) and 7.01 Q + 2.082 Q^2 (as drawn, clean). Compared with the provisional curve in my brief this is more flow at less pressure: similar air power, higher specific speed.

| Fan | At rated speed on the K03 optimised clean curve | RPM for 3.9 / 6.0 / 8.7 L/s, clean | Same, loaded | Comment |
|---|---|---|---|---|
| 7530 "H" | 4.25 L/s at 55 Pa | 3,150 / 4,610 / 6,490 | 3,560 / 5,050 / 6,930 | Low only |
| 7530 "HH" | 5.6 L/s at 83 Pa | 3,130 / 4,590 / 6,450 | 3,530 / 5,010 / 6,880 | 93% of Normal when clean, 5.0 L/s when loaded |
| 9733 "H" | 7.2 L/s at 122 Pa | 2,190 / 3,080 / 4,220 | 2,670 / 3,610 / 4,760 | works at 43 to 49% of free air, close to its best point; Boost needs the VH grade |
| Custom backward-curved 80 mm, narrow (row 12, exit width about 8 mm) | 6.7 L/s at 108 Pa | 2,850 / 4,110 / 5,710 | 3,340 / 4,620 / 6,230 | sits at 62 to 69% of free air: too narrow for this curve |
| Custom backward-curved 80 mm, wide (exit width about 10.5 to 11 mm; free air 10.9 L/s and shut-off 140 Pa at 3,670 RPM) | 6.0 L/s at 92 Pa | 2,590 / 3,670 / 5,040 | 3,120 / 4,240 / 5,630 | matched: 51 to 58% of free air |

[MED calc.] Predicted installed level by the method of section 10, and electrical power at 26% overall efficiency:

| K03 case | Low | Normal | Boost | Electrical W, L / N / B |
|---|---|---|---|---|
| Optimised, clean | 32 dBA | 39 dBA | 46 dBA | 0.7 / 2.1 / 5.4 |
| Optimised, loaded | 36 dBA | 42.5 dBA | 48.5 dBA | 1.2 / 3.2 / 7.6 |
| As drawn, clean | 33 dBA | 41 dBA | 48 dBA | 0.9 / 2.7 / 7.2 |

Each level carries the same uncertainty of about plus or minus 3 dB as the figures in section 16.

What follows from the comparison:

1. **The fan family does not change, the wheel width does.** Exit width 7 to 8 mm suits the curve in my brief; 10.5 to 11 mm suits the K03 curve, at about 3,700 RPM for Normal instead of 4,500. Freeze the wheel only after the system curve has been measured on the bench (section 8.1, rank 3).
2. **The prototype options improve on the K03 curve.** A 7530 "HH" delivers about 5.6 L/s with a clean cartridge, and a 9733 "H" runs near its best-efficiency point.
3. **Reconciling the noise estimates.** K03's hand-off figure of 47 to 51 dBA at Normal is for a bare catalog-grade blower on a table. My catalog law gives the same for that case (48 dBA free-field rating, plus 3 dB for the table, minus about 3 dB for running at best efficiency rather than in free air). The installed prediction is lower because it credits a backward-curved wheel (about 3 dB), containment of the inlet side (3 dB) and a lined outlet (3 to 6 dB): 36 to 43 dBA clean and 40 to 46 dBA loaded at K03's Normal. On that curve the 45 dBA target has real margin with a clean cartridge. K03's main conclusion stands: cartridge face area is the lever for both noise and power.

---

## 6. The fan in 60 to 75 C filtered exhaust

### 6.1 Ratings

| Fan class | Typical operating range | Confidence |
|---|---|---|
| DC scroll blowers and axial fans, ball bearing | -10 to +70 C | MED to HIGH |
| Same, sleeve bearing | -10 to +60 or +70 C | MED |
| Sunon MagLev / Vapo | -10 to +70 C | MED |
| Sanyo Denki "wide temperature range" axial fans | -40 to +85 C | MED |
| Automotive blowers (seat, cabin sensor, battery cooling) | -40 to +85 C or higher | MED |
| A catalog 75 mm scroll blower rated to 85 C | none recalled | MED |

An exhaust "at or below about 70 C" therefore sits exactly on the limit of everything in a catalog. For production, 85 C must be written into the custom specification. For prototypes, a 70 C part is fine for the hours involved; watch the fan-inlet thermistor.

### 6.2 Life is not the constraint

- Rule: grease and electrolytic-capacitor life halve for every 10 to 15 K of temperature rise [MED to HIGH].
- A ball-bearing fan rated 70,000 h L10 at 40 C gives roughly 8,700 to 17,500 h at 70 C and 3,100 to 8,700 h at 85 C [MED calc].
- Use: 30 min per cook, one cook a day, is 183 h per year and about 900 h in five years. Three cooks a day for five years is 2,700 h.
- A 105 C / 2,000 h capacitor lasts about 16,000 h at 75 C [HIGH calc].

Sleeve bearings fail this application for a different reason: with a vertical shaft, heat and storage in any orientation, the oil migrates out. Use two ball bearings.

### 6.3 What actually matters at temperature

| Item | Risk | Specification |
|---|---|---|
| Driver IC and Hall sensor | thermal shutdown (junction about 150 C); fine at 85 C ambient with 20 to 30 K self-heating | 105 C or 125 C grade parts; firmware derate above 85 C |
| Bearing grease | bleed and oxidation | wide-temperature urea or ester grease of the Multemp SRL type (about -40 to +150 C) [MED]; spring preload |
| Magnet | bonded NdFeB loses about 0.1% of flux per K reversibly; irreversible loss starts above roughly 100 to 120 C depending on grade [MED] | ferrite or a 120 C-plus bonded grade |
| Plastics | ABS and PC/ABS frames of cheap blowers creep above 80 to 90 C | PBT-GF30, PA66-GF30 or PPS for wheel and base, UL 94 V-0 |
| Lead wires | common PVC hook-up wire is rated 80 C [MED] | 105 C or 125 C wire, or a board connector with no flying leads |
| Capacitors on the fan board | electrolytic dry-out | ceramic or polymer, or 105 / 125 C electrolytics |
| Condensation | the first minute of a cook pushes warm humid air through a cold puck; boiling water under the dome raises the dew point above 60 C | conformal coat or pot the fan board; shielded bearings; a drain path so water cannot pool on the motor; target IPX4 behaviour for the puck |
| Grease film | whatever passes the filter condenses on the first cool surface, which is the wheel | few large blades, smooth surfaces, tool-free access to wipe the wheel and plenum (section 17) |

### 6.4 Heat soak is the worst case

If the fan stops while the dome sits on a hot pan (battery flat, user switches off, fault), the air under the dome goes to 100 to 150 C and rises through the cartridge into the puck by buoyancy. The wheel, motor, liner, board and eventually the cell soak towards that temperature. Requirements that follow:

- non-operating survival of the fan at 105 to 120 C for 30 minutes as an explicit specification line;
- firmware run-on at Low until the exhaust thermistor falls below about 45 to 50 C;
- a battery reserve for that run-on: 1 Wh (10% of the cell) is about 35 to 40 minutes at Low, once the 88% converter and the 0.25 W electronics load are included (1 / (1.15 / 0.88 + 0.25) h) [corrected by auditor from "about 50 minutes"];
- tach supervision: a stalled or missing tach signal while the exhaust is hot must raise a visible alarm, because the product has then become an ordinary hot lid.

### 6.5 Keeping the motor out of the hot stream

| Option | How | Cost | Verdict |
|---|---|---|---|
| A. Motor behind the back plate | In a scroll-less backward-curved motorized impeller the stator and bearings sit in a pocket inside the hub, on the closed side of the wheel. The main stream never passes over them | none | baseline |
| B. Back vanes (pump-out vanes) | 6 to 8 low radial ribs on the rear face of the back plate, in a 2.5 to 3 mm gap, pump 0.3 to 0.8 L/s of room air from the electronics bay, through holes near the shaft, across the stator and bearing, and out into the exhaust annulus | about 3 to 6% of shaft power [LOW] | **recommended**. The motor, board and battery bay are flushed with room air whenever the fan turns, and the bay is held slightly below room pressure, so fumes cannot enter it. This is the air-fryer and oven-fan principle (a cool-side fan on the same shaft) [HIGH that the practice is standard] |
| C. Motor above the deck, shaft through | An ordinary brushless motor sits in the cool bay and drives an overhung wheel through a labyrinth in the deck | 15 to 30 mm of extra height | good for the prototype mule and for split sourcing (section 8.2) |
| D. Fan upstream, blowing room air into the dome | Fan lives in cool clean air | puts the dome above room pressure, so every leak blows smoke out | reject |
| E. Ejector driven by a clean-air fan | No moving part in the exhaust | jet pumps are 10 to 25% efficient; four to ten times the power | reject |

---

## 7. A custom fan from a Chinese OEM

### 7.1 What is normal in this trade

[MED: typical figures from industry practice; every one needs a quotation.]

| Item | Typical |
|---|---|
| Who | Tier-1 makers (Delta, Sunon, NMB, Nidec, Sanyo Denki, ebm-papst) customize from about 5,000 to 10,000 pieces. Second- and third-tier Shenzhen / Dongguan / Ningbo makers, including the companies behind the Amazon brands, take 500 to 1,000 pieces and sometimes 200 to 300 at a surcharge [LOW for any specific company] |
| Semi-custom (existing wheel and motor; new winding, speed, connector, lead length, PWM curve, label) | no tooling; samples in 2 to 4 weeks; MOQ 300 to 500 |
| New impeller | one injection tool, $2,500 to $6,000. A closed (shrouded) wheel needs either a two-piece design welded ultrasonically or a more complex tool. T1 samples 30 to 45 days after drawing approval |
| Motor | adapted from an existing stator and rotor platform; NRE zero to $3,000 |
| Unit price, 12 V, 5 to 8 W, two ball bearings, PWM and tach | $3.50 to $6.50 at 1,000 to 3,000 pieces; $2.80 to $4.50 at 10,000 or more. Add about $0.30 to $0.60 for coating to IP55 and about $0.50 for the 85 C grade |
| Mass-production lead time | 4 to 6 weeks after sample approval |
| Engineering samples before tooling | 20 to 50 pieces with machined, printed or soft-tooled wheels at $15 to $40 each plus a sample fee of a few hundred dollars |

### 7.2 Draft specification to send with an RFQ

| Line | Requirement |
|---|---|
| Type | Scroll-less backward-curved motorized impeller, external-rotor brushless motor on the back-plate side, single axial inlet, 360-degree radial discharge into the customer's housing |
| Envelope | Wheel outer diameter 80 to 85 mm; overall height including motor 22 mm or less with an 8 mm exit width, 25 mm or less with an 11 mm exit width; mass 70 g or less |
| Duty, air at 20 C and 1.20 kg/m3, measured in the customer's reference housing on an AMCA 210 / ISO 5801 chamber | To be frozen after the system curve is measured. Candidate A (curve of the brief): 5.0 L/s at 150 Pa static at 4,500 RPM or less; 7.5 L/s at 260 Pa at 6,200 RPM or less; 3.0 L/s at 80 Pa; free air 10 L/s or more and shut-off 210 Pa or more at 4,500 RPM. Candidate B (K03 curve): 6.0 L/s at 92 Pa at 3,700 RPM or less, 6.0 L/s at 137 Pa at 4,300 RPM or less, 8.7 L/s at 227 Pa at 5,700 RPM or less |
| Electrical | Production rail per K08: 5 V (4.5 to 5.5 V), 4-wire, up to 1.6 A at Boost; confirm the driver's current rating. 12 V nominal (9 to 13.2 V) is acceptable for the first samples. Quote also a version for direct single-cell operation (3.0 to 4.2 V). Input 3.2 W or less at Normal and 8 W or less at Boost. Soft start, locked-rotor protection with auto-restart, reverse-polarity protection |
| Drive | Three-phase, sinusoidal (180-degree) commutation. PWM input at 25 kHz, 3.3 V logic compatible, defined stop at 0%. Tach output, two pulses per revolution, open collector. Closed-loop speed preferred |
| Acoustics | Sound power per ISO 10302-1 at the Normal duty point, in the reference housing. Target LpA 45 dBA or less at 1 m free field for the bare fan; no prominent discrete tone per ECMA-74 Annex D at any speed from 2,500 to 6,500 RPM |
| Balance | Residual unbalance 0.12 g.mm or less (ISO 21940-11 grade G2.5 at 6,000 RPM for a 30 g rotor) |
| Bearings | Two shielded ball bearings, wide-temperature grease, spring preload; shaft vertical, either end up |
| Environment | Operating -10 to +85 C at the fan; storage and non-operating soak to 120 C for 30 minutes; 95% RH with condensation events; cooking-oil vapour |
| Protection | Board conformally coated or potted; target IP54 or better for the motor |
| Materials | Wheel and base PBT-GF30, PA66-GF30 or PPS, UL 94 V-0; no odour or visible outgassing at 85 C; RoHS and REACH declarations |
| Life | L10 of 20,000 h or more at 70 C |
| Safety | UL-recognized component (UL 507) or equivalent file; insulation class B or better |
| Validation | 1,000 h powered at 85 C and 85% RH; 500 thermal cycles -20 to +100 C non-operating; 10,000 start-stop cycles; 1 m drop in the product housing |

### 7.3 Voltage, as an interface note for the power team

K08 (battery and electronics) recommends a 5 V fan rail from a synchronous boost converter and a 5 V 4-wire fan for production, with a 12 V fan accepted only on the hand-built prototype. The fan specification above follows that. Either way, one cell must supply up to 9 W at 3.0 to 3.3 V, which is roughly 3.3 A of input current. The small hobby boost modules built on 2 A-switch converters are good for Normal (about 3.4 W in) and not for Boost [MED]. For production, ask the fan maker for the 5 V winding (1.6 A at 8 W, which is above what most catalog 5 V fan drivers carry) and, as an alternative, a direct single-cell winding with its own closed-loop speed control. Handheld fans and cordless vacuums show that single-cell brushless drives at this power are routine. It removes a converter (roughly 10% of the energy and under a dollar of parts), at the price of 2.5 to 3 A phase currents.

---

## 8. Recommendations

### 8.1 Prototype: top three

**Rank 1 — printed backward-curved wheel on an off-the-shelf brushless motor (the architecture-true mule).** This is the only route that tests the round scroll-less plenum, the 360-degree slot and the real acoustics now.

| Part | Choice | Notes | Cost |
|---|---|---|---|
| Wheel | Geometry of section 2.4, closed shroud, 7 blades | MJF or SLS PA12 from a print bureau is best (heat, balance, finish). At home: ASA, ABS or PC. Not PLA or PETG | $15-30 outsourced [MED] |
| Drive option A, quickest mechanically | Small low-Kv outrunner (2212 size, 920 to 1,000 KV) with a 20 to 30 A hobby ESC on 2S or 3S; servo-pulse throttle from a microcontroller; a reflective optical tachometer | The rotor bell bolts straight to a printed hub. Huge torque margin. Sensorless six-step drive adds some whine, so this is for aerodynamics, not the final sound | $15-25 [MED] |
| Drive option B, most representative | The hub motor of a two-ball-bearing 4-wire PWM axial fan with its blades cut away, wheel bonded over the rotor cup. A 60 x 25 mm high-speed grade (Delta AFB0612EH class: 12 V, about 0.5 A, about 6,800 RPM [LOW]) or an 80 x 25 / 80 x 38 mm high-speed grade | Keeps the fan's own driver, PWM input and tach. The cup (27 to 40 mm) sits inside the blade ring as the hub, as in every commercial motorized impeller. Expect Normal comfortably and most of Boost | $8-15 [LOW] |
| Drive option C, no purchase | The V1 blower's own motor: cut the forward-curved blades off its rotor and bond the printed ring to the remaining disc | A 3 W motor; expect Low to nearly Normal | $0 |
| Balancing | Single-plane, trial-mass method with a phone accelerometer or by listening; target about 0.2 g.mm | A few milligrams of tape at the rim is the right order of magnitude | — |
| Housing | Round plenum per the checklist in section 15 | Printed in ASA or PC | — |

Expected result with a first-cut wheel: Normal at 4,700 to 5,000 RPM for 3 to 4 W [MED calc].

**Rank 2 — a 7530 "HH"-grade blower inside the puck (fallback and benchmark).** Delta BFB0712HH or a generic two-ball-bearing 7530 rated 0.5 A or more (GDSTIME, Wathai). It gives about 4.4 L/s on the design curve at full speed for 6 to 7 W, and Low at about 74% speed. It fits a 110 to 116 mm puck (106 mm diagonal) but needs 30 mm of height, a 10 mm inlet gap and a duct from its rectangular outlet to a rear slot. Use it to validate capture, moisture and temperatures if the printed wheel slips, and as the A/B reference for noise. $9 to $22 [MED].

**Rank 3 — a 97 x 33 mm high-static PWM blower as a bench suction source (buy this first).** Delta BFB1012VH / EH in a 4-wire variant, or the Sanyo Denki 9BMB12P2K01 [LOW for exact variants]. Mounted outside the lid on a 50 mm hose with a 12 V 3 A supply and a 25 kHz PWM signal, it will pull 3 to 8 L/s through the real dome, basket and cartridge. With a pressure tap under the puck this measures the true system curve and lets every capture, moisture and temperature test be run at a known flow before any product fan exists. $20 to $55.

Optional: a catalog or AliExpress 100 x 25 mm backward-curved 12 V fan in a temporary 130 mm puck. It needs no impeller work and proves the scroll-less plenum and slot, at the wrong wheel width.

**A minimal fan test rig.** Flow: a printed nozzle or orifice in a 50 mm tube with a Sensirion SDP810-class differential pressure sensor (the 125 Pa and 500 Pa versions; about $30 to $40 each [MED]). Calibrate it by timing the filling of a thin plastic bag of known volume: a 50 L bag fills in 10 s at 5 L/s [HIGH]. Pressure: a second sensor between the plenum and the room. Speed: the fan's tach, or the blade-passing line in a phone spectrum app divided by the blade count.

### 8.2 Production: top three approaches

| Rank | Approach | When | Cost and terms | Risk |
|---|---|---|---|---|
| 1 | **Custom scroll-less backward-curved motorized impeller from a fan OEM**, per section 7.2 | Kickstarter volume and after | Tooling $2,500-6,000; $4-7 each at 1,000 to 3,000; 8 to 12 weeks to T1 [MED] | Vendor selection; acoustic acceptance must be written into the specification and tested in our housing |
| 2 | **Semi-custom or split sourcing for the pilot and the 200 to 300 run.** Either an OEM's existing 85 to 100 mm backward-curved or flat seat-vent platform with a narrowed wheel, or a catalog brushless motor with integrated driver above the deck (option C of section 6.5) carrying our own wheel, printed in MJF PA12 or soft-tooled | 25 to 300 units | $8-15 per fan set; no hard tooling; each printed wheel must be balanced [LOW] | Balancing labour; unit-to-unit variation in noise |
| 3 | **Catalog 7530 forward-curved scroll blower** (Delta, Sunon, NMB), rear exhaust | Only if schedule forces it | $6-10 at volume [LOW] | About 2.5 to 3.5 times the power [corrected by auditor from "twice"], a bigger cell, 30 mm height, square body in a round puck, 70 C rating, no Boost |

Budget line for the bill of materials: fan $4 to $7, acoustic liner $0.20 to $0.40, three soft mounts $0.15 to $0.30 [LOW].

---

# PART B — ACOUSTICS

## 9. Where small-fan noise comes from

| Mechanism | Signature | Where it appears in PanHalo | Control |
|---|---|---|---|
| Blade-passing tone: blades cutting a non-uniform flow field (scroll tongue, struts, a one-sided outlet, distorted inflow) | Discrete tone at blade count x shaft rate, plus harmonics | 370 to 1,120 Hz depending on blade count and mode (table in 11.4) | No tongue, no struts near the wheel, symmetric plenum, clean inflow, sensible blade and feature counts |
| Turbulence ingestion (leading-edge noise) | Broadband, 300 Hz to 3 kHz | Inflow through the cartridge and inlet plenum | Bellmouth, inlet clearance, nothing bluff upstream within half an eye diameter |
| Blade self-noise: boundary layer, trailing edge, separation | Broadband, rises steeply away from best efficiency | The wheel | Run at 85 to 115% of best-efficiency flow; thin blades with clean trailing edges |
| Stall and recirculation | Low-frequency rumble, sometimes a slow beat or surge | Any forward-curved or axial fan throttled too far (V1) | Match the fan to the system; backward-curved wheel |
| Shroud-gap leakage and recirculation | Broadband and narrow-band humps | Gap between rotating shroud and inlet ring | 0.5 to 0.8 mm gap with 2 to 3 mm overlap |
| Flow noise of the exits and inlets | Broadband hiss; negligible below about 10 m/s | Exhaust slot at 3 to 5 m/s, air-wash gap at 3 to 5 m/s | Keep velocities at or below 5 m/s |
| Flow-excited whistles: edge tones, hole tones, cavity tones, vortex shedding | Pure tones that appear and jump with flow | Thin uniform slots, sharp holes in series, ribs in swirl flow, gaps exposed to the swirl | Section 12 |
| Motor electromagnetic forces | Hum at multiples of electrical frequency; whine at the PWM frequency if it is audible | Single-phase motors pulse torque at 4 x shaft rate for a 4-pole design: 210 / 300 / 410 Hz at Low / Normal / Boost | Three-phase sinusoidal drive; PWM at 25 kHz or above |
| Unbalance | Force at shaft rate: 52 / 75 / 102 Hz | Carried into the puck, the glass and the pan | Balance to G2.5; soft mounts |
| Bearings | Broadband rumble, ticking | Audible at Low when aerodynamic noise is small | Preloaded quality ball bearings |
| Structure-borne radiation | Whatever is fed in, re-radiated by large surfaces | The dome and pan are a 300 mm soundboard with very low damping | Two-stage isolation (fan to puck, puck to collar) |

At tip Mach numbers of 0.04 to 0.075 the sources are compact dipoles. Theory gives sound power proportional to the sixth power of velocity; measured small fans follow the fifth to five-and-a-half power, which is the origin of the 50 log rule [HIGH].

---

## 10. Predicting the level

### 10.1 The laws

1. **Speed and size, same fan family** (AMCA fan sound law) [HIGH]: change in sound power level = 50 log (n2/n1) + 70 log (D2/D1). Small fans measure 50 to 55 on the speed term.
2. **Duty law** (the form used in VDI 2081 and in most HVAC handbooks) [MED]: Lw = Lw_spec + 10 log Q + 20 log dp_total. With Q in m3/s and dp in Pa, Lw_spec is about 37 dB, plus or minus 4, for industrial fans working near best efficiency. The message is that sound power depends on what the fan is asked to do far more than on its type or size.
3. **Loss correction for small, inefficient fans** (Regenscheit's observation that sound power tracks loss power) [MED]: add 10 log [ ((1 - eta)/eta) / ((1 - 0.7)/0.7) ], where eta is aerodynamic efficiency. That is +8.9 dB at 23% (a small forward-curved blower) and +5.4 dB at 40% (a good small backward-curved wheel).
4. **ASHRAE specific sound power method** (older handbook editions) [MED]: per octave band, Lw = Kw + 10 log (Q / 0.472 L/s) + 20 log (dp / 249 Pa) + off-peak correction, with a blade-frequency increment added in one band. Kw recalled for 63 Hz to 8 kHz: backward-curved under 0.9 m: 45, 45, 43, 39, 34, 28, 24, 19 (increment 3 dB); forward-curved: 53, 53, 43, 36, 36, 31, 26, 21 (increment 2 dB); values are for inlet or outlet alone. The off-peak correction is 0 at 90 to 100% of peak efficiency, +3 at 85 to 89%, +6 at 75 to 84%, +9 at 65 to 74%, +12 at 55 to 64%. The method was built on large fans and later withdrawn in favour of manufacturers' data.
5. **Tip-speed form for scroll blowers**, calibrated here on recalled Delta data [MED calc]: LpA(1 m, free air) = 51 + 50 log (u / 14 m/s) + 20 log (D / 76 mm). It reproduces the 50 mm, 75 mm and 97 mm frames within 1.5 dB.

### 10.2 Calibration against recalled catalog data

Catalog noise is measured in free field, 1 m from the inlet, with the fan in free air. Take the best-efficiency duty as half the free-air flow at 0.6 of the shut-off pressure:

| Blower | Duty at best efficiency | 10 log Q[L/s] + 20 log dp[Pa] | Catalog dBA | Difference K | VDI form plus loss correction (23%), A-weighted, at 1 m |
|---|---|---|---|---|---|
| Delta BFB0512HH (5015) | 1.24 L/s, 113 Pa | 42.0 | 44.5 | +2.5 | 43.6 |
| Delta BFB0712H (7530) | 2.92 L/s, 91 Pa | 43.8 | 43.5 | -0.3 | 45.5 |
| Delta BFB0712HH (7530) | 3.69 L/s, 150 Pa | 49.2 | 49.5 | +0.3 | 50.8 |
| Delta BFB1012H (9733) | 7.53 L/s, 113 Pa | 49.9 | 51.0 | +1.1 | 51.5 |
| V1 generic, as advertised | 4.37 L/s, 73 Pa | 43.6 | 48.0 | +4.4 | 45.3 |

[MED calc.] So, for catalog-grade forward-curved blowers: **LpA(1 m, bare, free air rating) = 1 + 10 log Q[L/s] + 20 log dp[Pa], within about 2 dB**. Two largely independent routes (the empirical fit and the VDI form with a loss correction) agree, which is the main reason I trust the prediction below more than any single recalled number. The V1 blower's 48 dBA is 3 to 4 dB noisier than a tier-1 part doing the same job.

### 10.3 The methods applied to the PanHalo duty (bare fan, 1 m, free field)

| Method | Low (3 L/s, 80 Pa) | Normal (5 L/s, 150 Pa) | Boost (7.5 L/s, 256 Pa) | Comment |
|---|---|---|---|---|
| Duty law calibrated on catalog scroll blowers (free-air rating) | 44 | 51.5 | 58 | What a perfectly sized catalog forward-curved blower would be rated |
| Same, corrected to best-efficiency operation (-2 to -4) and backward-curved (-3) | 37-39 | 44.5-46.5 | 51-53 | My central estimate for a good custom wheel |
| VDI form + loss correction, backward-curved at 40% | 41 | 49 | 55 | Upper estimate |
| ASHRAE specific sound power, inlet plus outlet, at peak efficiency | 33.5 | 41 | 47 | Lower estimate; known to under-predict small fans |
| **Adopted: bare backward-curved wheel, free field (spherical)** | **38 (35-41)** | **45.5 (42-49)** | **52 (49-55)** | |
| Same on a table (hemispherical, +3 dB) | 41 | 48.5 | 55 | |

[MED calc.] Relative steps are firmer than absolute levels: Low is 7.7 dB below Normal and Boost 6.4 to 6.7 dB above it by both the duty law and the 50 log speed law.

### 10.4 From bare fan to installed product

| Step | Effect at Normal | Basis |
|---|---|---|
| Bare backward-curved wheel on a table at 1 m | 48.5 dBA (45 to 52) | 10.3 |
| Inlet-side sound contained. It must cross the carbon and pleated media, then leave the dome through the air-wash gap. With about 15 cm2 of opening against about 150 cm2 of equivalent absorption inside the dome, roughly 10% of that sound power escapes | -3 dB (half of the total power is removed) | [MED calc] |
| Lined, line-of-sight-free exhaust path, 30 mm long | -3 to -6 dBA | section 11.6 |
| Residual casing and structure-borne radiation | +0 to +2 dB | judgement |
| **Installed, table-top, hemi-free field, 1 m** | **42.5 dBA, range 40 to 46** | |

Applying the mode steps: **Low 35 (32 to 38), Normal 42.5 (40 to 46), Boost 49 (47 to 53) dBA**. At Low the floor is set by motor and bearing noise at about 30 to 33 dBA. If the controller holds flow as the filter loads, add 2.5 dB at end of filter life; if it holds speed, the level stays constant and flow falls about 15%.

In a real kitchen with hard surfaces (room constant about 15 m2), the reading at 1 m is about 4 dB above the hemi-free-field value, and at the cook's ear at 0.6 m about 2 dB more than that [MED calc]. So a unit that honestly measures 43 dBA in a quiet absorbent room will read 47 to 49 dBA on the phone of a reviewer standing at the stove. State the measurement condition every time.

### 10.5 Cross-checks against real products

- **Enclosed filter-fan products.** A compact HEPA purifier of the Levoit Core 300 class moves about 66 L/s on high at a claimed 50 dBA; a Coway AP-1512HH class about 110 L/s at about 54 dBA [MED]. If their filter pressure is about 80 Pa [LOW], the catalog-blower law predicts 57 and 59.5 dBA, so the finished products sit 6 to 7 dB below it. Applying the same margin to our duty gives 37 / 45 / 51 dBA for Low / Normal / Boost, the upper half of my range, without a dedicated exhaust silencer.
- **Catalog blowers.** A 7530 "HH" at full speed on our system curve is at 4.45 L/s and 129 Pa and is rated 49.5 dBA bare in free air.
- **AirHood.** If its wheel is about 110 mm [LOW], its fan at about 3,100 RPM has a tip speed near 18 m/s, the same as ours at Normal, and the product is quoted at 56 to 60 dBA on its lowest setting. A good 120 mm axial fan at that tip speed is about 44 to 46 dBA in free air [MED]. The 12 dB gap is installation: an open fan with turbulent inflow through a mesh and nothing contained. It is a warning about installation effects, not a predictor for an enclosed design.

### 10.6 A correction to the earlier reports

R01 and R02 argue that needing a tenth of an open hood's flow is "worth tens of dB" by 50 log of the flow ratio. That would hold only if pressure fell with the square of flow. PanHalo trades flow for filtration: its 150 Pa is several times what an open hood's fan works against. On the duty law, scaling AirHood's lowest setting to our Normal duty gives anything from 30 dBA to above 60 dBA depending on the pressure assumed for AirHood, so it constrains nothing. The enclosure wins for other reasons: the inlet side is contained, the outlet can be lined, and the flow is small enough that 150 Pa costs under a watt.

---

## 11. Design rules

### 11.1 Inlet

- Clear distance in front of a fan inlet: at least half an inlet diameter, a quarter as the hard minimum [HIGH as common practice]. The physical reason is the "curtain area": air reaching the eye sideways through a gap h needs pi D h to be no smaller than pi D^2 / 4, so h must be at least D/4.
- PanHalo is helped by the cartridge: air rises through the whole cartridge face rather than arriving from the side. For a 46 mm eye above a 90 mm cartridge face, the radial inflow velocity at the eye radius is 2.6 m/s with a 10 mm plenum at Normal, against 3.0 m/s axial velocity in the eye [HIGH calc]. **Minimum inlet plenum height 10 mm, preferred 12 to 15 mm.**
- Bellmouth on the stationary inlet ring: lip radius at least 10 to 15% of the eye diameter (5 to 7 mm for a 46 mm eye) [HIGH].
- Nothing bluff within half an eye diameter upstream. Cartridge support spokes at least 12 to 15 mm below the inlet ring, thin, and not three or nine in number (11.4).
- The pleat pack is a good flow straightener. Its jets and wakes have the scale of the pleat pitch and die out within about ten pitches, another reason for the 10 to 15 mm plenum.

### 11.2 Wheel and clearances

- Closed (shrouded) wheel. Open wheels leak over the blade tips and are noisier and less efficient at this size.
- Running gap between rotating shroud and inlet ring 0.5 to 0.8 mm, with the ring projecting 2 to 3 mm into the eye.
- Blade trailing edges thin and clean; no flash on the moulded part.
- Balance to 0.12 g.mm or better (11.7).

### 11.3 Discharge

- **Vaneless radial gap of at least 0.15 x wheel diameter (12 mm)** between the wheel rim and any wall, rib or lip. The flow leaves the wheel at about 12 to 14 degrees from tangential, at 11 to 13 m/s at Normal; the gap lets it slow by conservation of angular momentum (to 8 to 11 m/s at the outer wall) and recovers roughly 20 to 30 Pa [MED calc].
- Keep the plenum axisymmetric. A 360-degree slot gives the wheel a uniform back-pressure, so there is no once-per-revolution disturbance for the blades to cut.
- **A rear-only outlet breaks that symmetry.** It behaves like a scroll with no spiral: a strong blade-passing tone and a loss of efficiency. If the exhaust must leave at the rear, give the wheel a proper collector (a spiral whose area grows with angle, with a rounded cut-off set back 8 to 12% of the wheel diameter and slanted across at least one blade pitch), or keep the 360-degree plenum and block the front sector only downstream of a perforated or felt distribution ring.
- For scroll blowers in general: tongue clearance of 5 to 6% of wheel diameter maximizes pressure, 8 to 12% is the quiet choice, and a slanted or rounded tongue lowers the tone further [MED to HIGH].
- Slot velocity 3 m/s at Normal and at most 5 m/s at Boost. For a slot at 115 mm diameter that is a height of 4.6 mm [HIGH calc].
- No line of sight from outside to the wheel. This is an acoustic rule and a finger-safety rule at once.

### 11.4 Blade count and stationary features

A rotor with Z blades next to V equally spaced stationary features generates spinning pressure patterns with m = k Z - s V lobes at the k-th harmonic of the blade-passing frequency (Tyler and Sofrin) [HIGH]. In a thin annulus of mean diameter D_m a pattern with m lobes only propagates above f = m c / (pi D_m); for the puck (D_m about 100 mm) that is about 1.1 kHz for m = 1 and 2.2 kHz for m = 2 [HIGH calc]. The pattern m = 0 is a plane wave and always radiates.

- The rotor alone (m = Z) is cut off: good.
- **Worst case, m = 0: never let k Z = s V for small k and s.** Nine blades with three bosses, screws, ribs or bayonet lugs gives a plane wave at the fundamental. So do 6 or 12 blades with 3, 4 or 6 features. A twist-lock with three lugs near the flow is exactly this trap.
- **Acceptable, |m| = 1 with the tone below the 1.1 kHz cut-on:** 7 or 11 blades with three or four features. The pattern is evanescent in the annulus and decays by roughly 4 dB over a 30 mm path [MED calc]. With three lugs, 7 blades is the safer of the two, because an 11-blade wheel reaches 1,124 Hz at Boost.
- **Best, |m| of 2 or more at both the fundamental and the second harmonic:** 7 blades with 9 or 10 features; 11 blades with 8, 9 or 13.
- Better still, no features at all within 0.2 wheel diameters of the rim. With the motor on the back-plate side no struts cross the flow.
- Space unavoidable ribs unevenly and lean them along the swirl.

Blade-passing frequency (Hz) for the target fan:

| Blades | Low, 3,150 RPM | Normal, 4,500 RPM | Boost, 6,130 RPM | Second harmonic L / N / B |
|---|---|---|---|---|
| 7 | 368 | 525 | 715 | 735 / 1,050 / 1,430 |
| 9 | 472 | 675 | 920 | 945 / 1,350 / 1,840 |
| 11 | 578 | 825 | 1,124 | 1,155 / 1,650 / 2,250 |
| 13 | 682 | 975 | 1,328 | 1,365 / 1,950 / 2,655 |

Shaft rate: 52 / 75 / 102 Hz. Compare these lines with the resonances in section 12.1 when choosing the three speed set-points.

Uneven blade spacing (a few degrees of deliberate modulation) spreads the tone into sidebands and is common in automotive blowers. It is a refinement for the moulded wheel, not for the prototype.

### 11.5 Operating point

Noise at constant speed is lowest at 100 to 110% of best-efficiency flow and rises on both sides: typically 2 to 5 dB at free delivery and 3 to 6 dB or more near shut-off or stall [MED]. The target fan sits at 43 / 50 / 55% of free-air flow in the three modes, all just on the low-flow side of its best point (about 55 to 57%). A slightly narrower wheel (free-air flow 8.5 to 9 L/s at 4,500 RPM) would put Normal exactly on the best point; that is a refinement for the OEM. If the real system turns out more restrictive than the provisional curve, narrow the wheel rather than run a wide one throttled.

### 11.6 Silencing that fits in a puck

**Absorptive lining.** Sabine's lined-duct estimate, attenuation = 1.05 a^1.4 (P/S) L in dB, with a the absorption coefficient, P the lined perimeter, S the passage area and L the length in metres [MED]. For a 6 mm absorber on a hard backing I assume a = 0.10 / 0.25 / 0.55 / 0.85 at 0.5 / 1 / 2 / 4 kHz [LOW]:

| Passage, lined on both faces | 500 Hz | 1 kHz | 2 kHz | 4 kHz |
|---|---|---|---|---|
| 5 mm high, 30 mm long | 0.5 dB | 1.8 dB | 5.5 dB | 10.0 dB |
| 6 mm high, 30 mm long | 0.4 dB | 1.5 dB | 4.5 dB | 8.4 dB |
| 6 mm high, 40 mm long | 0.6 dB | 2.0 dB | 6.1 dB | 11.2 dB |
| 8 mm high, 40 mm long | 0.4 dB | 1.5 dB | 4.5 dB | 8.4 dB |

Reading: a thin liner removes hiss and takes 2 to 4 dBA off a fan spectrum centred between 0.5 and 2 kHz. With the reverberant build-up in the plenum damped and the line of sight blocked, 3 to 6 dBA in total is realistic. It does almost nothing to a 500 to 1,000 Hz tone, which must be prevented at the source.

**Reactive elements.** An expansion chamber gives at most 4.4 / 8.3 / 12.2 dB for area ratios of 3 / 5 / 8, and only around the frequency where its length is a quarter wavelength: 2.9 kHz for 30 mm, 1.7 kHz for 50 mm, 1.1 kHz for 80 mm [HIGH calc]. Broadband reactive silencing below 1 kHz does not fit. If one stubborn tone remains at the Normal speed, a small side-branch resonator can be tuned to it: a 20 cm3 cavity with a 5 mm round neck 4 mm long resonates near 600 Hz [MED calc].

**Cost in pressure.** Two right-angle turns and the slot exit at 3 m/s cost about 15 to 25 Pa at Normal [MED calc]. That is about +1 dB of fan noise in exchange for 3 to 6 dB of attenuation. Enlarging the passages for 2 m/s halves the cost.

**Liner material**, given that the puck is wiped rather than washed and sits above food:

| Material | Use temperature | Behaviour in warm, humid, slightly oily air | Verdict |
|---|---|---|---|
| Polyester (PET) acoustic felt, 4 to 6 mm, 500 to 1,000 g/m2 | about 120 to 150 C continuous [MED] | hydrophobic, washable, does not shed | **first choice**, as a snap-in ring |
| Open-cell melamine foam | far above our range [MED] | excellent absorber but friable (it is the "magic eraser" material) and soaks up water | avoid unless wrapped in thin film |
| Open-cell silicone foam | about 200 C [MED] | hydrophobic, durable, expensive | premium option |
| Polyurethane acoustic foam | about 80 to 110 C [MED] | hydrolyses and crumbles in warm humid air | avoid |

Face the liner with a fine PET mesh or a perforated sheet of at least 30% open area so that the 8 to 11 m/s swirl does not scrub the fibres. Consider putting the inlet-side absorber on the disposable cartridge's top cap, so that it is renewed with every filter.

### 11.7 Vibration isolation and balance

Unbalance force at shaft rate, for a 30 g rotor balanced to the stated grade at the top speed of 6,130 RPM [HIGH calc]:

| Balance grade (ISO 21940-11) | Residual unbalance | Force at 4,500 RPM | Force at 6,130 RPM |
|---|---|---|---|
| G6.3 (ordinary fans) | 0.29 g.mm | 0.065 N | 0.121 N |
| G2.5 | 0.12 g.mm | 0.026 N | 0.048 N |
| G1.0 | 0.05 g.mm | 0.010 N | 0.019 N |

Transmissibility of a soft mount, 1 / abs(1 - (f/fn)^2), at the three shaft rates:

| Mount natural frequency | Static deflection under own weight | At 52 Hz (Low) | At 75 Hz (Normal) | At 102 Hz (Boost) |
|---|---|---|---|---|
| 15 Hz | 1.1 mm | -21 dB | -28 dB | -33 dB |
| 20 Hz | 0.6 mm | -15 dB | -22 dB | -28 dB |
| 25 Hz | 0.4 mm | -11 dB | -18 dB | -24 dB |
| 30 Hz | 0.3 mm | -6 dB | -14 dB | -20 dB |

- Target 20 Hz or lower. For a 60 g fan that is a total stiffness of about 0.95 N/mm, or about 0.3 N/mm per mount on three mounts [HIGH calc]. Use silicone of 20 to 30 Shore A in slender posts or bobbins.
- The unbalance force rotates in the horizontal plane (the shaft is vertical), so the mounts must be soft **in shear**, not only in compression.
- No rigid bridge: the wires need a slack loop, the inlet ring seals to the wheel housing with a soft lip, and no screw may clamp through a grommet.
- Second stage: the silicone seal between puck and collar. Third: the silicone rim on the pan, which also damps the bell modes of the glass because those modes move most at the rim.
- Tap test: tap the assembled dome, record with a phone spectrum app, and note the ring frequencies. Keep shaft-rate multiples, blade-passing lines and motor electrical orders off those frequencies at the three set speeds.

### 11.8 Motor and drive

- Three-phase motor with sinusoidal commutation. Most cheap fans and scroll blowers are single-phase four-pole machines whose torque falls to zero four times per revolution; the resulting 4 x shaft-rate hum and its harmonics pass straight into the housing [HIGH as a principle].
- PWM carrier at 25 kHz. The 4-wire fan convention is 25 kHz nominal with 21 to 28 kHz accepted [HIGH].
- Never chop the supply of a 2- or 3-wire fan at an audible frequency. Use a DC voltage, or a 4-wire fan.
- Closed-loop speed within about 1%, so that the unit does not drift onto a resonance as the cell voltage falls.

### 11.9 Control behaviour is part of sound quality

- Three fixed set-points, chosen after a slow speed sweep with a spectrum display, each parked away from resonances.
- Ramp at 200 to 400 RPM per second. A steady sound is accepted; a hunting one is noticed.
- Automatic speed from the exhaust thermistor needs at least 5 K of hysteresis and a minimum dwell of 20 to 30 s per step.
- Soft start with no overshoot, and no chirp at switch-on.

---

## 12. Whistles and resonances in this geometry

### 12.1 The resonances the fan can find

| Resonance | Estimate | Assumptions | Confidence |
|---|---|---|---|
| Helmholtz mode of the dome volume with the air-wash annulus as its neck | 137 Hz cold, 149 Hz hot; 97 to 236 Hz over the plausible range | volume 4 to 8 L, neck area 10 to 30 cm2, neck length 40 to 50 mm | MED calc |
| Air modes of the dome-and-pan cavity (rigid cylinder, 290 mm) | first one-diameter mode 693 / 750 / 803 Hz at 20 / 70 / 120 C; two-diameter mode 1,150 / 1,245 / 1,330 Hz; first axisymmetric radial mode 1,443 / 1,562 / 1,672 Hz; height mode about 1,700 to 2,000 Hz for 100 mm | real shapes and food shift these by 10% or so | MED calc |
| Rim-flexing ("bell") modes of the glass dome | a few hundred Hz to about 1.5 kHz | a flat 300 x 4 mm glass disc has its first modes at 220 to 450 Hz depending on edge support; the dome shape raises them; the silicone rim damps them | LOW calc |
| Helmholtz mode of the exhaust plenum with the slot as neck | 2.9 kHz with a 6 mm effective neck, 1.6 kHz with 20 mm | plenum 100 cm3, slot 360 degrees x 4.6 mm | LOW calc [corrected by auditor from MED: the 360 mm slot "neck" is about three wavelengths long at 2.9 kHz, so the lumped Helmholtz model does not apply. Expect distributed radial and circumferential plenum modes instead, and measure them] |
| First circumferential mode of the annular plenum | 1,040 to 1,150 Hz cold, 1,130 to 1,240 Hz hot | mean diameter 95 to 105 mm | HIGH calc |

A centred fan drives the axisymmetric modes (the Helmholtz mode, the radial mode near 1.4 to 1.6 kHz, the height mode) far more than the one- and two-diameter modes, which need asymmetry. Two coincidences are visible already: the second blade-passing harmonic of a 7-blade wheel at Boost (1,430 Hz) and of a 9-blade wheel at Normal (1,350 Hz) sit next to the radial mode when the air is cool. They move apart as the air heats, so a tone may come and go during a cook. An undamped plenum resonance near 3 kHz would put a hump exactly where the ear is most sensitive; the liner is what removes it.

### 12.2 Edge tones on slot jets

A thin laminar jet striking an edge a distance h downstream sings at (Brown's relation, U in cm/s, h in cm) f = 0.466 j (U - 40)(1/h - 0.07), with j = 1, 2.3, 3.8 for the first three stages [MED]:

| Jet velocity | h = 5 mm | h = 10 mm | h = 20 mm |
|---|---|---|---|
| 3 m/s | 234 / 538 / 889 Hz | 113 / 259 / 428 Hz | 52 / 120 / 198 Hz |
| 4 m/s | 324 / 745 / 1,230 Hz | 156 / 359 / 593 Hz | 72 / 166 / 274 Hz |
| 5 m/s | 414 / 952 / 1,572 Hz | 199 / 459 / 758 Hz | 92 / 212 / 350 Hz |
| 8 m/s | 684 / 1,572 / 2,597 Hz | 329 / 758 / 1,252 Hz | 152 / 350 / 579 Hz |

The PanHalo slots run at Reynolds numbers of about 600 to 1,650 cold, and about 450 to 1,250 at 70 C (3 to 5 m/s across 3 to 5 mm) [corrected by auditor from "900 to 1,500"], which is the laminar, tone-prone range [HIGH calc]. The dangerous combination is the **air-wash inlet**: a slot jet at 3 to 5 m/s, a turning lip a few millimetres downstream, and a Helmholtz resonator (the dome) at 100 to 240 Hz for the first-stage tone to lock onto. That is a blown bottle. It may never sound, but it must be listened for across the whole speed range, with the dome on pans of different sizes, because the resonator volume changes with the pan.

For sizing the air-wash gap, at 110 mm diameter and a discharge coefficient of 0.65 [HIGH calc]:

| Dome depression | Gap velocity | Gap for 3 / 5 / 7.5 L/s |
|---|---|---|
| 5 Pa | 2.9 m/s | 4.6 / 7.7 / 11.6 mm |
| 10 Pa | 4.1 m/s | 3.3 / 5.5 / 8.2 mm |
| 15 Pa | 5.0 m/s | 2.7 / 4.5 / 6.7 mm |

A fixed gap cannot hold the same depression in all three modes; with a 5.5 mm gap the dome sits at about 4 Pa at Low, 10 Pa at Normal and 22 Pa at Boost.

### 12.3 Hole tones and perforates

A jet through a hole whose length is comparable with its diameter whistles when f t / U (t = plate thickness) is about 0.2 to 0.35, or about 0.6 to 0.9 for the second mode, and an acoustic resonance is available at that frequency [MED]. V1: 3 mm plate, 5 to 9 m/s, so 450 to 1,050 Hz, with the pan cavity's first mode at about 700 Hz. For V2 the perforated band and support grids should run below about 3 m/s, where the dynamic pressure (under 6 Pa) is too small to sustain a tone. Two sharp-edged apertures in series a few gap-widths apart, such as a perforated band directly in front of a mesh frame, form the classic whistle (the kettle whistle is two orifices and a small cavity); stagger them or space them more than about ten hole diameters apart.

### 12.4 Vortex shedding from ribs in the swirl

A bluff rib of thickness d in a stream U sheds at f = 0.2 U / d [HIGH]. In the discharge annulus the swirl is 8 to 11 m/s, so a 2 mm rib sheds at 800 to 1,100 Hz and a 3 mm rib at about 530 Hz, in the middle of the blade-passing range. Make any rib in that flow streamlined along the local flow direction, or keep ribs out of it.

### 12.5 Rules that prevent whistles

1. Round every upstream edge of every slot and hole (radius at least a quarter of the gap). A rounded entry has no separation bubble to feed a tone.
2. Do not make a long slot perfectly uniform. Vary the gap by 15% or more around the circumference, or divide it with unequally spaced ribs, or scallop one lip. Coherent shedding needs a uniform edge.
3. Avoid an edge or lip in the path of a slot jet at 2 to 15 gap-widths downstream. If the jet must turn, let it attach to a smooth curved surface.
4. Put resistance in resonator necks: a fine mesh across the air-wash gap damps the dome's Helmholtz mode and keeps debris out.
5. Keep velocities in perforates and grids below 3 m/s and in slots at or below 5 m/s.
6. Close or fill any gap, seam or screw recess exposed to the swirl. A 5 mm cavity in a 10 m/s stream has its first cavity tone near 850 Hz [MED calc].
7. Test by sweeping the fan slowly from 20 to 100% and back while watching a live spectrum. Whistles show as lines that jump rather than slide.

---

## 13. Psychoacoustics, benchmarks and targets

### 13.1 What makes a small fan annoying

| Attribute | What it is | Target |
|---|---|---|
| Loudness | About 10 dB is a doubling. A rough conversion used for range hoods: dBA = 33.2 log (sones) + 28, so 40 / 45 / 50 dBA are about 2.3 / 3.3 / 4.6 sones [MED] | 3.3 sones or less at Normal |
| Tonality | A tone standing out of the noise. ECMA-74 Annex D calls a tone prominent when the tone-to-noise ratio is 8 dB or more, or the prominence ratio 9 dB or more, for tones at or above 1 kHz, with higher limits at lower frequencies [MED]. Environmental standards add a 3 to 6 dB penalty for audible tones [MED] | Tone-to-noise ratio 3 dB or less at every speed |
| Sharpness | Weight of energy above 3 to 4 kHz, heard as hiss | Spectrum falling 4 to 6 dB per octave above 1 kHz; the liner does this |
| Roughness and fluctuation | Beating between two close tones, surge, speed hunting | No stall, one fan, closed-loop speed, slow ramps |
| Transients | Start-up chirp, clicks, rattles | Soft start; nothing loose; no overshoot |

Masking helps PanHalo in use: sizzle is broadband with most energy from 2 to 8 kHz. It does not mask a 500 to 1,000 Hz hum, which is another reason to spend effort on tones rather than on the last decibel of hiss.

### 13.2 Benchmarks

| Source | Level | Confidence |
|---|---|---|
| Quiet bedroom at night | 25 to 30 dBA | MED |
| Quiet kitchen, refrigerator idling | 35 to 40 dBA | MED |
| Refrigerator compressor running, 1 m | 36 to 42 dBA | MED |
| Compact HEPA purifier, lowest and highest setting | about 24 and 50 dBA (makers' figures) | MED |
| Quiet dishwasher | 39 to 44 dBA | MED |
| Under-cabinet range hood, low and high | 40 to 50 and 60 to 70 dBA (roughly 1 to 2 and 5 to 9 sones) | MED for dBA; LOW for the sone figures [corrected by auditor: the sone figures contradict the conversion in 13.1, which gives 2.3 to 4.6 and 10 to 18 sones for these dBA levels. Either the conversion or the sone figures are wrong. Do not convert between sones and dBA until it is verified] |
| Microwave oven, 1 m | 50 to 60 dBA | MED |
| Conversation, 1 m | 55 to 65 dBA | HIGH |
| Uncovered pan searing, 0.5 to 1 m | 55 to 70 dBA | LOW; measure it, it is the masking reference |
| AirHood portable hoods | 56 to 74 dBA | from R01 / R02 |
| Bench solder-fume extractor | 48 to 51 dB | from R02 |
| Oilvent | "42 dB", no distance or weighting | from R01 |
| V1 blower | 48 dBA catalog, bare, free air | project history |

### 13.3 Targets

| Mode | Requirement, dBA at 1 m (table-top, hemi-free field) | Stretch | Equivalent A-weighted sound power, dB re 1 pW |
|---|---|---|---|
| Low | 38 | 35 | 46 |
| Normal | 45 | 42 | 53 |
| Boost | 52 | 50 | 60 |

Sound power equals the 1 m level plus 8 dB for a source on a reflecting plane [HIGH]. A 53 dB sound power at Normal is in the class of a good range hood's lowest setting on a European energy label [MED].

Qualitative requirements to add: no prominent tone at any speed; no whistle anywhere between 20 and 100% speed on 8, 10 and 12 inch pans; no audible ringing of the glass; no change in character between a cold and a hot dome.

---

## 14. Measuring credibly

### 14.1 Instruments

| Tool | Use | Limits | Cost |
|---|---|---|---|
| NIOSH Sound Level Meter app on an iPhone | A-weighted Leq, quick comparisons | NIOSH's own tests showed agreement of about 2 dBA with a reference meter in the 65 to 95 dB range using the built-in microphone, and better with a calibrated external microphone [MED]. The phone microphone's self-noise is about 30 to 35 dBA, so readings below about 38 dBA are not trustworthy [MED]. iOS only | free |
| Calibrated USB measurement microphone (miniDSP UMIK-1 class) with REW software | Spectra, one-third-octave bands, finding tones, A/B work | needs a laptop; check its own noise floor in your room | about $80-130 [MED] |
| Class 2 sound level meter plus a 94 dB calibrator | Numbers you can quote | budget meters bottom out at 30 to 35 dBA | about $40-150 [MED] |
| Accredited lab, sound power to ISO 3744 or IEC 60704-1 | The number for the campaign page | — | about $1,500-3,000 [LOW] |

### 14.2 Procedure for a home measurement that will survive scrutiny

1. Room: the quietest, most absorbent space available (carpet, curtains, clothes), late at night, with refrigerator, HVAC and computers off. Background at or below 30 dBA.
2. Set-up: the unit on its pan on a hard table, cold, with a fresh cartridge. Microphone 1.0 m from the centre of the puck, on a line rising about 45 degrees from the table plane (roughly where a bystander's head is), pointing at the unit. No large reflecting surface within 1 m other than the table.
3. Measure A-weighted Leq for 30 s per mode, at four positions around the unit. Report the energy average and the maximum.
4. Measure the background the same way before and after.
5. Correct for background: subtract K = -10 log (1 - 10^(-dL/10)), where dL is the difference between source-plus-background and background [HIGH].

| dL | 3 dB | 4 dB | 6 dB | 8 dB | 10 dB | 15 dB |
|---|---|---|---|---|---|---|
| Correction K | 3.0 (invalid) | 2.2 (invalid) | 1.3 | 0.75 | 0.46 | 0.14 |

A difference under 6 dB is not a valid measurement. With a 30 dBA background, Low at 35 dBA is at the edge of what can be reported.

6. For development work measure at 0.25 m as well. The signal is 12 dB higher there, which makes A/B comparisons of liners, mounts and blade counts reliable even in an imperfect room. Do not quote the 0.25 m number.
7. Record a spectrum at each speed and during a slow sweep. Mark shaft rate, blade-passing frequency and their harmonics. A line that does not belong to those families is a whistle or a resonance.
8. Repeat with the dome hot (after a real cook) and on the three pan sizes.

### 14.3 What to quote, and against which standard

| Statement | Basis |
|---|---|
| "NN dBA at 1 m on Normal (A-weighted, table-top, quiet room, new filter)" | The style of ISO 7779 / ECMA-74 bystander measurements for table-top equipment (1 m from the unit) [MED] |
| "A-weighted sound power LWA NN dB" | ISO 3744 (engineering method over a reflecting plane); IEC 60704-1, with IEC 60704-2-13 for range hoods, is the household-appliance noise code [MED] |
| Fan vendor acceptance | ISO 10302-1, which measures small fans at a defined operating point on a test plenum rather than in free air [MED to HIGH] |
| Tone assessment | ECMA-74 Annex D, tone-to-noise and prominence ratios [MED] |
| US range-hood convention | sones under the HVI procedures [MED]; quote sones only if tested that way |

Never publish a bare "dB" figure. Always give weighting, distance, mode, mounting and filter state. Publish the Boost number as well as the Normal one.

---

## 15. Quiet design checklist: 75 to 85 mm centrifugal wheel in a round puck with slot exhaust

Reference layout (half section, not to scale):

```
                 knob with cell (coolest place)
        .-------------------|-------------------.
        |  electronics bay: room air bled in     |
        |  through a vent, out through the hub   |
        '----------.  motor  .------------------'
  slot <==  felt   | (behind |   felt   ==> slot 4-5 mm,
  out       ring   | back    |   ring       rounded lips,
        .----------'  plate) '----------.   no view of wheel
        |  >=12 mm   ==wheel d80==  >=12 mm |
        |  vaneless   b2 7-11 mm   vaneless |
        '------.  inlet ring + bellmouth .--'
               |  inlet plenum 10-15 mm  |
               |=========================|
               | cartridge: pleat + carbon (absorbs inlet-side sound)
```

Aerodynamic source

1. Backward-curved, closed wheel, 80 to 85 mm; exit width chosen (7 to 11 mm) so that Normal sits at about 50 to 57% of free-air flow on the measured system curve.
2. Tip speed no higher than the duty needs: 19 to 21 m/s at Normal, 26 to 28 m/s at Boost.
3. System pressure at 5 L/s as low as the filter team can make it; 110 to 120 Pa clean is the request.
4. 7 blades (prototype) or 11 (production); never 9 with any three-fold feature.
5. Motor on the back-plate side; no struts in the flow.
6. Inlet plenum 10 mm minimum, 12 to 15 mm preferred; bellmouth radius 5 to 7 mm; shroud gap 0.5 to 0.8 mm with 2 to 3 mm overlap.
7. Cartridge spokes and any guard at least 12 to 15 mm upstream of the inlet ring.
8. Vaneless gap at least 12 mm all round; axisymmetric plenum.
9. 360-degree outlet, or a real spiral collector if the outlet must be one-sided.

Paths and exits

10. Slot velocity 3 m/s at Normal, 5 m/s at most at Boost; perforates and grids below 3 m/s.
11. All slot and hole entries rounded; no uniform long slot; no lip in a jet's path.
12. No line of sight to the wheel through the outlet.
13. Fine mesh in the air-wash gap.
14. No open seams, recesses or screw pockets in the swirl.
15. Exhaust directed outward and slightly upward, and separated from the air-wash intake by a lip, so that the intake does not re-ingest warm exhaust.

Absorption and containment

16. PET felt ring, 4 to 6 mm, on both faces of the outlet passage, 30 to 40 mm of lined path, mesh-faced, removable.
17. Absorptive top cap on the cartridge facing the inlet plenum.
18. Puck walls at least 2 to 2.5 mm, no gaps other than the intended inlet and outlet.

Structure

19. Balance 0.12 g.mm or better (G2.5 at top speed).
20. Three shear-soft silicone mounts, natural frequency 20 Hz or lower; slack wires; no rigid bridges.
21. Soft seal between puck and collar; silicone rim on the dome.
22. Tap-test the dome and keep excitation lines off its ring frequencies.

Motor and control

23. Three-phase sinusoidal drive; 25 kHz PWM; two preloaded ball bearings.
24. Closed-loop speed; three set-points chosen from a spectrum sweep; ramps of 200 to 400 RPM per second; hysteresis on automatic speed changes.

Verification

25. Fan curve measured in the real housing.
26. Spectra at 0.25 m and levels at 1 m, cold and hot, on three pan sizes, with a new and a loaded cartridge.

---

## 16. Predicted sound levels

Installed product, 1 m, table-top, hemi-free field, clean filter, backward-curved fan built to the checklist:

| Mode | Duty | Central estimate | Range | Requirement |
|---|---|---|---|---|
| Low | 3 L/s, 80 Pa, about 3,150 RPM | 35 dBA | 32 to 38 | 38 |
| Normal | 5 L/s, 150 Pa, about 4,500 RPM | 42.5 dBA | 40 to 46 | 45 |
| Boost | 7.5 L/s, 256 Pa, about 6,130 RPM | 49 dBA | 47 to 53 | 52 |

[MED calc.] What moves these numbers:

| Change | Effect at Normal |
|---|---|
| System pressure 110 Pa instead of 150 Pa at 5 L/s | -2.7 dB |
| Normal set at 4 L/s instead of 5 | -3.4 dB |
| Loaded filter with flow held | +2.5 dB |
| No exhaust liner | +3 to +6 dB |
| Forward-curved scroll blower instead of backward-curved | +3 dB and about 2.5 to 3.5 times the power [corrected by auditor from "twice"] |
| Rear-only outlet without a collector, or 9 blades with 3 lugs | a prominent tone; +3 to +6 dB as perceived |
| Fan hard-mounted to the puck | audible 75 Hz hum and possible glass ringing; unpredictable |
| Measured in a hard kitchen instead of a quiet absorbent room | +2 to +4 dB at 1 m |

For comparison, the same reasoning applied to V1 (catalog 48 dBA bare, stalled operation, distorted inlet, unlined printed housing, sharp holes and slots, hard mounting) gives roughly 52 to 58 dBA at 1 m [LOW calc], which is consistent with "somewhat loud".

---

## 17. What this means for the V2 architecture

### 17.1 Supported

| Provisional choice | Verdict |
|---|---|
| Fan on the clean side, pull-through | Supported. It is also what makes a lined, symmetric outlet possible |
| 75 to 85 mm centrifugal, ideally backward-curved and scroll-less | Supported, and I would drop the "ideally". Cordier, efficiency, package height and acoustics all point the same way |
| 360-degree exhaust slot | Supported. It is the acoustically correct outlet for a scroll-less wheel |
| 2 to 5 W at Normal, about 8 W at Boost | Supported for a backward-curved fan at 25% overall efficiency or better: 2.9 W and 6.9 W with a clean filter |
| Through-flows of 3 / 5 / 7.5 L/s | Feasible. Boost is the expensive point (17.3) |
| Module of about 350 g, 60 to 65 mm above the glass | The fan itself is about 60 g and 22 mm; with a 10 to 15 mm inlet plenum the fan section is 32 to 37 mm tall, provided the cartridge sits in or below the glass opening |

### 17.2 Corrections

1. **"The prototype may use a 75 x 75 x 15 or 75 x 75 x 30 mm scroll blower."** A 7515 delivers about 2.4 L/s on the design curve and is useless here. A 7530 of the V1 class gives about 3.2 L/s. Only the fastest 7530 grade reaches about 4.4 L/s, at 6 to 7 W and about 50 dBA bare. No 7530 reaches Boost.
2. **The power budget is conditional on the fan type.** With a forward-curved scroll blower the same duty costs about 7 to 11 W at Normal and 17 to 27 W at Boost [corrected by auditor from 5.4 to 7.5 W and 14 to 19 W; see section 2.5].
3. **Speeds.** An 80 mm wheel needs 4,500 to 5,000 RPM at Normal and 6,100 to 6,800 RPM at Boost when cold, and 10 to 12% more for the same volumetric flow at 70 C. The motor must supply 7.5 to 9.4 mN.m at Boost.
4. **Temperature.** "At or below about 70 C" is the catalog limit of every off-the-shelf fan, not a comfortable operating point. Specify 85 C operating and 105 to 120 C non-operating soak.
5. **Noise.** The 45 dBA Normal target is achievable but thin at 150 Pa: predicted 40 to 46 dBA (42.5 central, margin about 2.5 dB). If the component uncertainties of section 10.4 are combined as a root-sum-square, the range widens to about 38.5 to 46.5 dBA [auditor note]. The claim in R01 and R02 that a tenth of the flow buys "tens of dB" does not survive the higher pressure (section 10.6).
6. **Puck diameter.** An 80 mm wheel plus a 12 mm vaneless gap each side plus lip and wall comes to about 116 mm minimum. An 85 mm wheel does not fit a 115 mm puck with a proper gap. Budget 116 to 122 mm.

### 17.3 Challenges and risks

1. **Is Boost worth 7.5 L/s?** On the provisional curve:

| Boost flow | Pressure | RPM (80 mm target fan) | Electrical | Level relative to Normal |
|---|---|---|---|---|
| 6.0 L/s | 190 Pa | 5,160 | 4.1 W | +2.8 dB |
| 6.5 L/s | 211 Pa | 5,490 | 5.0 W | +4.1 dB |
| 7.0 L/s | 233 Pa | 5,810 | 5.9 W | +5.3 dB |
| 7.5 L/s | 256 Pa | 6,130 | 6.9 W | +6.4 dB |

[MED calc.] A 6.5 L/s Boost saves 2 W, 2.3 dB and 640 RPM. With a loaded filter and an 8 W cap the fan delivers about 7.1 L/s in any case. The physics team should say what the last litre per second buys.

2. **Pressure budget.** The filter and flow-path teams should treat 150 Pa at 5 L/s as a ceiling, not a target. Request 110 to 120 Pa clean, including the air-wash depression, the grease stage, the cartridge and the lined outlet (which itself costs 15 to 25 Pa at 3 m/s).

3. **A rear-only outlet** needs a spiral collector or it will produce a blade-passing tone and lose efficiency (section 11.3). If a rear outlet is wanted for gas hobs or for keeping exhaust off the cook's hand, design the collector deliberately and re-run the acoustic prediction.

4. **Three-lug twist-lock with a nine-blade wheel** is the textbook tone generator. Use 7 or 11 blades, and keep lugs, bosses and screws out of the flow near the wheel.

5. **Exhaust re-ingestion.** A 360-degree outlet a few centimetres above a 360-degree air-wash intake will short-circuit. The recirculated air is filtered, so smoke capture is unaffected, but it is warm and humid, which undermines the two jobs the through-flow exists for (moisture removal and keeping the exhaust and fan cool). Direct the outlet outward and upward and shield the intake with a lip; check it in the CFD and with a smoke pencil.

6. **The air-wash slot and the dome form a blown bottle** (sections 12.1 and 12.2). Low risk of a loud tone, high annoyance if it happens, and it will depend on pan size. A mesh in the gap, rounded entries and a non-uniform gap are cheap insurance.

7. **The dome and pan are a soundboard.** A fan screwed rigidly into a puck that is locked rigidly to a glass dome sitting on an iron pan will hum at shaft rate however quiet the aerodynamics. Isolation is not optional and must be designed in from the first prototype.

8. **A wipe-clean puck with an inaccessible wheel will collect a grease film** over a few hundred cooks. Provide tool-free access to the wheel face and the plenum (the inlet ring can be the removable part), and make the felt liner a replaceable or washable ring. Otherwise the liner becomes an odour source.

9. **Liner in a humid stream.** Use hydrophobic PET felt, not melamine or polyurethane foam (section 11.6).

10. **Automatic speed from a thermistor** can hunt. A fan that changes pitch every few seconds is judged noisier than a steady one several decibels louder. Use steps, hysteresis and slow ramps (section 11.9).

11. **Supervision.** With the fan stopped the product is a sealed hot lid and the puck heat-soaks. Tach supervision, a clear alarm and a battery reserve for run-on belong in the requirements.

12. **Converter.** One cell boosted to 12 V at 9 W is about 3.3 A at the cell and beyond the small hobby boost modules. Either a serious converter or a low-voltage motor winding is needed (section 7.3).

13. **Openings.** The outlet labyrinth that blocks sound also keeps fingers and utensils from the wheel; keep slot heights at 4 to 5 mm and confirm against the appliance-safety test probes [MED].

### 17.4 Numbers to hand to the other teams

| For | Number |
|---|---|
| CAD | Fan envelope 80 to 85 mm diameter x 22 to 25 mm, about 60 g; inlet plenum 10 to 15 mm; vaneless gap 12 mm; puck outer diameter 116 to 122 mm; slot 4.6 mm at 115 mm diameter for 3 m/s at Normal |
| Systems / CFD | Fan curve row 12 of section 5.2 with the scaling rule, or the wide-wheel variant of section 5.4 for the K03 curve; forward-curved alternatives rows 4 to 9; density and viscosity factors of section 1.2 |
| Filter | At most 150 Pa at 5 L/s clean for the whole path, target 110 to 120 Pa; each 30% cut is worth 3 dB and 30% of the power |
| Thermal | Fan-inlet limit 85 C operating (70 C for off-the-shelf prototype fans); soak limit 105 to 120 C; back-vane bleed of 0.3 to 0.8 L/s of room air through the electronics bay |
| Electronics | 12 V prototype fan, 5 V production fan per K08; 1.2 / 2.9 / 6.9 W, peak 9 W (0.7 / 2.1 / 5.4 W clean and up to 7.6 W loaded on the K03 curve); 25 kHz PWM, tach, closed-loop speed; three set-points (about 3,150 / 4,500 / 6,130 RPM cold, raised 10 to 12% hot); ramp 200 to 400 RPM per second |
| Battery | 10 Wh gives about 5.8 / 2.5 / 1.1 h at Low / Normal / Boost; reserve 1 Wh for cool-down |
| Marketing | Quote dBA at 1 m with weighting, mode and filter state; expect about 43 dBA Normal and about 49 dBA Boost if the design is executed well; never a bare "dB" |
| Cost | Fan $4 to $7 at 1,000 to 3,000 pieces plus $2,500 to $6,000 tooling; liner and mounts about $0.50 |

---

## 18. Calculation basis

| Item | Basis |
|---|---|
| System curve | dp = 21.67 Q + 1.667 Q^2 (Pa, L/s), exact fit to 3 L/s / 80 Pa and 5 L/s / 150 Pa; gives 256 Pa at 7.5 L/s |
| Cordier line | Ns = 3.25 Ds^-1.126 (Ds above 2.84), Ns = 9.0 Ds^-2.103 (below); fan total pressure taken as 1.2 x static |
| Fan curves | normalized shapes of section 5.1 scaled by recalled free-air flow and shut-off pressure; operating points by root-finding against the system curve |
| Slip | Stodola: slip velocity = (pi / Z) sin(beta2) u2 |
| Wheel static pressure | 70% hydraulic efficiency on the Euler head, minus exit velocity pressure, plus 30% of it recovered in the vaneless gap |
| Fibrous media | Davies: dp = mu v t 64 a^1.5 (1 + 56 a^3) / df^2 |
| Orifices and slots | dp = (rho / 2)(Q / (Cd A))^2, Cd 0.62 to 0.80 as stated |
| Duty law | LpA(1 m) = 1 + 10 log Q[L/s] + 20 log dp[Pa], fitted to four recalled Delta blowers |
| VDI form | Lw = 37 + 10 log Q[m3/s] + 20 log dp[Pa]; loss correction 10 log of the loss-to-output ratio relative to a 70% fan; A-weighting -4.5 dB; spherical spreading -11 dB at 1 m, hemispherical -8 dB |
| Room effect | Lp = Lw + 10 log (Q_dir / (4 pi r^2) + 4 / R), Q_dir = 2, R = 15 m2 |
| Resonances | Helmholtz f = (c / 2 pi) sqrt(A / (V L)); cylinder modes f = j' c / (pi D) with j' = 1.841, 3.054, 3.832; annulus cut-on f = m c / (pi D_m) |
| Edge tone | Brown: f = 0.466 j (U - 40)(1/h - 0.07), cm and s units |
| Cavity tone | Rossiter: f = (U / L)(m - 0.25) / (M + 1/0.57) |
| Lined passage | Sabine: 1.05 a^1.4 (P / S) L dB |
| Isolation | transmissibility 1 / abs(1 - (f/fn)^2); static deflection g / (2 pi fn)^2 |
| Air properties | ideal-gas density; Sutherland viscosity; c = 331.3 sqrt(1 + T/273.15) m/s |

---

## 19. VERIFY-NEXT

Ordered by how much the design depends on each item. Each line gives what to confirm and a search that should find it.

**Priority 1: design-critical (do these first, about 10 searches)**

1. **Delta 7530 blower data.** Confirm BFB0712H = 12.36 CFM, 0.611 inH2O, 3,400 RPM, 0.36 A, 43.5 dBA and BFB0712HH = 15.63 CFM, about 1.0 inH2O, 4,300 RPM, about 0.70 A, 49.5 dBA; operating temperature; 3- and 4-wire variants; mass; digitize the P-Q curve. Search: "Delta BFB0712HH datasheet pdf", "BFB0712HH-F00", and the DigiKey and Mouser product pages for price and stock.
2. **Delta 9733 blower data.** Confirm BFB1012H = 31.9 CFM, 0.76 inH2O, 3,600 RPM, 51 dBA and the L / M / VH / EH grades; PWM variants. Search: "Delta BFB1012 series datasheet", "BFB1012VH", "BFB1012EH PWM".
3. **High-static bench blower.** Sanyo Denki San Ace B97 9BMB12P2K01: flow, static pressure, speed, current, price. Search: "9BMB12P2K01 datasheet".
4. **Identity of the V1 blower.** Search Amazon for "75mm x 30mm blower 12V 0.25A 3300RPM 18.5CFM" and "12.35mmH2O blower"; compare with GDSTIME, Wathai and WINSINN 7530 listings. Founder: measure the frame (75 x 75 x 30 or 97 x 94 x 33) and the wheel diameter.
5. **Off-the-shelf backward-curved wheels of 75 to 100 mm at 12 V.** ebm-papst "RER 100-25/12", "RER 101-36/18", "REF 100-11/12", "RLF 100-11/12", "RG 90-18/12 N", "RL 65-21/12": dimensions, curves, speed, power, temperature range, price at DigiKey / Mouser / RS. Sanyo Denki "San Ace centrifugal fan 100 mm 12 V". AliExpress and Alibaba: "DC 12V backward curved centrifugal fan 100mm 25mm PWM FG", "85mm brushless centrifugal impeller fan 12V".
6. **Custom fan quotations.** Send section 7.2 to five makers. Searches: "custom DC brushless centrifugal fan manufacturer backward curved impeller low MOQ", "micro centrifugal blower OEM 80mm Shenzhen", and the manufacturer pages behind the GDSTIME and Wathai brands. Confirm MOQ, impeller tooling cost, unit price at 300 / 1,000 / 3,000, lead time, and whether an 85 C grade and a single-cell winding are offered.
7. **85 C rated small fans and blowers.** Searches: "blower fan operating temperature -40 to 85 C 12V", "Sanyo Denki wide temperature range fan", "automotive seat ventilation blower 12V specification", "ebm-papst seat ventilation radial fan".
8. **Donor motors for the mule.** "Delta AFB0612EH datasheet" (speed, current, bearing type, hub diameter); other two-ball-bearing 4-wire 60 x 25 and 80 x 25 mm fans rated above 6,000 RPM; availability of a 2212 920 KV outrunner with a BLHeli-class ESC that runs on 2S.

**Priority 2: acoustic references and methods (about 8 searches)**

9. **VDI 2081 fan sound power formula:** the specific sound power constant (37 dB with Q in m3/s and dp in Pa) and its variation by fan type.
10. **ASHRAE specific sound power table** (Graham; HVAC Applications handbook editions around 1987 to 1991, "Sound and Vibration Control"): the Kw values, blade-frequency increments and off-peak corrections quoted in section 10.1.
11. **Cordier curve fits and efficiency fits** from Wright, "Fluid Machinery: Performance, Analysis and Design".
12. **ECMA-74 Annex D** criteria for prominent tones (tone-to-noise 8 dB and prominence ratio 9 dB at and above 1 kHz, and the low-frequency formulas); **ISO 7779** bystander position for table-top equipment; **ISO 10302-1** scope; **IEC 60704-2-13** for range hoods.
13. **NIOSH Sound Level Meter app:** stated accuracy, measurement range, supported external microphones. Typical self-noise of iPhone microphones and of the miniDSP UMIK-1.
14. **Benchmarks:** Levoit Core 300 and Coway AP-1512HH airflow and dBA; AirHood wheel diameter; published sound levels of pan frying; sound power range of range hoods on EU energy labels; the sone to dBA approximation.
15. **Whistle references:** Brown's edge-tone constants; the orifice-whistling Strouhal range (Testud, Auregan and co-authors, 2009); the kettle-whistle study (Henrywood and Agarwal, 2013).
16. **Liner materials:** absorption of 4 to 6 mm PET acoustic felt on a hard backing, its temperature limit and washability; open-cell silicone foam grades; temperature and moisture behaviour of melamine foam.

**Priority 3: supporting items (as budget allows)**

17. Prices: Amazon listings for two-ball-bearing 7530 and 9733 blowers (GDSTIME, Wathai); DigiKey prices for BFB0712HH and BFB1012VH; Sensirion SDP810-125Pa and SDP810-500Pa; miniDSP UMIK-1.
18. The 4-wire PWM fan specification (25 kHz nominal, 21 to 28 kHz, open-drain logic levels).
19. Fan-bearing grease of the Multemp SRL type (temperature range) and the bearing sizes used in 60 to 80 mm fans.
20. Appliance-safety access probes for openings near moving parts (UL 507, IEC 60335-1).
21. Low-voltage three-phase sinusoidal fan-driver ICs able to deliver 2.5 to 3 A from a single cell (for the electronics team).
22. Graphics-card and console blower wheels (for example "FD9238U12D", "KSB0912HE") as possible donor impellers: diameter, blade form, speed.
23. Frame sizes between 75 and 97 mm ("8025 blower", "8530 blower"): whether any real catalog part exists.

**Priority 1A: added by the auditor (items judged doubtful in the independent audit)**

24. **Actual versus standard flow in the brief.** Ask the systems team whether 3 / 5 / 7.5 L/s is measured at 20 C or at the fan's actual temperature. If it is standard or mass flow, re-solve every operating point at about 1.2 times the volume (section 1.2 auditor note). This costs no searches and is the biggest open multiplier on power.
25. **Forward-curved blower efficiency.** Digitize power against flow, not only P-Q, from the BFB0712H / HH and BFB1012H datasheets, and compute peak air power over input. The audit's estimate is 7 to 11%, against the report's original 10 to 14%.
26. **Backward-curved overall efficiency at 80 mm.** Measure air power over electrical input on the rank-1 mule at Normal and Boost. Freeze the cell and converter only after this; the plausible range is 18 to 28%.
27. **Sone to dBA conversion.** Find the source of "dBA = 33.2 log (sones) + 28" and reconcile it with the range-hood sone figures in 13.2.
28. **Calibration column of 10.2.** Document the extra 1.2 dB (apparently fan total pressure taken as 1.15 x static) or remove it. Also note that the VDI constant of 37 plus or minus 4 dB is itself recalled, so the "two independent routes" agreement is weaker than claimed.
29. **Exhaust-plenum resonances.** Replace the lumped Helmholtz estimate with a measurement (tap or sweep test on the printed puck).
30. **Part numbers recalled at LOW confidence and not otherwise listed:** Sunon PMB1275PNB1-AY and PMB1297PYB1-AY, Sanyo Denki 109BF12HC2 and 109BM12GC2, NMB BG0703 / BG0903 / BG1002 / BM5115 / BM6015, Orion ODB7530-12HB / ODB9733-12HB, and the ebm-papst RG / RL / RLF suffixes (the "/12" versus "/14" voltage code is uncertain).

---

## Independent audit notes

Auditor: independent pass, 23 Nov 2026, with no web access. Every check below is a re-derivation from first principles, or a comparison with the auditor's own recall, which is itself unverified. No earlier audit edits or audit section were found in the file; this is the single audit section.

| # | Claim checked | Verdict | Reasoning |
|---|---|---|---|
| 1 | System curve dp = 21.67 Q + 1.667 Q^2; air power 0.24 / 0.75 / 1.92 W | Agree, with a wording correction | The two coefficients fit (3, 80) and (5, 150) exactly and give 256.3 Pa at 7.5 L/s. Only two points are fitted, not three; the text is corrected. |
| 2 | Hot-air ratios (density 0.85, viscosity 1.13, +10 to 12% speed at 70 C) | Agree; scope issue added | The density ratio is 293/343 = 0.854. Sutherland's law gives 1.127. With 72% of the Normal pressure laminar, the speed needed is +11% and the shaft power x1.17. The table holds *volumetric* flow; if the duty is mass or standard flow (as K03 treats it), the air power is about 1.5 times cold. Note added in the body; VERIFY item 24. |
| 3 | Cordier sizing: 80 mm wheel at about 4,000 RPM at Normal, Ns 0.69; axial 34 mm at about 17,400 RPM; 13 dB axial penalty | Agree | Recomputed: Ds = 3.96, Ns = 0.690, 3,995 RPM, 16.7 m/s. At Ns = 3: D = 34 mm, 17,365 RPM. 50 log (31 / 16.8) = 13.3 dB. The Wright fit constants match the auditor's recall, but that recall is also unverified (VERIFY item 11). |
| 4 | Velocity triangles and Stodola slip (cu2/u2 = 0.55 / 0.62 / 0.66; Euler 247 / 276 / 294 Pa; static about 122 to 136 Pa at 4,500 RPM) | Agree | u2 = 19.3 m/s; cm2 = 2.59 m/s; slip with beta2 = 40 degrees reproduces 0.552 and 0.656. Static pressure = 0.7 x Euler - pdyn + 0.3 pdyn = 122 Pa for 7 blades. The conclusion that a first wheel needs 4,700 to 5,000 RPM follows. |
| 5 | Power table of 2.5 (2.9 W at Normal, 6.9 W at Boost; torques; runtimes) | Arithmetic agrees; inputs doubtful (optimistic) | The arithmetic reproduces once the 0.25 W electronics load is treated as not passing through the converter. The 38 to 40% aerodynamic and 65 to 70% drive efficiencies are the best case at this scale. At 20% overall, Boost reaches about 9.6 W and breaks the 8 W budget. Note added; VERIFY item 26. |
| 6 | Forward-curved overall efficiency of 10 to 14%, hence 5.4 to 7.5 W at Normal and 14 to 19 W at Boost | Corrected | Using the report's own normalized shape (peak x times y = 0.315) and its recalled ratings, peak air power over rated input is 6.5% (BFB0712H), 6.9% (HH), 8.3% (BFB1012H) and 11% (V1, on advertised flow). The 7530 operating points in 4.4 imply 7 to 9%. Corrected to 7 to 11%, which gives 7 to 11 W at Normal and 17 to 27 W at Boost. This strengthens the backward-curved recommendation and weakens the 7530 fallback. |
| 7 | V1 diagnosis: 1.67 L/s, 19% of advertised free air; needs 245 Pa at 3 L/s and 550 Pa at 5 L/s | Agree (MED, given LOW pad inputs) | Holes give 12.4 Q^2 Pa (Cd 0.7, 314 mm2); Davies' relation gives 186 Pa per m/s for the stated pad, at 0.29 m/s face velocity. The intersection with the advertised curve is 1.67 L/s at about 105 Pa. The required pressures reproduce. Caveat: the normalized forward-curved shape has no stall dip, while section 3.3 describes one. Operating points at 10 to 27% of free air are therefore less certain than shown, but the conclusion (V1 could not deliver) is robust because the path needed twice the blower's shut-off pressure. |
| 8 | Delta BFB0712H / HH and BFB1012 recalled data, and the "all four match" cross-check | Doubtful | The values sit in the auditor's own plausible band, but cannot be confirmed. The cross-check is partly circular ("about" values that may have been recalled through the fan laws), and different grades use different windings. Labelled as weak evidence in the body; VERIFY items 1 and 2. |
| 9 | Operating points on the provisional curve (7530 H 3.2 L/s at 87 Pa; HH 4.45 L/s at 129 Pa; custom row 12 at 3,150 / 4,500 / 6,130 RPM; 43 / 50 / 55% of free air) | Agree, as calculations on recalled inputs | Root-solved independently with the stated shapes; all match within rounding. The custom wheel's psi of 0.99 at shut-off and 0.70 at the design point, and its flow coefficient of 0.106, recompute correctly. |
| 10 | Duty law LpA(1 m) = 1 + 10 log Q + 20 log dp; 44 / 51.5 / 58 dBA | Agree with the fit; overconfidence noted | The 10.2 table recomputes, with a mean K of 0.9 over four Delta points, two of them LOW-confidence recall. The "VDI plus loss" column is consistently 1.2 dB above a recomputation from the formulas stated in section 18 (apparently a 1.15 x total-pressure factor that is not stated). The VDI constant is also recalled with plus or minus 4 dB, so the two routes are not strongly independent. VERIFY item 28. |
| 11 | Installed prediction 42.5 dBA (40 to 46) at Normal, and "zero to four decibels of margin" against 45 | Corrected | Against 45 dBA, the range 40 to 46 is a margin of -1 to +5 dB (central +2.5), not 0 to 4. A root-sum-square of the components (bare plus or minus 3.5, liner plus or minus 1.5, casing plus or minus 1) gives about 38.5 to 46.5. Bottom-line items 7 and 8 and section 17.2 were corrected. The inlet containment of about -2.6 dB, the room effect of +4.3 dB at R = 15 m2, and +2.2 dB at 0.6 m all recompute. |
| 12 | Sensitivities (30% pressure cut is -3.1 dB; 4 L/s on the curve is -3.4 dB; Boost table of 17.3) | Agree | All rows recompute exactly on the stated law, including the 8 W-capped loaded Boost of about 7.1 L/s. |
| 13 | Tyler-Sofrin rules, annulus cut-on of 1.1 kHz, blade-passing table, avoidance of 9 blades with 3 lugs | Agree | m = 9 - 3 x 3 = 0 confirmed. The 7 and 11 blade cases give abs(m) = 1. The listed best combinations give abs(m) of 2 or more at the first two harmonics. The evanescent decay of 4 to 4.6 dB over 30 mm recomputes. |
| 14 | Balance and isolation (G2.5 gives 0.12 g.mm; force 0.026 / 0.048 N; transmissibility; 0.95 N/mm for 20 Hz) | Agree; missing failure mode added | All recompute. But 0.12 g.mm on a 41 mm radius is only about 3 mg. An uneven grease or condensate film of tens of milligrams will push the wheel to G6.3 to G16 within weeks of use, so the isolation should be sized for G6.3 or worse, not for the as-built G2.5. |
| 15 | Resonances (dome Helmholtz 97 to 236 Hz; cylinder modes 693 / 1,150 / 1,443 Hz; glass disc 220 to 450 Hz; exhaust-plenum Helmholtz 1.6 to 2.9 kHz) | Agree, except the plenum (doubtful) | Cylinder modes and the plate formula (free 233 Hz, clamped 454 Hz) recompute. The exhaust-plenum "Helmholtz" uses a 360 mm long slot as a lumped neck at a 120 mm wavelength, so the model is invalid. Downgraded to LOW; VERIFY item 29. |
| 16 | Edge-tone table (Brown), cavity tone of 850 Hz, slot Reynolds number of 900 to 1,500 | Tables agree; Reynolds number corrected | Brown's relation at 3 m/s and 5 mm gives 234 Hz, as tabulated. Rossiter gives 841 Hz. U h / nu is 600 to 1,650 cold and 450 to 1,250 hot. The laminar, tone-prone conclusion is unchanged. |
| 17 | Run-on reserve: 1 Wh is about 50 minutes at Low | Corrected | Including the 88% converter and the 0.25 W electronics load used elsewhere in the report, 1 Wh lasts about 38 minutes. Size the reserve at about 1.3 Wh for 50 minutes. |
| 18 | Sone conversion and range-hood benchmark row | Doubtful | The formula in 13.1 gives 2.3 to 4.6 sones for 40 to 50 dBA, while 13.2 quotes 1 to 2 sones for the same levels. The two are inconsistent, and the formula's source is unknown. Marked in the body; VERIFY item 27. Do not use sones in marketing until it is resolved. |
| 19 | Lined-duct (Sabine) and expansion-chamber figures; 600 Hz side-branch resonator | Agree (the absorption coefficients are LOW) | 1.05 x 0.25^1.4 x 400 x 0.03 = 1.8 dB; the transmission-loss maxima of 4.4 / 8.3 / 12.2 dB; quarter-wave frequencies of 2.9 / 1.7 / 1.1 kHz; the resonator at about 596 Hz with end corrections. |
| 20 | Bearing and capacitor life; 7.3 converter currents; air-wash gap table; slot height of 4.6 mm | Agree | Recomputed: 8,750 to 17,500 h at 70 C; 16,000 h for the capacitor; 3.4 A at 3.0 V for 9 W through 88%; a 4.6 mm air-wash gap at 5 Pa for 3 L/s; a 4.6 mm slot for 3 m/s at 115 mm diameter. |
| 21 | Cost and terms (MOQ about 1,000; tooling $2.5k to $6k; $4 to $7 each; 8 to 12 weeks) | Cannot assess | Plausible industry figures in the auditor's experience, correctly tagged MED and routed to quotations (VERIFY item 6). Not to be used as committed costs. |

**Internal consistency fixes made:** two-point fit wording (1.1); forward-curved efficiency and power (bottom line item 4, 2.3, 2.5, 8.2, 16, 17.2); inlet-plus-liner benefit (bottom line item 7); noise margin (bottom line item 8, 17.2); run-on (6.4); slot Reynolds number (12.2); exhaust-plenum resonance confidence (12.1); sone row (13.2); the circular cross-check (4.1).

**Missing failure modes and points the author did not cover:**
- The flow basis (actual or standard) is undefined and can raise the hot air power by about 1.5 times.
- Mass build-up on the wheel (grease, condensate) degrades balance by an order of magnitude; isolation should be designed for it.
- Condensate droplets reaching the wheel at a cold start cause transient imbalance and impact noise. A drip lip on the inlet ring and a drain path are needed.
- On the K03 curve the fan works in hot air, at about 0.85 of the cold density, so the RPM figures in 5.4 need roughly +8% for the same pressure, unless K03 already corrected for this.

**Overall reliability:** medium. The calculations are careful and almost all of them reproduce. The weak points are the recalled catalog inputs (all unverified), an optimistic efficiency chain on both fan families (the forward-curved one is now corrected), an undefined flow basis, and an acoustic margin claim that was tighter in the text than in the report's own numbers.
