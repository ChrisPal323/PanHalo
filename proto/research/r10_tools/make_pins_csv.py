#!/usr/bin/env python3
"""Build R10_mcf8316a_pins.csv from (a) the symbol pin tables read out of the cloned sources,
(b) the netlists exported from copies of the open designs, (c) hand-entered facts read from the
datasheet copy (SLLSFI0C) and TI's EVM schematic (SLLU338).  Read-only on the clones.
usage: make_pins_csv.py OUT.csv
"""
import sys, os, json, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sexpr
from kicad_sym_pins import sym_pins, find_symbols

# scratch folders: set R10_SCRATCH to the session scratch directory that holds r10/ (clones) and r10_work/ (netlists)
R = os.environ['R10_SCRATCH'] + '/r10'
W = os.environ['R10_SCRATCH'] + '/r10_work'


def pins_from(path, substr):
    tree = sexpr.load(path)
    syms = find_symbols(tree, substr)
    d = {}
    for s in syms[:1]:
        for num, name, etype, at, hide in sym_pins(s):
            d.setdefault(str(num), name if name not in ('~', None) else '')
    return d


# ---- datasheet SLLSFI0C table 5-1 / figure 5-1 (hand-entered, checked against the page image)
DS = {
 1: ('DVDD', 'PWR', '1.5 V internal digital regulator output (1.55 V typ.). 1 uF X5R/X7R to DGND.'),
 2: ('DGND', 'GND', 'Digital ground.'),
 3: ('FB_BK', 'PWR I/O', 'Buck regulator feedback = buck output node (after the inductor or resistor). The chip takes its own supply from here.'),
 4: ('GND_BK', 'GND', 'Buck regulator ground.'),
 5: ('SW_BK', 'PWR', 'Buck switch node: to the inductor (47 uH or 22 uH) or the resistor (22 ohm).'),
 6: ('CPL', 'PWR', 'Charge pump flying capacitor, low side: 47 nF to CPH.'),
 7: ('CPH', 'PWR', 'Charge pump switching node: 47 nF X5R/X7R to CPL, rated at least twice VM.'),
 8: ('CP', 'PWR', 'Charge pump output (about VM + 4.7 V): 1 uF 16 V X5R/X7R to VM.'),
 9: ('VM', 'PWR I', 'Motor and chip supply, 4.5 to 35 V. 0.1 uF plus bulk (10 uF or more) to PGND.'),
 10: ('VM', 'PWR I', 'as pin 9'),
 11: ('VM', 'PWR I', 'as pin 9'),
 12: ('PGND', 'GND', 'Power ground.'),
 13: ('OUTA', 'PWR O', 'Half-bridge output A (motor phase).'),
 14: ('OUTA', 'PWR O', 'as pin 13'),
 15: ('PGND', 'GND', 'Power ground.'),
 16: ('OUTB', 'PWR O', 'Half-bridge output B.'),
 17: ('OUTB', 'PWR O', 'as pin 16'),
 18: ('PGND', 'GND', 'Power ground.'),
 19: ('OUTC', 'PWR O', 'Half-bridge output C.'),
 20: ('OUTC', 'PWR O', 'as pin 19'),
 21: ('DRVOFF', 'I', 'High = all six switches off (coast). Low = normal. Does not put the chip to sleep.'),
 22: ('NC', '-', 'No connection, leave open (datasheet). TI EVM ties 22-25 to AGND.'),
 23: ('NC', '-', 'as pin 22'),
 24: ('NC', '-', 'as pin 22'),
 25: ('NC', '-', 'as pin 22'),
 26: ('AGND', 'GND', 'Analog ground.'),
 27: ('AVDD', 'PWR O', '3.3 V regulator output, up to 20 mA for outside parts. 1 uF 6.3 V or more to AGND.'),
 28: ('SPEED/WAKE', 'I', 'Speed command (analog, PWM duty or frequency) and wake from sleep. 1 Mohm internal pull-down.'),
 29: ('FG', 'O', 'Speed pulses, open drain; needs a pull-up to 1.8 to 5 V.'),
 30: ('SDA', 'I/O', 'I2C data, open drain.'),
 31: ('SCL', 'I', 'I2C clock input.'),
 32: ('EXT_WD', 'I', 'External watchdog input (optional).'),
 33: ('EXT_CLK', 'I', 'External clock reference input (optional).'),
 34: ('DIR', 'I', 'Direction: low = A-C-B, high = A-B-C. Datasheet: 10 k to AVDD if not used.'),
 35: ('BRAKE', 'I', 'High = brake. Datasheet: 10 k to PGND if not used.'),
 36: ('NC', '-', 'No connection, leave open (production datasheet rev. C). Pre-production documents and the C/D variants name it DACOUT.'),
 37: ('NC', '-', 'No connection, leave open (production datasheet rev. C). Pre-production documents and the C/D variants name it DACOUT.'),
 38: ('SOX', 'O', 'Current-sense amplifier output of one phase (chosen by PIN_38_CONFIG).'),
 39: ('NC', '-', 'No connection, leave open (production datasheet rev. C). Pre-production documents and the C/D variants name it ALARM.'),
 40: ('nFAULT', 'O', 'Fault flag, open drain, low = fault; needs a pull-up to 1.8 to 5 V. Held low during power-up.'),
 41: ('Thermal pad', 'GND', 'Exposed pad 3.7 x 5.7 mm: must be soldered and connected to ground (TI: AGND).'),
}
# ---- TI EVM schematic SLLU338 figure 8-6 / 8-7 (pre-production board, August 2021), hand-entered
EVM_NAME = {36: 'DACOUT2/SOx', 37: 'DACOUT1/X1', 38: 'DACOUT2/X2', 39: 'NC (net ALARM)', 41: 'PowerPAD'}
EVM = {
 1: 'C6 1 uF 6.3 V to AGND', 2: 'AGND', 3: 'FB_BUCK = VBK via net-tie; C2 22 uF 10 V to AGND', 4: 'AGND',
 5: 'SW_BUCK: R9 22 ohm fitted (L1 47 uH and L2 22 uH not fitted) to VBK', 6: 'C7 47 nF 50 V to CPH', 7: 'C7 to CPL',
 8: 'C1 1 uF 16 V to VM', 9: 'VM: C3 10 uF 63 V + C4 100 nF 100 V to PGND', 10: 'VM', 11: 'VM', 12: 'PGND',
 13: 'OUTA', 14: 'OUTA', 15: 'PGND', 16: 'OUTB', 17: 'OUTB', 18: 'PGND', 19: 'OUTC', 20: 'OUTC',
 21: 'switch: 10 k to AVDD or 10 k to AGND', 22: 'AGND', 23: 'AGND', 24: 'AGND', 25: 'AGND', 26: 'AGND',
 27: 'C5 1 uF 6.3 V to AGND', 28: 'jumper: potentiometer on AVDD or external signal', 29: 'R10 5.1 k to AVDD, to MCU',
 30: 'R14 10 k to AVDD, 0 ohm series, to MCU', 31: 'R13 10 k to AVDD, 0 ohm series, to MCU', 32: 'test point', 33: 'test point',
 34: 'switch: 10 k to AVDD or 10 k to AGND', 35: 'switch: 10 k to AVDD or 10 k to AGND', 36: 'to MCU ADC (DACOUT2/SOX)',
 37: 'to MCU ADC (DACOUT1)', 38: 'to MCU ADC (DACOUT2)', 39: 'LED from VBK via 1 k (ALARM)', 40: 'LED from VBK via 1 k, to MCU', 41: 'AGND',
}
# ---- xxxlzjxxx Allegro netlist (MCT8316A1VRGFR symbol used on an MCF8316A board), read by script
XX_NAME = {36: 'DACOUT2/SOX', 37: 'DACOUT1', 38: 'DACOUT2', 39: 'NC_5', 41: 'TPAD'}
XX = {1: 'C6 1 uF 50 V to GND', 2: 'GND', 3: 'VCC_5V_BK: L1 47 uH (SWPA5020S470) from SW_BK, 2 x 10 uF 25 V', 4: 'GND', 5: 'L1 47 uH',
      6: 'C7 47 nF 50 V to CPH', 7: 'C7 to CPL', 8: 'C8 1 uF 50 V to VM', 9: 'VCC_24V: 2 x 100 uF + fuse + SS56 diode', 10: 'VM', 11: 'VM', 12: 'GND',
      13: 'MOTOR_U', 14: 'MOTOR_U', 15: 'GND', 16: 'MOTOR_V', 17: 'MOTOR_V', 18: 'GND', 19: 'MOTOR_W', 20: 'MOTOR_W',
      21: 'R1 4.7 k + 0 ohm to header', 22: 'net NC (tied to 23,24,25,39 and a header pin)', 23: 'net NC', 24: 'net NC', 25: 'net NC', 26: 'GND',
      27: 'C1 1 uF 50 V to GND', 28: '0 ohm to header', 29: 'R4 4.7 k pull-up, 0 ohm to header', 30: 'R3 4.7 k pull-up, 0 ohm to header',
      31: 'R2 4.7 k pull-up, 0 ohm to header', 32: 'test point (not fitted)', 33: 'test point (not fitted)', 34: 'R11 10 k to GND, 0 ohm to header',
      35: 'R12 10 k to GND, 0 ohm to header', 36: '0 ohm to header', 37: '0 ohm to header', 38: '0 ohm to header', 39: 'net NC', 40: 'R7 4.7 k pull-up, 0 ohm to header', 41: 'GND'}
# ---- recommendation for our fan board (VM 9.0 V, 3.3 V controller behind FET isolator)
REC = {
 1: '1 uF X7R 6.3 V or more (0402/0603) straight to pin 2, shortest loop',
 2: 'GND (same plane as AGND and pad), short',
 3: 'buck output node: CBK 22 uF 10 V X7R (or 2 x 10 uF 25 V as in the first revision) to pin 4; nothing else on this net (5.0 V at factory settings)',
 4: 'GND at CBK',
 5: 'to R_BK 22 ohm 1 % size 1206 (0.25 W or more; about 0.11 W average at VM 9.0 V, estimate) fitted, as on the TI evaluation board; parallel UNFITTED footprint for L_BK 47 uH (saturation 1 A or more); fit ONE; keep the node small',
 6: '47 nF X7R 50 V to pin 7', 7: '47 nF X7R 50 V to pin 6', 8: '1 uF X7R 16 V or more (25/50 V used) to VM at pins 8-9',
 9: 'VM 9.0 V: 100 nF 50 V at the pins + 10 uF or more X7R 25 V close + bulk', 10: 'VM', 11: 'VM', 12: 'GND plane, vias next to the pin',
 13: 'motor U', 14: 'motor U', 15: 'GND plane', 16: 'motor V', 17: 'motor V', 18: 'GND plane', 19: 'motor W', 20: 'motor W',
 21: 'as first revision: 10 k to AVDD, pulled low by the enable FET (high = bridge off). Never leave floating by design intent (internal pull-down unconfirmed for this pin)',
 22: 'leave open (no track); optional solder-jumper to GND not needed', 23: 'leave open', 24: 'leave open', 25: 'leave open', 26: 'GND plane',
 27: '1 uF X7R 6.3 V or more to pin 26; feeds the chip-side pull-ups and isolator gates only (20 mA max.)',
 28: 'PWM speed command from the controller through 1 k to 10 k series (5 kHz PWM, 3.3 V); internal 1 Mohm pull-down; add 100 k to GND',
 29: 'to the controller through the level-safe path; pull-up 4.7 k to 10 k to 3.3 V must exist whenever the chip is powered',
 30: 'chip side of the FET isolator; 4.7 k to AVDD', 31: 'chip side of the FET isolator; 4.7 k to AVDD',
 32: 'GND (or test pad): watchdog unused', 33: 'GND (or test pad): external clock unused',
 34: '10 k to AVDD (datasheet for an unused DIR); direction is then set by DIR_INPUT or by swapping two motor leads',
 35: '10 k to GND (datasheet for an unused BRAKE)',
 36: 'leave open; test pad allowed; never ground (may be an output: DACOUT1 on other variants)', 37: 'leave open; test pad allowed; never ground',
 38: 'leave open or test pad (analog output)', 39: 'leave open; never ground (ALARM output on other variants)',
 40: 'pull-up 10 k to AVDD; bring to the controller if a wire is free (the fault can then be seen without I2C); test pad',
 41: 'GND, soldered, thermal vias to inner planes',
}

SRC_SYMS = [
 ('UL_2026 (AbhinavGarg90)', R + '/AbhinavGarg90__ece445-pcb/local_symbol.kicad_sym', 'MCF8316A1VRGFR'),
 ('UL_2026 (WROFutureEngineer)', R + '/IaMaAVerYRANdOmPerSoN__WROFutureEngineer/EDA/lib/MCF8316A/KiCADv6/2026-01-25_03-09-15.kicad_sym', 'MCF8316A'),
 ('UL_2023 (rich21044)', R + '/rich21044__Openmower-for-Landroid-WR141E/Hardware/MCF8316A/MCF8316A Module/2023-11-29_06-42-13.kicad_sym', 'MCF8316A1VRGFR'),
 ('UL_2024 (steewbsd honiq)', R + '/steewbsd__honiq/fmu/motor1.kicad_sch', 'MCF8316A1VRGFR'),
 ('SamacSys (williamthayer)', R + '/williamthayer__DaisyBoards/Daisy_Board_Brushless/Daisy_Board_Brushless.kicad_sch', 'MCF8316A1VRGFR'),
 ('hand-drawn (dfieschko)', R + '/dfieschko__Breakouts/MCF8316A PCBA/MCF8316A.kicad_sch', 'MCF8316A'),
 ('hand-drawn (murexrobotics, same symbol as dfieschko)', R + '/murexrobotics__electrical/archives/MCF8316A/MCF8316A.kicad_sch', 'MCF8316A'),
 ('hand-drawn (dulatello08)', R + '/dulatello08__neodrone/hardware/design/motor_esc1.kicad_sch', 'MCF8316A'),
 ('UL custom copy (UWMedTech)', R + '/UWMedTechRobotics__uwmtr-thruster-control-board/uwmtr-thruster-control-board-hw/uwmtr-thruster-control-board-hw-custom-symbols.kicad_sym', 'MCF8316A'),
 ('PRE-PRODUCTION lib file PMCF8316A1VRGFR (johntron, 2023 download)', R + '/johntron__astrophotography/telescope/tracking-mount/controller/symbols/PMCF8316A1VRGFR/2023-09-30_20-37-12.kicad_sym', 'PMCF8316A1VRGFR'),
 ('SISTER MCT8316A1VRGFR symbol (sqrtmo test PCB)', R + '/sqrtmo__MCF8316A_test_PCB/parts/parts.kicad_sym', 'MCT8316A1VRGFR'),
 ('VARIANT MCF8316D symbol (brown-studios minuet)', R + '/brown-studios__minuet/hardware/minuet/v4/library/MCF8316D/MCF8316D.kicad_sym', 'MCF8316D'),
]
DESIGNS = [('rich21044 module (A, UL symbol; I2C ACK only, motor not proven)', 'rich21044', 'U1'),
           ('sqrtmo test PCB (A chip on MCT symbol; has a working-looking driver)', 'sqrtmo', 'IC1'),
           ('AbhinavGarg90 battlebot (A)', 'abhinav', 'U5'),
           ('johntron telescope (A; symbol lacks pins 2,18,21,26: flawed)', 'johntron', 'U1'),
           ('steewbsd honiq (A; 2.2 uH buck: off-datasheet)', 'honiq', 'U4'),
           ('williamthayer DaisyBoard (A; buck and pad unconnected: flawed)', 'daisy', 'IC1'),
           ('dfieschko breakout (A, 2022; buck unconnected: flawed)', 'dfieschko', 'U1'),
           ('WROFutureEngineer (A; FG/SDA/SCL shorted: flawed)', 'wro', 'U1'),
           ('dulatello08 neodrone (A; WRONG footprint, 2.2 uH)', 'neodrone', 'U3'),
           ('VARIANT D: brown-studios Minuet v4 fan controller', 'minuet4', 'U4')]


def norm(n):
    n = (n or '').upper().replace('~{', '').replace('}', '').replace(' ', '').replace('_', '')
    n = n.replace('OUTA1', 'OUTA').replace('OUTA2', 'OUTA').replace('OUTB1', 'OUTB').replace('OUTB2', 'OUTB').replace('OUTC1', 'OUTC').replace('OUTC2', 'OUTC')
    for k in ('VM', 'PGND', 'NC'):
        if n.startswith(k) and n[len(k):].isdigit():
            n = k
    if n in ('NFAULT', 'FAULTN', 'FAULT'):
        n = 'NFAULT'
    if n in ('SPEED/WAKE', 'SPEEDWAKE'):
        n = 'SPEED/WAKE'
    if n in ('THERMALPAD', 'EP', 'GND', 'GNDPAD', 'TPAD', 'POWERPAD', '41', 'EXP'):
        n = 'PAD'
    return n


def main(outp):
    syms = [(label, pins_from(path, sub)) for label, path, sub in SRC_SYMS]
    designs = []
    for label, d, ref in DESIGNS:
        j = json.load(open('%s/%s/matrix.json' % (W, d)))
        inst = [x for x in j if x['ref'] == ref][0]
        designs.append((label, {p['pin']: p for p in inst['pins']}))
    ours = pins_from('/home/user/panhalo/proto/pcb/lib_power/pwr.kicad_sym', 'MCF8316A_RGF')
    hdr = ['pin', 'name_datasheet_SLLSFI0C', 'type', 'function'] + [l for l, _ in syms] + ['TI EVM schematic SLLU338 (pre-production, 2021)', 'xxxlzjxxx Allegro (MCT8316A symbol)'] + \
          ['independent_A_sources_agreeing', 'status', 'first_revision_symbol_name', 'first_revision_symbol_ok'] + \
          ['connects: TI EVM (SLLU338)', 'connects: xxxlzjxxx (A board, 24 V)'] + ['connects: ' + l for l, _ in designs] + ['recommended_for_fan_board']
    rows = []
    summary = {'agree3': 0, 'total': 0, 'notes': []}
    for pin in range(1, 42):
        name, typ, func = DS[pin]
        row = [pin, name, typ, func]
        nd = norm(name) if pin != 41 else 'PAD'
        fam = {}
        for label, pm in syms:
            key = str(pin)
            nm = pm.get(key)
            if nm is None and pin == 41:
                nm = pm.get('0')          # dfieschko numbers the pad 0
            row.append('(pin not in symbol)' if nm is None else (nm if nm != '' else '(unnamed)'))
            if label.startswith(('PRE-PRODUCTION', 'SISTER', 'VARIANT')):
                continue
            family = 'UL' if label.startswith('UL') else label.split(' (')[0] + label.split('(')[1][:4]
            if label.startswith('hand-drawn (murex'):
                family = 'hand-drawndfie'
            if nm is None:
                st = 'absent'
            elif nm == '':
                st = 'unnamed'
            else:
                st = 'agree' if norm(nm) == nd else 'DIFFER:' + nm
            fam.setdefault(family, []).append(st)
        row.append(EVM_NAME.get(pin, DS[pin][0]))
        row.append(XX_NAME.get(pin, DS[pin][0]))
        # count independent families: datasheet (1) + each family whose members all agree
        n = 1
        differ = []
        soft = 0
        for family, sts in fam.items():
            if any(s.startswith('DIFFER') for s in sts):
                differ.append(family + ' ' + ';'.join(sts))
            elif all(s == 'agree' for s in sts):
                n += 1
            elif nd == 'NC' and all(s in ('unnamed', 'absent', 'agree') for s in sts):
                soft += 1
        status = 'agreed by %d independent sources' % n
        if soft:
            status += ' (+%d consistent: pin unnamed or not drawn)' % soft
        if differ:
            status = 'DISAGREEMENT: ' + ' | '.join(differ)
        if pin in (36, 37, 39):
            status += '; pre-production documents (EVM guide 2021, PMCF8316A1VRGFR library) and the C/D variants give a function (DACOUT/ALARM): leave open'
        if pin == 38:
            status += '; pre-production documents call it DACOUT2/X2'
        row += [n, status]
        on = ours.get(str(pin), '')
        ok = 'yes' if norm(on) == nd else 'NO'
        row += [on, ok]
        row += [EVM[pin], XX[pin]]
        for label, pm in designs:
            p = pm.get(str(pin))
            if not p:
                row.append('(pin not in symbol)')
                continue
            net = p['net']
            if net.startswith('unconnected-'):
                row.append('not connected')
                continue
            ne = p['neigh']
            if len(ne) > 6:
                txt = net + ': ' + '; '.join(ne[:5]) + ' ... (+%d)' % (len(ne) - 5)
            else:
                txt = net + (': ' + '; '.join(ne) if ne else '')
            row.append(txt)
        row.append(REC[pin])
        rows.append(row)
        summary['total'] += 1
        if n >= 3:
            summary['agree3'] += 1
        else:
            summary['notes'].append((pin, name, n, status))
    with open(outp, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(hdr)
        w.writerows(rows)
    print("rows", len(rows), "pins agreed by >=3 independent sources:", summary['agree3'], "of", summary['total'])
    for x in summary['notes']:
        print("  fewer than 3:", x)
    bad = [(r[0], r[1], r[hdr.index('first_revision_symbol_name')]) for r in rows if r[hdr.index('first_revision_symbol_ok')] != 'yes']
    print("first-revision symbol name differences:", bad)
    for r in rows:
        print(r[0], r[1], '|', r[hdr.index('independent_A_sources_agreeing')], '|', r[hdr.index('status')][:150])


if __name__ == '__main__':
    main(sys.argv[1])
