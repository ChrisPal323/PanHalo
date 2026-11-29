#!/usr/bin/env python3
"""Write R10_mcf8316a_registers.csv and R10_mcf8316a_regs.h from the parsed datasheet register map (A variant,
SLLSFI0C copy found in GitHub repositories), the driver cross-checks and the example register sets.
usage: make_regs.py OUT_DIR
"""
import sys, os, json, csv, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from configs import CONFIGS, ORDER
from regdecode import meaning
import p1_start

W = os.environ['R10_SCRATCH'] + '/r10_work'   # session scratch directory holding r10_work/
REGS = W + '/ds/regs_A.json'
regs = json.load(open(REGS))
addrs = json.load(open(W + '/drv_addrs_A.json'))
fields_x = {(d['reg'], d['field'], d['hi'], d['lo']): d for d in json.load(open(W + '/drv_fields_A.json'))}
variant = {d['name']: d for d in json.load(open(W + '/ds/variant_diff.json'))}
lut = json.load(open(W + '/ds/lut_A.json'))
p1, p1notes = p1_start.build(REGS)

SECTION = {'7.7.1': 'EEPROM shadow: algorithm configuration', '7.7.2': 'EEPROM shadow: fault configuration', '7.7.3': 'EEPROM shadow: hardware configuration',
           '7.7.4': 'EEPROM shadow: internal algorithm configuration', '7.8.1': 'RAM: fault status', '7.8.2': 'RAM: system status',
           '7.8.3': 'RAM: device control', '7.8.4': 'RAM: algorithm control', '7.8.5': 'RAM: algorithm variables (read only)'}


def fix(s):
    s = s.replace(' | ', ' ').replace('/ 227', '/ 2^27').replace('/227', '/2^27').replace('* 227', '* 2^27')
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def split_desc(desc):
    parts = [p.strip() for p in desc.split(' | ')]
    enums, text = [], []
    cur = None
    for p in parts:
        m = re.match(r'^([0-9A-Fa-f]+)h\s*=\s*(.*)$', p)
        if m:
            cur = [m.group(1).upper(), m.group(2)]
            enums.append(cur)
        elif cur is not None and enums and not re.match(r'^[A-Z]', p[:1] or 'x') or (cur is not None and len(p) < 70 and not p.endswith('.') and enums and p and p[0].islower()):
            cur[1] += ' ' + p
        elif cur is not None and enums and len(enums[-1][1]) > 0 and (enums[-1][1].endswith(('of', ';', ',', 'is', 'in', 'to', 'by', 'exceed', 'Gate', 'nFAULT', 'retries', 'recirculation', 'low-side', 'high-', 'All-high', 'All', 'are', 'FETs')) ):
            cur[1] += ' ' + p
        else:
            text.append(p)
            cur = None
    return ' '.join(text), enums


def src_for_reg(name, addr):
    out = ['datasheet']
    for label in ('mikroe', 'sqrtmo', 'pfostenberg', 'hkesoglu', 'jnavudu2', 'tettou771'):
        d = addrs.get(label, {})
        if name in d:
            if d[name] == addr:
                out.append(label)
            elif label == 'pfostenberg' and name in ('MOTOR_STARTUP1', 'MOTOR_STARTUP2', 'CLOSED_LOOP1', 'CLOSED_LOOP2', 'CLOSED_LOOP3', 'CLOSED_LOOP4', 'FAULT_CONFIG1', 'FAULT_CONFIG2', 'ALGO_CTRL1'):
                out.append('pfostenberg')       # the differing hit was its MCT8316A (sister chip) table; the MCF8316A line agrees
            else:
                out.append('%s:DIFFERS(0x%X)' % (label, d[name]))
    return out


def main(outdir):
    rows = []
    hdr = ['memory', 'address_hex', 'register', 'register_address_agreed_by', 'n_sources', 'variant_note', 'bit_hi', 'bit_lo', 'mask_hex', 'field', 'access',
           'reset_in_register_table', 'meaning', 'value_codes', 'field_check_mikroe', 'field_check_sqrtmo',
           'factory_TI_table_8_3', 'TI_tuning_guide_table_3_1', 'MikroE_A2212_1000KV', 'sqrtmo_A2212_base', 'pfostenberg_example', 'P1_first_bench_PROPOSAL_est', 'P1_note']
    for r in regs:
        sec = '.'.join(r['section'].split('.')[:3])
        srcs = src_for_reg(r['name'], r['addr'])
        v = variant.get(r['name'], {})
        vn = 'C: %s %s; D: %s %s' % (v.get('C', '-'), v.get('A_vs_C', ''), v.get('D', '-'), v.get('A_vs_D', ''))
        if r['name'] in ('DEV_CTRL', 'ALGO_CTRL1', 'ALGO_CTRL2'):
            vn += ' (C/D: 0xEA is called ALGO_CTRL1, 0xEC ALGO_DEBUG1, 0xEE ALGO_DEBUG2: layouts differ)'
        for f in r['fields']:
            width = f['hi'] - f['lo'] + 1
            mask = ((1 << width) - 1) << f['lo']
            text, enums = split_desc(f['desc'])
            x = fields_x.get((r['name'], f['name'], f['hi'], f['lo']), {})
            row = [SECTION.get(sec, sec), '0x%03X' % r['addr'], r['name'], '+'.join(srcs), len([s for s in srcs if 'DIFFERS' not in s]), vn,
                   f['hi'], f['lo'], '0x%08X' % mask, f['name'], f['type'], f['reset'], fix(text)[:260],
                   '; '.join('%s=%s' % (c, fix(m)) for c, m in enums)[:1500],
                   x.get('mikroe', '') if f['name'] != 'RESERVED' else '', x.get('sqrtmo', '') if f['name'] != 'RESERVED' else '']
            if r['name'] in ORDER:
                for cfg in ('TI_datasheet_table_8_3', 'TI_tuning_guide_table_3_1', 'MikroE_A2212_13T_1000KV', 'sqrtmo_A2212_MY_base', 'pfostenberg_example'):
                    raw = (CONFIGS[cfg][r['name']] >> f['lo']) & ((1 << width) - 1)
                    m = meaning(f['desc'], raw)
                    row.append('0x%X%s' % (raw, (' (' + fix(m)[:40] + ')') if m else ''))
                raw = (p1[r['name']] >> f['lo']) & ((1 << width) - 1)
                m = meaning(f['desc'], raw)
                row.append('0x%X%s' % (raw, (' (' + fix(m)[:40] + ')') if m else ''))
                row.append(p1notes.get((r['name'], f['name']), 'factory value kept' if f['name'] not in ('PARITY',) else 'written as 0; the chip keeps its own even-parity bit'))
            else:
                row += [''] * 7
            rows.append(row)
    with open(os.path.join(outdir, 'R10_mcf8316a_registers.csv'), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(hdr)
        w.writerows(rows)
    print('registers.csv rows:', len(rows))

    # ---------------- C header
    L = []
    A = L.append
    A('/*')
    A(' * R10_mcf8316a_regs.h  -  DRAFT register definitions for the TI MCF8316A (A variant ONLY).')
    A(' *')
    A(' * Generated by research/r10_tools/make_regs.py from the register chapter of a copy of TI datasheet')
    A(' * SLLSFI0C (rev. C, June 2023) found in public GitHub repositories, cross-checked against two')
    A(' * independent drivers (MikroElektronika Brushless 33 Click library; sqrtmo/MCF8316A_driver).')
    A(' * Names, addresses and bit positions are facts of the chip. See R10_mcf8316a_open_designs.md.')
    A(' *')
    A(' * DO NOT use with the MCF8316C / MCF8316C-Q1 / MCF8316D / MCF8315x / MCF8329A / MCT8316A:')
    A(' * the shadow registers sit at the same addresses but the bit fields differ, and the control')
    A(' * registers and RAM variables are at other addresses.')
    A(' *')
    A(' * STATUS: draft; compiles, but has never talked to a chip. Check each field you use against the datasheet.')
    A(' */')
    A('#ifndef R10_MCF8316A_REGS_H')
    A('#define R10_MCF8316A_REGS_H')
    A('')
    A('#include <stdint.h>')
    A('')
    A('/* ---- I2C target address ------------------------------------------------------------------ */')
    A('#define MCF8316A_I2C_ADDR_DEFAULT      0x01u  /* 7-bit; DEVICE_CONFIG1.I2C_TARGET_ADDR; a change needs an EEPROM write and a power cycle */')
    A('')
    A('/* ---- 24-bit control word, sent MSB first after the address byte ------------------------- */')
    A('#define MCF8316A_CW_OP_READ            0x800000u /* bit 23: 1 = read, 0 = write */')
    A('#define MCF8316A_CW_CRC_EN             0x400000u /* bit 22: 1 = a CRC-8 byte follows the data */')
    A('#define MCF8316A_CW_DLEN_16            0x000000u /* bits 21-20 = 00b: 2 data bytes */')
    A('#define MCF8316A_CW_DLEN_32            0x100000u /* 01b: 4 data bytes */')
    A('#define MCF8316A_CW_DLEN_64            0x200000u /* 10b: 8 data bytes = two 32-bit registers, addr then addr + 2 */')
    A('#define MCF8316A_CW_MEM_SEC_SHIFT      16        /* bits 19-16, 0 for all registers listed here */')
    A('#define MCF8316A_CW_MEM_PAGE_SHIFT     12        /* bits 15-12, 0 for all registers listed here */')
    A('#define MCF8316A_CW_MEM_ADDR_MASK      0x000FFFu /* bits 11-0 */')
    A('#define MCF8316A_CW(read, crc, dlen, addr) \\')
    A('    (((read) ? MCF8316A_CW_OP_READ : 0u) | ((crc) ? MCF8316A_CW_CRC_EN : 0u) | (dlen) | ((uint32_t)(addr) & MCF8316A_CW_MEM_ADDR_MASK))')
    A('/* Data bytes go least-significant byte first. CRC-8: polynomial 0x07, start value 0xFF, MSB first, no reflection,')
    A(' * no final XOR; over (addr<<1|0), 3 control bytes, [for a read: (addr<<1|1)], data bytes. Check: one byte 0x12 -> 0x8D. */')
    A('#define MCF8316A_CRC8_POLY             0x07u')
    A('#define MCF8316A_CRC8_INIT             0xFFu')
    A('#define MCF8316A_I2C_BYTE_GAP_US       100u      /* TI: at least 100 us between bytes; the A variant cannot stretch the clock */')
    A('#define MCF8316A_I2C_NACK_RETRIES      5u        /* TI application note SLLA662 */')
    A('#define MCF8316A_EEPROM_WAIT_MS        100u      /* wait after an EEPROM write or read command (datasheet 7.6.1) */')
    A('')
    A('/* ---- commands written to DEV_CTRL (0xEA) ------------------------------------------------- */')
    A('#define MCF8316A_CMD_EEPROM_WRITE      0x8A500000u /* EEPROM_WRT | EEPROM_WRITE_ACCESS_KEY = 0xA5: shadow -> EEPROM (motor stopped) */')
    A('#define MCF8316A_CMD_EEPROM_READ       0x40000000u /* EEPROM -> shadow registers (motor stopped) */')
    A('#define MCF8316A_CMD_CLR_FLT           0x20000000u /* clear latched faults */')
    A('#define MCF8316A_CMD_CLR_FLT_RETRY     0x10000000u /* clear the fault retry count */')
    A('')
    A('/* ---- scaling ------------------------------------------------------------------------------ */')
    A('#define MCF8316A_MAX_SPEED_FROM_HZ(hz)   ((uint32_t)((hz) * 6u))        /* CLOSED_LOOP4.MAX_SPEED = electrical Hz x 6 (14 bits) */')
    A('#define MCF8316A_Q27                     134217728.0f                   /* 2^27 */')
    A('#define MCF8316A_SPEED_HZ(raw, max_hz)   ((float)(int32_t)(raw) / MCF8316A_Q27 * (max_hz))   /* SPEED_FDBK, FG_SPEED_FDBK, SPEED_REF_* */')
    A('#define MCF8316A_CURRENT_A(raw)          ((float)(int32_t)(raw) / MCF8316A_Q27 * 1.25f)      /* BUS_CURRENT, PHASE_CURRENT_x, ID, IQ, *_REF_* ; see note */')
    A('#define MCF8316A_VM_VOLT(raw)            ((float)(int32_t)(raw) * 60.0f / MCF8316A_Q27)      /* VM_VOLTAGE */')
    A('#define MCF8316A_SPEED_CMD_FULL_SCALE    32767u  /* ALGO_CTRL1.DIGITAL_SPEED_CTRL, 15 bits: ASSUMED 32767 = 100 % (not stated in the field text) */')
    A('/* note: the current formula is the one in the register text ("Ia (A) = (PHASE_CURRENT_A / 2^27) * 1.25"). No open driver')
    A(' * checks it against an instrument: compare with a current probe before trusting it. */')
    A('')
    A('/* ---- register addresses (12-bit MEM_ADDR; each address is a 16-bit location, registers are 32 bits) -- */')
    last = None
    for r in regs:
        sec = SECTION.get('.'.join(r['section'].split('.')[:3]), '')
        if sec != last:
            A('/* %s */' % sec)
            last = sec
        A('#define MCF8316A_REG_%-26s 0x%03Xu' % (r['name'], r['addr']))
    A('')
    A('/* ---- bit fields: <REG>_<FIELD>_MASK and _SHIFT; <REG>_RESERVED_MASK = bits to leave as read ---- */')
    for r in regs:
        if all(f['name'] in ('RESERVED',) or (f['hi'] == 31 and f['lo'] == 0) for f in r['fields']):
            continue
        A('')
        A('/* %s (0x%03X) */' % (r['name'], r['addr']))
        res = 0
        seen = {}
        for f in r['fields']:
            width = f['hi'] - f['lo'] + 1
            mask = ((1 << width) - 1) << f['lo']
            if f['name'] == 'RESERVED':
                res |= mask
                continue
            nm = f['name']
            if nm in seen:
                nm = nm + '_B'
            seen[nm] = 1
            text, enums = split_desc(f['desc'])
            short = fix(text)[:70]
            A('#define MCF8316A_%s_%s_MASK  0x%08Xu /* [%d:%d] %s */' % (r['name'], nm, mask, f['hi'], f['lo'], short))
            A('#define MCF8316A_%s_%s_SHIFT %du' % (r['name'], nm, f['lo']))
        if res:
            A('#define MCF8316A_%s_RESERVED_MASK 0x%08Xu' % (r['name'], res))
    A('')
    A('/* ---- algorithm states (ALGORITHM_STATE, 0x210) ---------------------------------------- */')
    st = [f for r in regs if r['name'] == 'ALGORITHM_STATE' for f in r['fields'] if f['name'] == 'ALGORITHM_STATE'][0]
    _, enums = split_desc(st['desc'])
    for c, m in enums:
        A('#define MCF8316A_STATE_%-40s 0x%02Xu' % (fix(m).replace(' ', '_'), int(c, 16)))
    A('')
    A('/* ---- factory content of the EEPROM (datasheet table 8-3; a chip read-back in sqrtmo/MCF8316A_driver')
    A(' *      shows the same values plus an even-parity bit in bit 31, which the chip keeps itself) ---- */')
    for rn in ORDER:
        A('#define MCF8316A_FACTORY_%-18s 0x%08Xu' % (rn, CONFIGS['TI_datasheet_table_8_3'][rn]))
    A('')
    A('/* ---- PROPOSAL, UNTESTED: first-bench values for the P1 fan motor (FlyFishRC Flash 2004 1800KV, 7 pole pairs,')
    A(' *      VM 9.0 V). Factory values with named fields changed; see section 4 of the report. Tune before use. ---- */')
    for rn in ORDER:
        A('#define MCF8316A_P1_START_%-18s 0x%08Xu' % (rn, p1[rn]))
    A('')
    A('/* ---- motor parameter codes: MOTOR_RES (ohm, phase to centre) and MOTOR_IND (mH, phase to centre) share one table;')
    A(' *      MOTOR_BEMF_CONST in mV/Hz = 100 x the same number. Code 0 = "measure with MPET". Values in micro-units. ---- */')
    A('#ifdef MCF8316A_REGS_INCLUDE_LUT')
    A('static const uint32_t mcf8316a_motor_lut_micro[256] = { /* micro-ohm / nano-henry; BEMF in mV/Hz = value / 10000 */')
    vals = []
    for i in range(256):
        v = lut['MOTOR_RES']['0x%02X' % i]
        vals.append(0 if v is None else int(round(v * 1e6)))
    for i in range(0, 256, 8):
        A('    ' + ', '.join('%8du' % x for x in vals[i:i + 8]) + ',')
    A('};')
    A('#endif')
    A('')
    A('#endif /* R10_MCF8316A_REGS_H */')
    with open(os.path.join(outdir, 'R10_mcf8316a_regs.h'), 'w') as fh:
        fh.write('\n'.join(L) + '\n')
    print('header lines:', len(L))


if __name__ == '__main__':
    main(sys.argv[1])
