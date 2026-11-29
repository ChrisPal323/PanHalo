#!/usr/bin/env python3
"""Parse the register chapters of a TI MCx83xx datasheet text (pdftotext -layout output)
into JSON: [{addr, name, reset, section, desc, fields:[{hi, lo, name, type, reset, desc}]}].

usage: ds_regs.py DATASHEET.txt OUT.json
The text file is a local extraction of a datasheet copy; only facts (names, addresses, bit positions,
value codes) are taken.
"""
import sys
import re
import json

HDR = re.compile(r'^\s*(\d+(?:\.\d+)+)\s+(\S+)\s+Register\s+\((?:Address|Offset)\s*=\s*([0-9A-Fa-f]+)h\)\s*\[Reset\s*=\s*([0-9A-Fa-fXx]+)h?\]')
TBL = re.compile(r'Table\s+\d+-\d+\.\s+(\S+)\s+Register Field Descriptions')
COLS = re.compile(r'^(\s*)Bit(\s+)Field(\s+)Type(\s+)Reset(\s+)Description')
BIT = re.compile(r'^\s*(\d+)(?:\s*-\s*(\d+))?\s')
JUNK = re.compile(r'Submit Document Feedback|Product Folder Links|^\s*www\.ti\.com|SLLS[A-Z0-9]+\s+–|^\s*MCF83\d\d[A-Z](-Q1)?\s*$|Copyright ©')


def parse(lines):
    regs = []
    cur = None
    cols = None
    fld = None
    in_table = False
    for raw in lines:
        line = raw.rstrip('\n')
        if JUNK.search(line):
            continue
        m = HDR.match(line)
        if m:
            cur = dict(section=m.group(1), name=m.group(2), addr=int(m.group(3), 16), reset=m.group(4), desc='', fields=[])
            regs.append(cur)
            cols = None
            fld = None
            in_table = False
            continue
        if cur is None:
            continue
        if re.match(r'^\s*(8|9|10|11|12)\s+(Application|Power|Layout|Device|Mechanical)\b', line):
            cur = None
            cols = None
            fld = None
            in_table = False
            continue
        if re.match(r'^\s*\d+(\.\d+)+\s+\S', line) and not HDR.match(line):
            # another numbered heading that is not a register: stop collecting
            if re.match(r'^\s*\d+(\.\d+)+\s+[A-Z][A-Za-z_ ]+Registers?\s*$', line) or re.match(r'^\s*(8|9|10)\s+[A-Z]', line) or re.match(r'^\s*7\.8\s', line):
                cur = None
                cols = None
                fld = None
                in_table = False
                continue
        if not cur['desc'] and not in_table and re.match(r'^\s*Register (to|for|with)\b|^\s*(Status|Control|Fault|Speed|Current|Device|Algorithm|Motor|Gate|DAC|Peripheral|Pin|Internal)\b.*[Rr]egister', line.strip()) and 'is shown in' not in line and 'Field Descriptions' not in line:
            cur['desc'] = line.strip()
        if TBL.search(line):
            in_table = True
            continue
        mc = COLS.match(line)
        if mc and in_table:
            p_bit = len(mc.group(1))
            p_field = p_bit + 3 + len(mc.group(2))
            p_type = p_field + 5 + len(mc.group(3))
            p_reset = p_type + 4 + len(mc.group(4))
            p_desc = p_reset + 5 + len(mc.group(5))
            cols = (p_bit, p_field, p_type, p_reset, p_desc)
            fld = None
            continue
        if not in_table or cols is None:
            continue
        if not line.strip():
            continue
        p_bit, p_field, p_type, p_reset, p_desc = cols
        mb = BIT.match(line)
        # a new field row: bit number located left of the field column
        if mb and mb.end(1) <= p_field + 1 and len(line) > p_field:
            hi = int(mb.group(1))
            lo = int(mb.group(2)) if mb.group(2) is not None else hi
            # slice by the header's column positions (names can run right up to the Type column)
            name = line[p_field:p_type].strip()
            typ = line[p_type:p_reset].strip()
            rst = line[p_reset:p_desc].strip()
            desc = line[p_desc:].strip()
            if not re.match(r'^(R|W|R/W|R/W1C|W1C|RC|R/WC|R-0|R/W-\S+)?$', typ) or ' ' in name:
                # columns did not line up: fall back to splitting on runs of spaces
                rest = line[mb.end():]
                toks = re.split(r'\s{2,}', rest.strip())
                if toks and re.match(r'^(\S+) (R/W|R|W)$', toks[0]):
                    mm = re.match(r'^(\S+) (R/W|R|W)$', toks[0])
                    toks = [mm.group(1), mm.group(2)] + toks[1:]
                name = toks[0] if toks else ''
                typ = toks[1] if len(toks) > 1 else ''
                rst = toks[2] if len(toks) > 2 else ''
                desc = ' '.join(toks[3:]) if len(toks) > 3 else ''
            if hi >= lo and hi < 64 and re.match(r'^[A-Za-z0-9_/\[\]\.]+$', name or 'x'):
                fld = dict(hi=hi, lo=lo, name=name, type=typ, reset=rst, desc=[desc] if desc else [])
                cur['fields'].append(fld)
                continue
        if fld is not None:
            # continuation: part in the field column -> name continues; part in description column -> desc continues
            left = line[:p_type - 1].strip() if len(line) >= 1 else ''
            right = line[p_desc - 4:].strip() if len(line) > p_desc - 4 else ''
            stripped = line.strip()
            indent = len(line) - len(line.lstrip())
            if indent < p_type - 2 and left and re.match(r'^[A-Z0-9_]+$', left) and len(left) <= 24:
                fld['name'] += left
                if right and right != left:
                    fld['desc'].append(right)
            else:
                fld['desc'].append(stripped)
    for r in regs:
        for f in r['fields']:
            f['desc'] = ' | '.join(d for d in f['desc'] if d)
    return regs


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8', errors='replace') as fh:
        regs = parse(fh.readlines())
    with open(sys.argv[2], 'w') as fh:
        json.dump(regs, fh, indent=1)
    nf = sum(len(r['fields']) for r in regs)
    print("registers: %d  fields: %d" % (len(regs), nf))
    for r in regs:
        bits = sum(f['hi'] - f['lo'] + 1 for f in r['fields'])
        print("%s 0x%02X %-22s reset=%-9s fields=%2d bits=%d%s" % (r['section'], r['addr'], r['name'], r['reset'], len(r['fields']), bits,
                                                                 '' if bits in (16, 32) else '   <-- CHECK'))
