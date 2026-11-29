#!/usr/bin/env python3
"""Summarise a QFN footprint's geometry: which pad numbers sit on which side (KiCad view: x right, y down),
pad size, row spacing, exposed-pad size, thermal vias.

usage: fp_summary.py FILE [REF_OR_NAME_SUBSTRING] [--json OUT]
FILE may be a .kicad_mod or a .kicad_pcb (then every footprint matching the substring in its name, value or
whose reference equals it).
"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sexpr
from kicad_fp_pads import pads as get_pads, fp_text


def f(x):
    return float(x)


def summarise(fp):
    ps = get_pads(fp)
    num = []
    ep = []
    vias = []
    paste = []
    for p in ps:
        if p['at'] is None or p['size'] is None:
            continue
        x, y = f(p['at'][0]), f(p['at'][1])
        ang = f(p['at'][2]) if len(p['at']) > 2 else 0.0
        w, h = f(p['size'][0]), f(p['size'][1])
        # a pad rotated by 90/270 in the footprint frame has its size swapped as seen in that frame
        layers = p['layers'] or []
        d = dict(num=p['num'], x=x, y=y, w=w, h=h, ang=ang, type=p['type'], shape=p['shape'], layers=layers)
        if p['type'] == 'thru_hole':
            d['drill'] = f(p['drill'][0]) if p['drill'] and p['drill'][0] not in ('oval',) else None
            vias.append(d)
        elif p['num'] in ('', None):
            paste.append(d)
        else:
            num.append(d)
    # numbered smd pads: perimeter pads = those with number 1..40 ; EP = larger pads
    perim = []
    for d in num:
        try:
            n = int(d['num'])
        except ValueError:
            ep.append(d)
            continue
        if max(d['w'], d['h']) > 1.5:
            ep.append(d)
        else:
            perim.append((n, d))
    perim.sort(key=lambda t: t[0])
    out = dict(n_perim=len(perim), sides=[], pad=None, ep=[], vias=len(vias))
    if not perim:
        return out
    xs = [d['x'] for _, d in perim]
    ys = [d['y'] for _, d in perim]
    xmin, xmax, ymin, ymax = min(xs), max(xs), min(ys), max(ys)
    cx, cy = (xmin + xmax) / 2, (ymin + ymax) / 2
    out['centre'] = (round(cx, 3), round(cy, 3))
    out['span_x'] = round(xmax - xmin, 3)
    out['span_y'] = round(ymax - ymin, 3)

    def side(d):
        x, y = d['x'] - cx, d['y'] - cy
        if abs(abs(x) - (xmax - xmin) / 2) < 0.06 and abs(y) < (ymax - ymin) / 2 - 0.05:
            return 'left' if x < 0 else 'right'
        if abs(abs(y) - (ymax - ymin) / 2) < 0.06 and abs(x) < (xmax - xmin) / 2 - 0.05:
            return 'top' if y < 0 else 'bottom'
        return '?'
    groups = []
    for n, d in perim:
        s = side(d)
        if groups and groups[-1]['side'] == s and groups[-1]['last'] == n - 1:
            groups[-1]['last'] = n
            groups[-1]['pads'].append(d)
        else:
            groups.append(dict(side=s, first=n, last=n, pads=[d]))
    for g in groups:
        p0, p1 = g['pads'][0], g['pads'][-1]
        if g['side'] in ('left', 'right'):
            direction = 'top-to-bottom' if p1['y'] > p0['y'] else 'bottom-to-top'
            coord = "x=%+.3f, y %+.3f..%+.3f" % (p0['x'] - cx, p0['y'] - cy, p1['y'] - cy)
        else:
            direction = 'left-to-right' if p1['x'] > p0['x'] else 'right-to-left'
            coord = "y=%+.3f, x %+.3f..%+.3f" % (p0['y'] - cy, p0['x'] - cx, p1['x'] - cx)
        pitch = None
        if len(g['pads']) > 1:
            pitch = round(math.hypot(p1['x'] - p0['x'], p1['y'] - p0['y']) / (len(g['pads']) - 1), 3)
        out['sides'].append(dict(side=g['side'], first=g['first'], last=g['last'], n=len(g['pads']), direction=direction, coord=coord, pitch=pitch))
    # pad size as seen: long dimension = radial
    d0 = perim[0][1]
    radial = max(d0['w'], d0['h'])
    width = min(d0['w'], d0['h'])
    out['pad'] = dict(radial=radial, width=width, shape=d0['shape'])
    sizes = sorted(set((round(max(d['w'], d['h']), 3), round(min(d['w'], d['h']), 3)) for _, d in perim))
    out['pad_sizes'] = sizes
    for d in ep:
        w, h = d['w'], d['h']
        if abs(d['ang']) % 180 == 90:
            w, h = h, w
        out['ep'].append(dict(num=d['num'], x=round(d['x'] - cx, 3), y=round(d['y'] - cy, 3), w=w, h=h, layers=','.join(d['layers'])))
    if vias:
        out['via_drills'] = sorted(set(v.get('drill') for v in vias if v.get('drill')))
        out['via_nums'] = sorted(set(v['num'] for v in vias))
    out['paste_only'] = len(paste)
    return out


def show(fp, path, res):
    name = fp[1] if len(fp) > 1 and isinstance(fp[1], str) else '?'
    at = sexpr.child(fp, 'at')
    s = summarise(fp)
    print("## %s ref=%s value=%s placed_at=%s" % (name, fp_text(fp, 'reference'), fp_text(fp, 'value'), at[1:] if at else None))
    print("   file: %s" % path)
    if not s['n_perim']:
        print("   (no perimeter pads)")
        return
    print("   perimeter pads: %d; pad-centre span x=%.3f y=%.3f; pad sizes (radial x width): %s" % (s['n_perim'], s['span_x'], s['span_y'], s['pad_sizes']))
    for g in s['sides']:
        print("   pins %2d-%2d: %-6s side, %2d pads, %s, pitch %s  (%s)" % (g['first'], g['last'], g['side'], g['n'], g['direction'], g['pitch'], g['coord']))
    for e in s['ep']:
        print("   EP pad '%s': %.3f x %.3f at (%.3f, %.3f) layers %s" % (e['num'], e['w'], e['h'], e['x'], e['y'], e['layers']))
    print("   thermal vias (through-hole pads in footprint): %d %s; paste-only apertures: %d" % (s['vias'], s.get('via_drills', ''), s['paste_only']))
    s['name'] = name
    s['file'] = path
    res.append(s)


if __name__ == '__main__':
    path = sys.argv[1]
    args = [a for a in sys.argv[2:] if not a.startswith('--')]
    substr = args[0].lower() if args else None
    tree = sexpr.load(path)
    root = tree[0]
    res = []
    if root[0] in ('footprint', 'module'):
        show(root, path, res)
    else:
        for fp in sexpr.children(root, 'footprint') + sexpr.children(root, 'module'):
            name = str(fp[1]).lower()
            ref = str(fp_text(fp, 'reference')).lower()
            val = str(fp_text(fp, 'value')).lower()
            if substr is None or substr in name or substr in val or substr == ref:
                show(fp, path, res)
    if '--json' in sys.argv:
        json.dump(res, open(sys.argv[sys.argv.index('--json') + 1], 'w'), indent=1)
