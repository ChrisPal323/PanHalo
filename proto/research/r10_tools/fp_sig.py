#!/usr/bin/env python3
"""One-line geometry signature per footprint file (or per matching footprint in a .kicad_pcb).
usage: fp_sig.py FILE [SUBSTR]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sexpr
from fp_summary import summarise
from kicad_fp_pads import fp_text
path = sys.argv[1]
substr = sys.argv[2].lower() if len(sys.argv) > 2 else None
root = sexpr.load(path)[0]
fps = [root] if root[0] in ('footprint', 'module') else sexpr.children(root, 'footprint') + sexpr.children(root, 'module')
for fp in fps:
    name = str(fp[1])
    ref = str(fp_text(fp, 'reference'))
    val = str(fp_text(fp, 'value'))
    if root[0] not in ('footprint', 'module') and substr and not (substr in name.lower() or substr in val.lower() or substr == ref.lower()):
        continue
    s = summarise(fp)
    if s['n_perim'] < 30:
        continue
    sides = ' '.join("%d-%d:%s(%s)" % (g['first'], g['last'], g['side'][0].upper(), {'top-to-bottom': 'down', 'bottom-to-top': 'up', 'left-to-right': 'right', 'right-to-left': 'left'}[g['direction']]) for g in s['sides'] if g['n'] > 1)
    ep = ';'.join("%sx%s" % (e['w'], e['h']) for e in s['ep'][:2])
    layer = sexpr.child(fp, 'layer')
    at = sexpr.child(fp, 'at')
    print("%s | ref=%s | %s | span %sx%s | pads %s | EP %s | vias %d %s | at=%s %s" % (name[:60], ref, sides, s['span_x'], s['span_y'], s['pad_sizes'], ep, s['vias'], s.get('via_drills', ''), at[1:] if at else '', layer[1] if layer else ''))
