#!/usr/bin/env python3
"""Compare bit-field definitions of two structured drivers with the datasheet register map.
 - MikroE brushless33.h: #define BRUSHLESS33_<REG>_<FIELD>_MASK 0x........
 - sqrtmo regs.py: {"REG" : 0xADDR, 'LAYOUT':{ 'FIELD' :_b(lo[,hi]), ...
usage: drv_fields.py REGS_A.json MIKROE_H SQRTMO_PY OUT.json
"""
import sys, re, json

regs = json.load(open(sys.argv[1]))
by_name = {r['name']: r for r in regs}

# ---- MikroE masks grouped by register
mik = {}
order = sorted(by_name, key=len, reverse=True)
alias = {'FAULT_STATUS_GATE_DRIVER': 'GATE_DRIVER_FAULT_STATUS', 'FAULT_STATUS_CONTROLLER': 'CONTROLLER_FAULT_STATUS'}
for line in open(sys.argv[2], encoding='utf-8', errors='replace'):
    m = re.match(r'\s*#define\s+BRUSHLESS33_([A-Z0-9_]+?)\s+0x([0-9A-Fa-f]{8})ul', line)
    if not m:
        continue
    ident, val = m.group(1), int(m.group(2), 16)
    if ident.startswith('DEFAULT_') or ident.startswith('EREG') or ident.startswith('RREG'):
        continue
    reg = None
    for a, real in alias.items():
        if ident.startswith(a + '_'):
            reg, fld = real, ident[len(a) + 1:]
    if reg is None:
        for n in order:
            if ident.startswith(n + '_'):
                reg, fld = n, ident[len(n) + 1:]
                break
    if reg:
        mik.setdefault(reg, []).append((fld, val))

# ---- sqrtmo layouts
sq = {}
text = open(sys.argv[3], encoding='utf-8', errors='replace').read()
cur = None
for line in text.split('\n'):
    m = re.search(r'\{\s*["\']([A-Z0-9_]+)["\']\s*:\s*0x([0-9A-Fa-f]+)', line)
    if m:
        cur = m.group(1)
        sq[cur] = []
        continue
    m = re.search(r'["\']([A-Za-z0-9_]+)["\']\s*:\s*_b\(\s*(\d+)\s*(?:,\s*(\d+)\s*)?\)', line)
    if m and cur:
        lo = int(m.group(2))
        hi = int(m.group(3)) if m.group(3) else lo
        sq[cur].append((m.group(1), lo, hi))

res = []
tot = mik_ok = mik_missing = mik_diff = sq_ok = sq_missing = sq_diff = 0
problems = []
for r in regs:
    for f in r['fields']:
        if f['name'] == 'RESERVED':
            continue
        tot += 1
        mask = ((1 << (f['hi'] - f['lo'] + 1)) - 1) << f['lo']
        # MikroE: any mask equal?
        mstat = 'n/a'
        if r['name'] in mik:
            if any(v == mask for _, v in mik[r['name']]):
                mstat = 'agree'
                mik_ok += 1
            else:
                # overlapping but different?
                ov = [(n, v) for n, v in mik[r['name']] if v & mask]
                if ov:
                    mstat = 'DIFFER ' + ','.join('%s=0x%08X' % x for x in ov)
                    mik_diff += 1
                    problems.append((r['name'], f['name'], 'mikroe', mstat, '0x%08X' % mask))
                else:
                    mstat = 'not defined'
                    mik_missing += 1
        sstat = 'n/a'
        if r['name'] in sq:
            if any(lo == f['lo'] and hi == f['hi'] for _, lo, hi in sq[r['name']]):
                sstat = 'agree'
                sq_ok += 1
            else:
                ov = [(n, lo, hi) for n, lo, hi in sq[r['name']] if not (hi < f['lo'] or lo > f['hi'])]
                if ov:
                    sstat = 'DIFFER ' + ','.join('%s[%d:%d]' % (n, hi, lo) for n, lo, hi in ov)
                    sq_diff += 1
                    problems.append((r['name'], f['name'], 'sqrtmo', sstat, '[%d:%d]' % (f['hi'], f['lo'])))
                else:
                    sstat = 'not defined'
                    sq_missing += 1
        res.append(dict(reg=r['name'], field=f['name'], hi=f['hi'], lo=f['lo'], mikroe=mstat, sqrtmo=sstat))
print("datasheet non-reserved fields:", tot)
print("MikroE : agree %d, differ %d, not defined %d" % (mik_ok, mik_diff, mik_missing))
print("sqrtmo : agree %d, differ %d, not defined %d" % (sq_ok, sq_diff, sq_missing))
for p in problems:
    print("  ", p)
json.dump(res, open(sys.argv[4], 'w'), indent=1)
