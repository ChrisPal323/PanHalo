#!/usr/bin/env python3
"""Dump a regs JSON (from ds_regs.py) as text. usage: ds_regs_dump.py regs.json [maxdesc] [REGNAME ...]"""
import sys, json
regs = json.load(open(sys.argv[1]))
maxd = int(sys.argv[2]) if len(sys.argv) > 2 else 120
only = set(sys.argv[3:])
for r in regs:
    if only and r['name'] not in only:
        continue
    print("== 0x%03X %s (reset %s) %s" % (r['addr'], r['name'], r['reset'], r['desc']))
    for f in r['fields']:
        bits = "%d" % f['hi'] if f['hi'] == f['lo'] else "%d-%d" % (f['hi'], f['lo'])
        print("   [%5s] %-34s %-4s %-4s %s" % (bits, f['name'], f['type'], f['reset'], f['desc'][:maxd]))
