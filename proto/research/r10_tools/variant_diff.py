#!/usr/bin/env python3
"""Compare the register maps of variants (A vs C vs D). usage: variant_diff.py A.json C.json D.json OUT.json"""
import sys, json
A, C, D = (json.load(open(p)) for p in sys.argv[1:4])


def idx(regs):
    return {r['name']: r for r in regs}


def fields(r):
    return {(f['name'], f['hi'], f['lo']) for f in r['fields'] if f['name'] != 'RESERVED'}


a, c, d = idx(A), idx(C), idx(D)
names = []
for regs in (A, C, D):
    for r in regs:
        if r['name'] not in names:
            names.append(r['name'])
out = []
print("%-26s %-7s %-7s %-7s  %s" % ('register', 'A addr', 'C addr', 'D addr', 'field layout A vs C / A vs D'))
for n in names:
    ra, rc, rd = a.get(n), c.get(n), d.get(n)
    ad = lambda r: ('0x%03X' % r['addr']) if r else '-'
    def cmp(x, y):
        if not x or not y:
            return 'n/a'
        fx, fy = fields(x), fields(y)
        if fx == fy:
            return 'same'
        return 'DIFF(-%d,+%d)' % (len(fx - fy), len(fy - fx))
    row = dict(name=n, A=ad(ra), C=ad(rc), D=ad(rd), A_vs_C=cmp(ra, rc), A_vs_D=cmp(ra, rd))
    out.append(row)
    print("%-26s %-7s %-7s %-7s  %s / %s" % (n, row['A'], row['C'], row['D'], row['A_vs_C'], row['A_vs_D']))
json.dump(out, open(sys.argv[4], 'w'), indent=1)
