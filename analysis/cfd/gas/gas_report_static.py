#!/usr/bin/env python3
"""Fixed text blocks of gas_exterior.md (method, burner boundary condition, limits). Numbers in the burner section
come from burner_bc.json; everything else is method description."""
import json
import os

GAS = os.path.dirname(os.path.abspath(__file__))


def burner_section():
    b = json.load(open(os.path.join(GAS, 'burner_bc.json')))
    M, H, S = b['M'], b['H'], b['Ms']
    bm = {(x['eta_base'], x['lam']): x for x in b['_band_medium']}
    bh = {(x['eta_base'], x['lam']): x for x in b['_band_high']}
    t = []
    t.append('## 1. The gas burner as a boundary condition\n')
    t.append('**In plain words.** A gas burner heats the pan base with hot combustion gas. The gas gives part of its heat to the '
             'base, then flows out sideways under the pan and leaves at the pan\'s bottom edge, still at several hundred degrees, '
             'mixed with the room air the flames drew in. From there it climbs the outside of the pan. That gas is the boundary '
             'condition: how much of it there is, how hot, and what it carries (water vapour and CO2). It follows from an energy '
             'balance on the fuel. *Nothing here is measured; every value is an estimate.*\n')
    t.append('**Method** (`gas_burner_bc.py`, `burner_bc.json`). Natural gas taken as methane (G20), net calorific value 50.0 MJ/kg; '
             'the burner power is on that basis. The fuel\'s heat goes three ways:\n')
    t.append('    Q_fuel = Q_pan,base (heat into the pan base under the flames)\n'
             '           + Q_loss   (radiation from the flames and burner parts down and sideways, conduction into the hob: 5 % assumed)\n'
             '           + Q_flue   (heat still in the gas at the pan edge)\n\n'
             '    m_flue = m_fuel (1 + 17.2 lambda),   Q_flue = m_flue * integral of cp(products) dT from 25 C to T_edge\n')
    t.append('lambda is the total air ratio of the gas at the pan edge (primary air mixed in the burner plus the secondary air '
             'the flames entrain under the pan). Composition from CH4 + 2 O2 -> CO2 + 2 H2O with humid room air (25 C, 50 % RH); '
             'cp of the products from JANAF values of N2, O2, CO2 and H2O. The pan wall then takes more heat from the gas as it '
             'climbs it; the CFD computes that part, so the total thermal efficiency is (Q_pan,base + wall pick-up) / Q_fuel.\n')
    t.append('**What published data say** (7 of the 8 web searches of this study were on the burner; result text only, no page '
             'could be opened; none of them gives a measured flue-gas temperature or excess-air ratio at a pan edge, so those two are '
             'estimates from the energy balance; sources in section 10):\n')
    t.append('- conventional domestic gas ranges run at "about 45 percent" thermal efficiency (US patent 4,569,328); atmospheric '
             'range-top burners at "low to mid 40\'s percent" (US patent 7,077,644);\n'
             '- a measured hob test heating water in a thin stainless pan: about 42 %, with the burner parts absorbing over 10 % of '
             'the heat in that short test (Cambridge Clarion, technical investigation 108);\n'
             '- new gas hobs sold in the EU in 2020 averaged 62.4 % in the EN 30-2-1 test (water, pan matched to the burner; '
             'European Commission product data);\n'
             '- most of the heat a gas stove loses leaves with the flue gas, and its mixing with secondary air lowers its temperature '
             '(ACS Omega review of domestic gas stove performance, 2023).\n')
    t.append('Frying is less efficient than the water tests: a 230 C pan base takes less heat from the gas than a pan of water at '
             'below 100 C (the driving temperature difference is about 10 % smaller, estimate), and a high flame spreads to the '
             'edge of the base. The lead\'s brief ("well over half of the burner\'s heat rises round the pan") matches the low end '
             'of the published range.\n')
    rows = [('Burner power (net calorific value)', '%.1f kW' % M['Q_fuel_kW'], '%.1f kW' % H['Q_fuel_kW'], '%.1f kW' % S['Q_fuel_kW']),
            ('Fuel flow', '%.3f g/s' % M['m_fuel_gs'], '%.3f g/s' % H['m_fuel_gs'], '%.3f g/s' % S['m_fuel_gs']),
            ('Heat into the pan base (assumed share)', '%.0f W (%.0f %%)' % (M['Q_pan_base_W'], 100 * M['eta_base']),
             '%.0f W (%.0f %%)' % (H['Q_pan_base_W'], 100 * H['eta_base']), '%.0f W (%.0f %%)' % (S['Q_pan_base_W'], 100 * S['eta_base'])),
            ('Lost below the pan (assumed 5 %)', '%.0f W' % M['Q_loss_W'], '%.0f W' % H['Q_loss_W'], '%.0f W' % S['Q_loss_W']),
            ('Heat in the gas at the pan edge', '%.0f W (%.0f %%)' % (M['Q_flue_edge_W'], 100 * M['Q_flue_edge_W'] / 1800),
             '%.0f W (%.0f %%)' % (H['Q_flue_edge_W'], 100 * H['Q_flue_edge_W'] / 3500), '%.0f W (%.0f %%)' % (S['Q_flue_edge_W'], 100 * S['Q_flue_edge_W'] / 1800)),
            ('Air ratio lambda at the edge (estimate)', '%.1f' % M['lambda_edge'], '%.1f' % H['lambda_edge'], '%.1f' % S['lambda_edge']),
            ('Gas leaving the pan edge: mass flow', '%.2f g/s' % M['m_flue_gs'], '%.2f g/s' % H['m_flue_gs'], '%.2f g/s' % S['m_flue_gs']),
            ('Room air drawn in by the burner', '%.2f g/s' % M['m_air_burner_gs'], '%.2f g/s' % H['m_air_burner_gs'], '%.2f g/s' % S['m_air_burner_gs']),
            ('Temperature at the edge (real gas cp)', '%.0f C' % M['T_edge_phys_C'], '%.0f C' % H['T_edge_phys_C'], '%.0f C' % S['T_edge_phys_C']),
            ('Temperature imposed in the model (cp 1010, same heat)', '%.0f C' % M['T_edge_model_C'], '%.0f C' % H['T_edge_model_C'], '%.0f C' % S['T_edge_model_C']),
            ('Water vapour (by volume / by mass)', '%.1f %% / %.1f %%' % (100 * M['X_H2O'], 100 * M['Y_H2O']), '%.1f %% / %.1f %%' % (100 * H['X_H2O'], 100 * H['Y_H2O']),
             '%.1f %% / %.1f %%' % (100 * S['X_H2O'], 100 * S['Y_H2O'])),
            ('Its dew point', '%.0f C' % M['dew_point_edge_C'], '%.0f C' % H['dew_point_edge_C'], '%.0f C' % S['dew_point_edge_C']),
            ('CO2 (by volume, wet / dry)', '%.1f %% / %.1f %%' % (100 * M['X_CO2'], 100 * M['X_CO2_dry']), '%.1f %% / %.1f %%' % (100 * H['X_CO2'], 100 * H['X_CO2_dry']),
             '%.1f %% / %.1f %%' % (100 * S['X_CO2'], 100 * S['X_CO2_dry'])),
            ('O2 (by volume)', '%.1f %%' % (100 * M['X_O2']), '%.1f %%' % (100 * H['X_O2']), '%.1f %%' % (100 * S['X_O2'])),
            ('Pan outer wall temperature (estimate)', '%.0f C' % M['T_wall_C'], '%.0f C' % H['T_wall_C'], '%.0f C' % S['T_wall_C']),
            ('Check: adiabatic flame temperature at this lambda', '%.0f C' % M['T_adiabatic_at_lambda_C'], '%.0f C' % H['T_adiabatic_at_lambda_C'],
             '%.0f C' % S['T_adiabatic_at_lambda_C'])]
    t.append('| Quantity | Medium flame | High flame | Sensitivity (medium, more heat in the gas) |\n| --- | --- | --- | --- |\n' +
             '\n'.join('| %s | %s | %s | %s |' % r for r in rows) + '\n')
    t.append('**Energy balance check.** Each column closes by construction (pan base + loss + gas = fuel, to 1e-12 W). Checks: '
             '(1) plausibility: the edge temperature lies %.0f %% (medium) and %.0f %% (high) of the way down from the adiabatic flame '
             'temperature of the same mixture to room temperature, matching the %.0f %% and %.0f %% of the fuel heat that the pan base '
             'and the losses take (the small difference is cp falling with temperature); (2) in the CFD the enthalpy the flue inlet '
             'carries in (990 W medium, 2,135 W high), the heat conducted through that hot face, the pan wall\'s pick-up, the glass, '
             'rim, lid exhaust and inlet, the burner\'s air intake and the open room boundaries balance to within 1 W (section 7); '
             '(3) with the wall\'s pick-up computed by the CFD (199 W medium, 312 W high) the total thermal efficiency is 51 %% '
             '(medium) and 43 %% (high), inside the published 42 to 62 %%, and the heat rising past the rim is 44 %% and 52 %% of the '
             'fuel\'s.\n'
             % (100 * (M['T_adiabatic_at_lambda_C'] - M['T_edge_phys_C']) / (M['T_adiabatic_at_lambda_C'] - 25),
                100 * (H['T_adiabatic_at_lambda_C'] - H['T_edge_phys_C']) / (H['T_adiabatic_at_lambda_C'] - 25),
                100 * (M['eta_base'] + M['f_loss']), 100 * (H['eta_base'] + H['f_loss'])))
    t.append('**Pan wall temperature.** On induction the study held the pan wall at 180 C (50 K below a 230 C base). On gas the '
             'wall is also heated from outside by the flue gas (300 to 500 C beside it, heat transfer about 15 W/m2K: about 3 kW/m2) '
             'while its inside loses heat to the dome air (about 90 C) and the glass. A fin estimate for a clad or aluminium pan '
             '(wall 2.5 to 3 mm) puts the wall at or slightly above the base temperature, so the wall is held at 230 C (medium) and '
             '250 C (high). Estimate; a thin stainless or carbon-steel pan would run its upper wall hotter or cooler depending on '
             'the gas beside it.\n')
    t.append('**Uncertainty.** The heat in the gas at the edge ranges over about +-20 %% (base efficiency 30 to 50 %%) and the '
             'edge temperature much more, because the air ratio is not known: medium flame %.0f to %.0f C (lambda 2 to 4, base '
             'efficiency 40 %%), %.0f to %.0f C over the whole band; high flame %.0f to %.0f C (lambda 1.8 to 3.5, base efficiency '
             '34 %%). What the lid sees depends mainly on the heat carried (the buoyancy of the plume), less on the edge temperature, '
             'because the gas mixes with room air within a few centimetres. The sensitivity case therefore changes the heat: '
             'medium flame with a base efficiency of 30 %% instead of 40 %% (%.0f W in the gas instead of %.0f W, edge about %.0f C). '
             'The high-flame case also brackets lambda and temperature from the other side.\n'
             % (bm[(0.4, 4.0)]['T_edge_phys_C'], bm[(0.4, 2.0)]['T_edge_phys_C'], min(x['T_edge_phys_C'] for x in b['_band_medium']),
                max(x['T_edge_phys_C'] for x in b['_band_medium']), bh[(0.34, 3.5)]['T_edge_phys_C'], bh[(0.34, 1.8)]['T_edge_phys_C'],
                S['Q_flue_edge_W'], M['Q_flue_edge_W'], S['T_edge_phys_C']))
    return '\n'.join(t)


METHOD = """## 2. The model and what changed from the fix study

Same solver, physics and numerics as the reviewed exterior cases (`fix/ext_fix.py`, `fix/final_ext.py`; README 14.5, 14.9,
15.2): OpenFOAM v1912 `buoyantSimpleFoam` (the rebuilt binaries), steady RANS, k-omega SST with low-Re walls, buoyant
perfect-gas air, axisymmetric 5-degree wedge, the same fvSchemes and fvSolution, hydrostatic initial pressure, open room
boundaries at hydrostatic total pressure and 25 C, the make-up sink as `flowRateOutletVelocity`, the seam as an angled
fixed-velocity face carrying the exhaust mass flow. The V2 exterior is the fixed one: drum r 61.5 (123 mm), fresh-air
shadow gap at its foot, seam at z +19 to +23 aimed 30 degrees up, rim out to r 166, glass R 172. Frame: r, z in mm, z = 0
at the glass top at the hole edge (r 46). Script: `gas/gas_ext.py` (registry `gas_cases.json`); every case is in
`gas/cases/gas_*` and its `*.run.log` starts with the case label.

What this study adds:

* **Burner.** The hob is 35 mm below the pan base (pan supports). The burner and its flames are a closed box under the pan
  (r < 126 mm); its top 15 mm, directly under the pan base at the pan's bottom edge, is the flue-gas inlet (radial, the mass
  flow, enthalpy and composition of section 1); its bottom 10 mm on the hob is a sink taking the room air the burner burns
  and is diluted with. The induction cases keep the fix study's pan standing on the cooktop.
* **Three tracers.** s = the lid's own exhaust (1 at the seam); sf = flame gas (1 at the flue inlet); sw = water vapour
  above the room's (from the flame gas and from the lid exhaust, which carries the food's 0.3 g/s plus the water it drew in).
  The solver holds sf = 0 at the seam; the flame gas that passes through the lid and comes out of the seam is added
  afterwards by superposition, which is exact for passive scalars on the same flow (gas_ext.metrics: sf_total = sf + c s,
  with c the flame-gas share of the exhaust solved self-consistently, also when exhaust is drawn back).
* **Glass and rim are no longer at fixed temperatures.** Outside the glass: a Robin condition that stands for the lid
  interior plus radiation to the room, built on the coupled induction interior of the same fan speed (`fix_cpl_Q3/Q4/Q6`):
  the inside takes U_in = 35 W/m2K per kelvin the glass rises above its induction temperature (from the fix study's
  warm-outside sensitivity: 11.1 W less loss for +6.3 K on 0.0438 m2, referred to the outer surface) and 25 W/m2K less per
  kelvin of warmer make-up air; radiation to the room at emissivity 0.9, linearised and updated between stages. Silicone lip
  round the glass edge: conduction 50 W/m2K to the rim body (taken at the induction interior rim temperature plus
  0.6 x the pan-wall rise) plus radiation. Silicone brim (the 1.1 mm outer ring) and the option deflectors: radiation only
  (silicone 0.9, stainless 0.4; faces looking down count half), no conduction relief, so their temperatures are an upper
  bound for a thin part. The pan wall is held at the gas wall temperature of section 1.
* **Exhaust temperature** (an input the interior gives): estimated from the induction coupled runs and updated between
  stages, T_exh = T_exh,ind + 0.77 (T_makeup - T_makeup,ind) + 0.72 dQ_glass / (m cp) + 0.12 (T_wall - 180), where 0.77 is
  the coupled runs' response to warmer make-up air, dQ_glass the extra heat the hot glass passes inward (72 % of it reaches
  the exhaust in the fix study's sensitivity run) and the last term the hotter pan wall inside (estimate). The gas interior
  study computes the real value; the air round the head scales with it.
* **Option geometries** are switched per case in the same outline (`gas_ext.outline_gas`): a wider flat ring from the brim
  out to r 185 or 200 (1.6 mm thick in the model, a 0.6 mm stainless ring in reality), optionally with a 15 mm turned-down
  lip; the intake moved under the grip head's top cap (a 7.5 mm slot in the head's side under the cap, drum foot closed); the
  seam aimed down the dome; the visor disc (a separate floating solid in the 2-D model, held by ribs in 3-D, with the intake
  on its rim or top face and the drum foot closed); and a plain lid (no fan, seam and foot closed: the drum and head stand in
  for a knob, section 5.1).
* **Start.** Every gas case starts from a trap state (`gas_trap`): the 10-degree seam's captured exhaust pattern of the fix
  study (`fix_base10`, exhaust 75 C) with the medium flame's gas wrapped round the dome (79 % of the exhaust drawn back,
  38 % flame gas in the make-up air), interpolated onto each mesh. Induction cases start from `fix_base10` as in the fix study.
* **Mesh.** gmsh quad-dominant as before (walls 0.6 mm growing 0.12, seam and inlet 0.35 mm, 1.2 mm box round the drum) plus a
  2.5 mm box round the pan wall and rim (r 100-235, z -170 to +10) and a 4.5 mm box above the lid (r 0-260 up to z +260);
  25,000 to 32,000 cells (the finer-mesh checks about 55,000, the larger-room checks about 31,000 to 32,000). Schedule: from the trap state 3 x 600 iterations second order with the boundary updates between
  them, then 600 iterations averaged (the reported fields); the trap itself 300 first order, 3 x 600 and 600 averaged.
* **Solver controls.** As reviewed, except that the three passive scalars use a looser inner linear solve (relative
  tolerance 0.1, at most 25 sweeps, solved every second iteration outside the averaging window). The steady loop re-solves
  them every pass, so the converged fields are unchanged; the tracer balances (section 7) confirm it.
* **Post-processing fixes found while running** (no re-run needed; all metrics recomputed with `gas_ext.py post`): the
  qrExt file carried into the last time folder was the initial one (the solver had applied the right one: the glass heat
  flux from the Robin condition and from the near-wall conduction now agree face by face); the heat budget now counts the
  heat conducted through the hot flue-gas inlet face (14 W at the medium flame), which closes the energy balance.
"""

LIMITS = """## 8. Limits of the method

* **Axisymmetric and steady, still air.** The flue gas rises as a closed ring all round the pan and closes over the lid.
  A real hob is not round: the pan handle, the other burners, the cook and any draught break the ring, and a gas plume
  flickers and leans. The closed ring sends more of the flame gas to the lid than a real kitchen will, most of the time;
  the draught case (section 5) shows how much a steady upward draw changes it. Nothing here shows the minutes when the
  plume leans onto the lid in a real kitchen; the gas test must.
* **The burner is a box with a fixed output.** Flames, their radiation and the flow under the pan are not modelled; the gas
  leaves the edge at a fixed mass flow, temperature and composition (section 1, uncertainty there). The pan base and wall
  are at fixed temperatures; the wall's pick-up of heat from the gas is computed, but its effect on the wall temperature is
  not.
* **One gas.** The solver uses air properties for everything (cp 1010 J/kgK); the flue gas is given its enthalpy, so its
  model temperature at the edge is 40 to 70 K above the real one and its density about 3 % low. No gas radiation.
* **The lid's interior is a boundary condition here**, built on the induction interior (U_in, U_mu, the lip's back
  temperature) and an estimated exhaust temperature. With 130 to 220 C air going into the lid, the interior is far from the
  state those coefficients were taken from; the gas interior study computes it. The exhaust temperature sets the air round
  the head almost one for one (that pocket is about 60 % lid exhaust).
* **Thin silicone and steel parts** (brim, deflector) have no conduction along or through them; each face settles where
  convection and radiation balance. For the brim the two faces differ by up to about 120 K, which a 1.1 mm part cannot do:
  the real brim is between them, and at the pan contact it sits at the pan rim temperature (230 to 250 C on gas).
* **Water vapour is passive**: no condensation, latent heat or steam buoyancy (the dew points here are far below the
  temperatures, so nothing condenses outside the lid).
* **Mesh and domain**: see section 7 for the finer-mesh and larger-room checks that were run.
* **Nothing is measured.** The Rev A gas test (spec A10, lead decisions 12.3 item 4) is the real check.
"""


SOURCES = """## 10. Sources (web searches, 27 November 2026; result text only, pages not opened)

* US patent 4,569,328, efficient low-emissions gas range cooktop: conventional domestic gas ranges about 45 % efficient.
  https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4569328
* US patent 7,077,644, advanced commercial range burner: atmospheric range-top burners in the low to mid 40s percent.
  https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7077644
* Cambridge Clarion, technical investigation 108: a gas hob heating 363 g of water in a thin stainless pan, about 42 %;
  burner parts absorbing over 10 %. https://www.cambridgeclarion.org/108.html
* European Commission, product data for hobs: average efficiency of new gas hobs sold in 2020, 62.4 % (EN 30-2-1).
  https://energy-efficient-products.ec.europa.eu/product-list/hobs_en
* Comprehensive review on thermal performance enhancement of domestic gas stoves, ACS Omega (2023): most heat lost leaves with
  the flue gas; secondary-air mixing lowers its temperature. https://pubs.acs.org/doi/10.1021/acsomega.3c01628
* Platinum-cured silicone ratings: Polymax platinum-cured silicone sheet (230 C maximum, 250 C intermittent)
  https://www.polymax.co.uk/media/documents/Datasheet/Platinum_Cured_Silicone_Sheet.pdf ; JEHBSIL platinum silicone data sheet
  (service to 200 C) https://jehbco.com.au/catalogues/JEHBSIL-Platinum-Silicone-TDS.pdf
* Searches that returned nothing usable for this study: flue-gas temperature at a pan edge, excess air under a pan, the US DOE
  cooking-top test procedure (no efficiency values in the result text).
"""
