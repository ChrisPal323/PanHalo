#!/usr/bin/env python3
"""Extract the three motor-parameter look-up tables (code -> value) from the datasheet text.
usage: ds_lut.py DATASHEET.txt OUT.json"""
import sys, re, json
lines = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\n')
tables = {}
names = [('MOTOR_RES', 'Motor Resistance Look-Up Table'), ('MOTOR_IND', 'Motor Inductance Look-Up Table'), ('MOTOR_BEMF_CONST', 'Motor BEMF Constant Look-Up Table')]
idx = {}
for i, l in enumerate(lines):
    for key, title in names:
        if title.lower() in l.lower() and key not in idx and 'Table' in l:
            idx[key] = i
order = sorted(idx.items(), key=lambda kv: kv[1])
for n, (key, start) in enumerate(order):
    # stop at the next numbered sub-section heading after the table starts
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if re.match(r'^7\.3\.1[23](\.\d+)?\s+[A-Z]', lines[j]):
            end = j
            break
    d = {}
    for l in lines[start:end]:
        for m in re.finditer(r'0x([0-9A-Fa-f]{2})\s+([0-9]+(?:\.[0-9]+)?|Self)', l):
            code = int(m.group(1), 16)
            val = m.group(2)
            d[code] = None if val == 'Self' else float(val)
    tables[key] = d
    print(key, 'entries', len(d), 'missing', [hex(c) for c in range(256) if c not in d][:10])
json.dump({k: {('0x%02X' % c): v for c, v in sorted(t.items())} for k, t in tables.items()}, open(sys.argv[2], 'w'), indent=0)
