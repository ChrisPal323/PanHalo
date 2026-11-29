#!/usr/bin/env python3
"""Find register-address definitions in driver source files and compare them with the datasheet map.

usage: drv_addrs.py REGS_A.json OUT.json LABEL=FILE [LABEL=FILE ...]
A definition is a line holding a datasheet register name (as a whole identifier or the tail of one)
followed on the same line by a hex number that looks like an address (< 0x1000).
"""
import sys, re, json

regs = json.load(open(sys.argv[1]))
names = sorted({r['name'] for r in regs}, key=len, reverse=True)
ds = {r['name']: r['addr'] for r in regs}
out = {}
for arg in sys.argv[3:]:
    label, path = arg.split('=', 1)
    found = {}
    try:
        text = open(path, encoding='utf-8', errors='replace').read()
    except OSError as e:
        print("cannot read", path, e)
        continue
    for line in text.split('\n'):
        if line.strip().startswith('//') and '0x' not in line:
            continue
        for n in names:
            m = re.search(r'(?<![A-Za-z0-9])([A-Za-z0-9_]*_)?' + re.escape(n) + r'(?:_REG|_ADDR|_ADDRESS)?(?![A-Za-z0-9_])[^0-9A-Za-z_]{1,40}?\(?\s*(?:\(uint\d+_t\))?\s*0x([0-9A-Fa-f]{2,8})(?:u|ul|UL|U)?\b', line)
            if m:
                val = int(m.group(2), 16)
                if val < 0x1000 and n not in found:
                    found[n] = val
                break
    out[label] = found
    agree = [n for n, v in found.items() if ds.get(n) == v]
    differ = {n: (hex(v), hex(ds[n])) for n, v in found.items() if ds.get(n) != v}
    print("%-12s defs=%2d agree=%2d differ=%s" % (label, len(found), len(agree), differ if differ else '-'))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
