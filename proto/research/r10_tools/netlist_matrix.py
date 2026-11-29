#!/usr/bin/env python3
"""For one netlist: print each pin of the matching IC as  pin | name | net | neighbours, where a two-pin
neighbour is shown as REF=VALUE->othernet. Also writes JSON for the cross-design matrix.

usage: netlist_matrix.py NETLIST PATTERN SRCNAME OUT.json [REF]
"""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from netlist_pins import load_netlist, numkey

path, pat, src, outp = sys.argv[1:5]
onlyref = sys.argv[5] if len(sys.argv) > 5 else None
comps, nets = load_netlist(path)
pins_of = {}
for n in nets:
    for nd in n['nodes']:
        pins_of.setdefault(nd['ref'], []).append((nd['pin'], n['name']))
rx = re.compile(pat, re.I)
targets = [c for c in comps.values() if (rx.search(c['value']) or rx.search(c['part'])) and (onlyref is None or c['ref'] == onlyref)]
PWR = re.compile(r'^(GND|AGND|DGND|PGND|GNDPWR|GNDA|GNDD|VSS|\+?\d+V\d*|\+?\d+\.\d+V|VCC|VDD|VBUS|VBAT|\+BATT|VM|VIN|\+3V3|\+5V|\+12V|\+24V)$', re.I)
res = []
for t in sorted(targets, key=lambda c: c['ref']):
    rows = {}
    for n in nets:
        mine = [nd for nd in n['nodes'] if nd['ref'] == t['ref']]
        if not mine:
            continue
        neigh = []
        for nd in n['nodes']:
            if nd['ref'] == t['ref']:
                continue
            c = comps.get(nd['ref'], {})
            op = pins_of.get(nd['ref'], [])
            val = c.get('value', '?')
            dnp = ' (DNP)' if c.get('dnp') else ''
            if len(op) == 2:
                other = [nn for (pp, nn) in op if not (pp == nd['pin'] and nn == n['name'])]
                on = other[0] if other else n['name']
                neigh.append("%s=%s->%s%s" % (nd['ref'], val, on, dnp))
            else:
                neigh.append("%s=%s[%s%s]%s" % (nd['ref'], val, nd['pin'], ('/' + nd['func']) if nd['func'] and nd['func'] != nd['pin'] else '', dnp))
        big = len(n['nodes']) > 14
        for nd in mine:
            rows[nd['pin']] = dict(pin=nd['pin'], func=nd['func'], net=n['name'], neigh=sorted(set(neigh)), nnodes=len(n['nodes']))
    print("## %s %s value=%s part=%s:%s fp=%s" % (src, t['ref'], t['value'], t['lib'], t['part'], t['footprint']))
    seen_net = {}
    for pin in sorted(rows, key=numkey):
        r = rows[pin]
        nm = r['net']
        if nm in seen_net and len(r['neigh']) > 3:
            desc = "(same net as pin %s)" % seen_net[nm]
        else:
            ne = r['neigh']
            desc = ', '.join(ne[:12]) + (' ...(+%d)' % (len(ne) - 12) if len(ne) > 12 else '')
            seen_net.setdefault(nm, pin)
        print("%3s %-11s %-34s %s" % (pin, r['func'][:11], nm[:34], desc))
    res.append(dict(source=src, ref=t['ref'], value=t['value'], part=t['part'], lib=t['lib'], footprint=t['footprint'], pins=[rows[p] for p in sorted(rows, key=numkey)]))
json.dump(res, open(outp, 'w'), indent=1)
