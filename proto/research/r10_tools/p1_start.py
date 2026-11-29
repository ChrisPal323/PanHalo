#!/usr/bin/env python3
"""Proposed FIRST-BENCH register set for the P1 fan motor (FlyFishRC Flash 2004 1800KV, 7 pole pairs, VM 9.0 V).
Every value here is an ESTIMATE to start tuning from, not a tested configuration.
Method: start from the factory content (TI datasheet table 8-3 = chip read-back) and change named fields only;
reserved bits keep their factory values.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from configs import CONFIGS, ORDER

# register -> {field: (raw value, reason)}
CHANGES = {
 'ISD_CONFIG': {
   'BRK_TIME': (0x6, 'brake before start 500 ms instead of 5 s (light wheel) [est.]'),
 },
 'MOTOR_STARTUP1': {
   'MTR_STARTUP': (0x0, 'align start (TI: IPD is unsuitable for low-inertia fans)'),
   'ALIGN_TIME': (0x6, '500 ms [est.; factory 3 s]'),
   'ALIGN_OR_SLOW_CURRENT_ILIMIT': (0x4, '1.5 A align current [est.]'),
 },
 'MOTOR_STARTUP2': {
   'OL_ILIMIT': (0x5, '2.0 A open-loop current [est.]'),
   'OL_ACC_A1': (0x9, '100 Hz/s open-loop ramp [est.; tune 25 to 250 Hz/s]'),
 },
 'CLOSED_LOOP1': {
   'CL_ACC': (0xB, '200 Hz/s [est.]'),
   'CL_DEC_CONFIG': (0x1, 'deceleration = acceleration setting'),
   'CL_DEC': (0xB, '200 Hz/s [est.]'),
   'PWM_FREQ_OUT': (0xA, '60 kHz for a low-inductance motor [est.; 40 to 75 kHz wanted]'),
   'PWM_MODE': (0x0, 'continuous space-vector modulation (lower ripple)'),
   'FG_SEL': (0x1, 'FG pulses only in closed loop: the controller sees "running" without I2C'),
   'FG_DIV': (0x1, 'one FG pulse per electrical cycle = 7 per turn'),
   'FG_CONFIG': (0x0, 'FG active while driven, released high in standby'),
   'AVS_EN': (0x1, 'anti voltage surge ON: VM comes from a step-up converter that cannot absorb energy'),
   'LOW_SPEED_RECIRC_BRAKE_EN': (0x0, 'Hi-Z'),
 },
 'CLOSED_LOOP2': {
   'MOTOR_RES': (0x3E, '0.135 ohm per phase = half of 0.27 ohm phase-to-phase [to be measured]'),
   'MOTOR_IND': (0x0A, '0.015 mH per phase [GUESS: measure, or write 0 to let MPET measure]'),
 },
 'CLOSED_LOOP3': {
   'MOTOR_BEMF_CONST': (0x00, '0 = let MPET measure on the first bench run (expected about 0x13 = 2.8 mV/Hz, est. from 1800 KV)'),
 },
 'CLOSED_LOOP4': {
   'MAX_SPEED': (9000, '1,500 Hz electrical (= 9000/6), the top of TI recommended range; 12,000 rpm = 1,400 Hz = 93.3 %'),
 },
 'FAULT_CONFIG1': {
   'ILIMIT': (0x8, '3.5 A peak phase current limit [est.; 2.1 A rms = 3.0 A peak]'),
   'HW_LOCK_ILIMIT': (0xF, '8 A comparator limit (above ripple peaks)'),
   'LOCK_ILIMIT': (0xB, '5.0 A [est.]'),
   'LOCK_ILIMIT_MODE': (0x4, 'retry after LCK_RETRY, then latch with outputs Hi-Z'),
   'LOCK_ILIMIT_DEG': (0x5, '2.5 ms [est.; factory 0.05 ms]'),
   'LCK_RETRY': (0x2, '1 s'),
   'MTR_LCK_MODE': (0x4, 'retry, then latch with outputs Hi-Z'),
 },
 'FAULT_CONFIG2': {
   'ABNORMAL_BEMF_THR': (0x3, '40 % (factory)'),
   'NO_MTR_THR': (0x0, '0.05 A (TI tuning guide)'),
   'HW_LOCK_ILIMIT_MODE': (0x4, 'retry, then latch with outputs Hi-Z'),
   'HW_LOCK_ILIMIT_DEG': (0x7, '7 us [est.]'),
   'MIN_VM_MOTOR': (0x4, '6 V: fault if the 9.0 V rail sags'),
   'MIN_VM_MODE': (0x1, 'clears by itself'),
   'MAX_VM_MOTOR': (0x1, '20 V (lowest setting)'),
   'MAX_VM_MODE': (0x1, 'clears by itself'),
   'AUTO_RETRY_TIMES': (0x2, '3 tries'),
 },
 'PIN_CONFIG': {
   'BRAKE_INPUT': (0x2, 'ignore the BRAKE pin: never brake'),
   'SPEED_MODE': (0x1, 'speed = duty cycle of the PWM on SPEED/WAKE'),
 },
 'DEVICE_CONFIG1': {
   'BUS_VOLT': (0x0, '15 V range for a 9 V bus (TI tuning guide value) [check]'),
 },
 'DEVICE_CONFIG2': {
   'SLEEP_ENTRY_TIME': (0x3, '200 ms: a low PWM duty must not look like "stop"'),
   'DEV_MODE': (0x0, 'standby (I2C stays alive with SPEED low); never sleep'),
 },
 'PERI_CONFIG1': {
   'DIR_INPUT': (0x1, 'ignore the DIR pin: OUTA-OUTB-OUTC (swap two motor leads or use 0x2 to reverse)'),
   'SELF_TEST_ENABLE': (0x0, 'keep OFF (see traps)'),
   'SPEED_RANGE_SEL': (0x0, 'PWM input 325 Hz to 95 kHz (factory setting is 10 to 325 Hz)'),
 },
 'GD_CONFIG1': {
   'OVP_SEL': (0x1, 'over-voltage stop at about 22 V instead of 34 V (rail parts are 25 V parts)'),
 },
}
BASE = 'TI_datasheet_table_8_3'


def build(regs_json):
    regs = {r['name']: r for r in json.load(open(regs_json))}
    out = {}
    notes = {}
    for rn in ORDER:
        v = CONFIGS[BASE][rn] & 0x7FFFFFFF
        for fname, (raw, why) in CHANGES.get(rn, {}).items():
            fs = [f for f in regs[rn]['fields'] if f['name'] == fname]
            if not fs:
                raise SystemExit('unknown field %s.%s' % (rn, fname))
            if len(fs) > 1:
                raise SystemExit('ambiguous field %s.%s' % (rn, fname))
            f = fs[0]
            width = f['hi'] - f['lo'] + 1
            if raw >= (1 << width):
                raise SystemExit('value too large for %s.%s' % (rn, fname))
            mask = ((1 << width) - 1) << f['lo']
            v = (v & ~mask) | (raw << f['lo'])
            notes[(rn, fname)] = why
        out[rn] = v
    return out, notes


if __name__ == '__main__':
    regs_json = sys.argv[1]
    vals, notes = build(regs_json)
    from regdecode import load, decode
    regs, by_name, by_addr = load(regs_json)
    for rn in ORDER:
        base = CONFIGS[BASE][rn]
        print("%-18s 0x%02X  factory 0x%08X  ->  P1 start 0x%08X%s" % (rn, by_name[rn]['addr'], base, vals[rn], '' if base == vals[rn] else '   *'))
    if '--decode' in sys.argv:
        for rn in ORDER:
            print("== %s = 0x%08X" % (rn, vals[rn]))
            for name, hi, lo, raw, mean in decode(by_name[rn], vals[rn]):
                if name in ('RESERVED', 'PARITY'):
                    continue
                tag = ' <-- changed: ' + notes[(rn, name)] if (rn, name) in notes else ''
                print("   %-34s = 0x%X %s%s" % (name, raw, mean[:60], tag))
