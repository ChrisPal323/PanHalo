#!/usr/bin/env python3
"""Read a KiCad s-expression netlist (kicad-cli sch export netlist --format kicadsexpr)
and print, for each component whose value / libsource part / ref matches PATTERN,
every pin with its net and the other parts on that net (ref=value[pin]).

usage: netlist_pins.py NETLIST PATTERN [--json OUT.json] [--src NAME]
"""
import sys
import os
import re
import json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sexpr


def load_netlist(path):
    root = sexpr.load(path)[0]
    comps = {}
    for c in sexpr.children(sexpr.child(root, 'components') or [], 'comp'):
        ref = sexpr.child(c, 'ref')[1]
        val = sexpr.child(c, 'value')
        fp = sexpr.child(c, 'footprint')
        ls = sexpr.child(c, 'libsource')
        part = lib = ''
        if ls:
            for x in ls[1:]:
                if isinstance(x, list) and x[0] == 'part':
                    part = x[1]
                if isinstance(x, list) and x[0] == 'lib':
                    lib = x[1]
        props = {}
        for p in sexpr.children(c, 'property'):
            n = sexpr.child(p, 'name')
            v = sexpr.child(p, 'value')
            if n and v and len(n) > 1 and len(v) > 1:
                props[n[1]] = v[1]
        dnp = bool(sexpr.child(c, 'dnp')) or any(k.lower() == 'dnp' for k in props)
        comps[ref] = dict(ref=ref, value=val[1] if val and len(val) > 1 else '', footprint=fp[1] if fp and len(fp) > 1 else '',
                          part=part, lib=lib, props=props, dnp=dnp)
    nets = []
    for n in sexpr.children(sexpr.child(root, 'nets') or [], 'net'):
        name = sexpr.child(n, 'name')[1]
        nodes = []
        for nd in sexpr.children(n, 'node'):
            r = sexpr.child(nd, 'ref')[1]
            p = sexpr.child(nd, 'pin')[1]
            pf = sexpr.child(nd, 'pinfunction')
            pt = sexpr.child(nd, 'pintype')
            nodes.append(dict(ref=r, pin=p, func=pf[1] if pf and len(pf) > 1 else '', type=pt[1] if pt and len(pt) > 1 else ''))
        nets.append(dict(name=name, nodes=nodes))
    return comps, nets


def numkey(s):
    try:
        return (0, int(s))
    except ValueError:
        return (1, s)


def main():
    path, pat = sys.argv[1], sys.argv[2]
    jout = None
    src = os.path.basename(path)
    if '--json' in sys.argv:
        jout = sys.argv[sys.argv.index('--json') + 1]
    if '--src' in sys.argv:
        src = sys.argv[sys.argv.index('--src') + 1]
    comps, nets = load_netlist(path)
    rx = re.compile(pat, re.I)
    targets = [c for c in comps.values() if rx.search(c['value']) or rx.search(c['part']) or rx.fullmatch(c['ref'])]
    result = []
    for t in sorted(targets, key=lambda c: c['ref']):
        print("## %s value=%s part=%s:%s footprint=%s  (%s)" % (t['ref'], t['value'], t['lib'], t['part'], t['footprint'], src))
        rows = {}
        for n in nets:
            mine = [nd for nd in n['nodes'] if nd['ref'] == t['ref']]
            if not mine:
                continue
            others = []
            for nd in n['nodes']:
                if nd['ref'] == t['ref']:
                    continue
                c = comps.get(nd['ref'], {})
                others.append("%s=%s[%s%s]%s" % (nd['ref'], c.get('value', '?'), nd['pin'],
                                                   ('/' + nd['func']) if nd['func'] else '', ' DNP' if c.get('dnp') else ''))
            for nd in mine:
                rows[nd['pin']] = dict(pin=nd['pin'], func=nd['func'], type=nd['type'], net=n['name'], others=sorted(others),
                                       nnodes=len(n['nodes']))
        for pin in sorted(rows, key=numkey):
            r = rows[pin]
            ot = r['others']
            shown = ', '.join(ot[:14]) + (' ... (+%d more)' % (len(ot) - 14) if len(ot) > 14 else '')
            print("%s\t%s\t%s\t%s" % (pin, r['func'], r['net'], shown))
        result.append(dict(source=src, ref=t['ref'], value=t['value'], part=t['part'], lib=t['lib'], footprint=t['footprint'],
                           pins=[rows[p] for p in sorted(rows, key=numkey)]))
    if jout:
        with open(jout, 'w') as f:
            json.dump(result, f, indent=1)


if __name__ == '__main__':
    main()
