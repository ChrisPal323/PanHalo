#!/usr/bin/env python3
"""Decode the example register sets field by field and print those fields where they differ.
usage: cfg_compare.py REGS_A.json [--all]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from configs import CONFIGS, ORDER
from regdecode import load, decode
regs, by_name, by_addr = load(sys.argv[1])
names = list(CONFIGS)
show_all = '--all' in sys.argv
print("field | " + " | ".join(names))
for rn in ORDER:
    reg = by_name[rn]
    dec = {n: {f[0] + ('[%d]' % f[1] if False else ''): (f[3], f[4]) for f in decode(reg, CONFIGS[n][rn])} for n in names}
    for f in reg['fields']:
        if f['name'] == 'RESERVED' and not show_all:
            vals = set()
            for n in names:
                v = (CONFIGS[n][rn] >> f['lo']) & ((1 << (f['hi'] - f['lo'] + 1)) - 1)
                vals.add(v)
            if len(vals) == 1:
                continue
        cells = []
        raws = []
        for n in names:
            v = (CONFIGS[n][rn] >> f['lo']) & ((1 << (f['hi'] - f['lo'] + 1)) - 1)
            raws.append(v)
            from regdecode import meaning
            m = meaning(f['desc'], v)
            cells.append("0x%X%s" % (v, (' ' + m[:26]) if m else ''))
        if f['name'] == 'PARITY':
            continue
        mark = '' if len(set(raws)) == 1 else ' *'
        if show_all or mark:
            print("%s.%s[%d:%d]%s | %s" % (rn, f['name'], f['hi'], f['lo'], mark, ' | '.join(cells)))
