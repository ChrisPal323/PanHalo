#!/usr/bin/env python3
"""Decode MCF8316A register values into named fields using the register map JSON (from ds_regs.py).

usage: regdecode.py REGS.json NAME_OR_ADDR=0xVALUE [...]        (addr as 0x80 etc.)
   or: regdecode.py REGS.json --file FILE   (lines: NAME 0xVALUE  or  0xADDR 0xVALUE)
Module use: decode(regs, key, value) -> list of (field, hi, lo, raw, meaning)
"""
import sys, json, re


def load(path):
    regs = json.load(open(path))
    by_name = {r['name']: r for r in regs}
    by_addr = {r['addr']: r for r in regs}
    return regs, by_name, by_addr


def meaning(desc, raw):
    # enumerations look like "0h = Disable | 1h = Enable"
    for part in desc.split(' | '):
        m = re.match(r'^([0-9A-Fa-f]+)h\s*=\s*(.*)$', part.strip())
        if m and int(m.group(1), 16) == raw:
            return m.group(2).strip()
    return ''


def decode(reg, value):
    out = []
    for f in reg['fields']:
        width = f['hi'] - f['lo'] + 1
        raw = (value >> f['lo']) & ((1 << width) - 1)
        out.append((f['name'], f['hi'], f['lo'], raw, meaning(f['desc'], raw)))
    return out


def parity_ok(value):
    return bin(value).count('1') % 2 == 0


if __name__ == '__main__':
    regs, by_name, by_addr = load(sys.argv[1])
    items = []
    if sys.argv[2] == '--file':
        for line in open(sys.argv[3]):
            t = line.split()
            if len(t) >= 2:
                items.append((t[0], t[1]))
    else:
        for a in sys.argv[2:]:
            k, v = a.split('=')
            items.append((k, v))
    for k, v in items:
        value = int(v, 16)
        reg = by_name.get(k) or by_addr.get(int(k, 16) if k.lower().startswith('0x') else -1)
        if not reg:
            print("?? unknown register", k)
            continue
        print("== %s (0x%02X) = 0x%08X   [ones count %s]" % (reg['name'], reg['addr'], value, 'even' if parity_ok(value) else 'odd'))
        for name, hi, lo, raw, mean in decode(reg, value):
            if name == 'RESERVED' and raw == 0:
                continue
            bits = "%d" % hi if hi == lo else "%d-%d" % (hi, lo)
            print("   [%5s] %-34s = 0x%X (%d)  %s" % (bits, name, raw, raw, mean))
