#!/usr/bin/env python3
"""Check docs/design_facts.json (revision D4) against its machine-readable sources.

What it checks
1. The file loads as JSON and is a list of entries.
2. Every entry has the six fields id, label, value, unit, basis, source (no others),
   non-empty; ids are unique; basis is one of the words the D3 file used.
3. No "[pending" marker is left in any field.
4. Every entry whose source names one of the checkable files below is compared with
   that file wherever the source gives a key:
     cad/out_v4/mass_table.json, cad/out_v4/checks.json, cad/out_v4/parts.json,
     cad/out_v4/params_used.json, cad/PARAMS_v4.md,
     analysis/cfd/fix/fix_final.json, analysis/model/results/v2_fix.json,
     docs/_d4_pending/cost_canonical.json

Key convention in the "source" field (one source segment per ';'):
    <file> <keypath> [+ <keypath> ...] [(comment)]
  The numbers in "value" are paired, in order, with the keypaths of all checkable
  segments of the entry. "_" skips one number of the value (a number the file does not
  carry). A keypath is a dotted path; "[...]" selects: a list index ([2]), a list element
  by field ([name=glob*]) or a dict key ([key glob]). "#n" after a path takes the n-th
  number of a text value. A leading "-" negates. A dict {"value": x, "unit": u} resolves
  to x. A trailing "*k" or "/k" scales the source number (unit change, e.g. a fraction
  to per cent). For cad/PARAMS_v4.md the keypath is the parameter name, with [i] for a
  tuple element. A checkable file followed directly by "," or ")" or nothing is a citation
  without a key: it is listed, not compared.

Tolerance: the source number rounded to the decimals written in the value
(half a unit of the last written digit, plus 1e-9).

Usage: python3 analysis/spec_v2/check_facts_d4.py [path/to/design_facts.json]
Exit status 0 when everything passes, 1 otherwise. Light: reads JSON and text only.
"""
import ast
import fnmatch
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FACTS = os.path.join(ROOT, "docs", "design_facts.json")

FIELDS = ("id", "label", "value", "unit", "basis", "source")
BASIS_WORDS = {"decision", "cad", "cfd", "calc", "estimate", "web"}

CHECKABLE = [
    "cad/out_v4/mass_table.json",
    "cad/out_v4/checks.json",
    "cad/out_v4/parts.json",
    "cad/out_v4/params_used.json",
    "cad/PARAMS_v4.md",
    "analysis/cfd/fix/fix_final.json",
    "analysis/model/results/v2_fix.json",
    "docs/_d4_pending/cost_canonical.json",
]

NUM_RE = re.compile(
    r"(?:(?<=^)|(?<=[^\w.]))"          # start, or a char that is not a word char or '.'
    r"(-?)(\d{1,3}(?:,\d{3})+(?!\d)|\d+)(\.\d+)?(?!\w)"
)


def numbers_in(text):
    """Numbers written in a text, with the decimals written. '36-37' gives 36, 37
    (a '-' right after a digit is a range dash, not a sign)."""
    out = []
    s = str(text)
    for m in NUM_RE.finditer(s):
        sign, whole, frac = m.group(1), m.group(2), m.group(3) or ""
        start = m.start()
        if sign and start > 0 and s[start - 1].isdigit():
            sign = ""
        num = float(sign + whole.replace(",", "") + frac)
        out.append((num, len(frac) - 1 if frac else 0))
    return out


def load_params_md(path):
    """Parse the `key` | value | rows of cad/PARAMS_v4.md."""
    params = {}
    row = re.compile(r"^\|\s*`([A-Za-z0-9_]+)`\s*\|\s*([^|]*)\|")
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            m = row.match(line)
            if not m:
                continue
            key, raw = m.group(1), m.group(2).strip()
            try:
                val = ast.literal_eval(raw)
            except Exception:
                val = raw.strip('"')
            params[key] = val
    return params


_cache = {}


def load_source(rel):
    if rel in _cache:
        return _cache[rel]
    path = os.path.join(ROOT, rel)
    if rel.endswith(".md"):
        data = load_params_md(path)
    else:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    _cache[rel] = data
    return data


def split_outside_brackets(text, sep):
    parts, depth, cur, i = [], 0, [], 0
    while i < len(text):
        ch = text[i]
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
        if depth == 0 and text.startswith(sep, i):
            parts.append("".join(cur))
            cur = []
            i += len(sep)
            continue
        cur.append(ch)
        i += 1
    parts.append("".join(cur))
    return parts


def expr_after(text):
    """Key expression at the start of text: up to ' (' or end, outside brackets."""
    depth = 0
    for i, ch in enumerate(text):
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
        elif depth == 0 and text.startswith(" (", i):
            return text[:i].strip()
    return text.strip()


def tokenize(path):
    """'a.b[x=y*].c#2' -> [('key','a'),('key','b'),('sel','x=y*'),('key','c')], nth=2"""
    toks, i, nth = [], 0, None
    m = re.search(r"#(\d+)$", path)
    if m and path.count("[") == path.count("]"):
        nth = int(m.group(1))
        path = path[: m.start()]
    while i < len(path):
        ch = path[i]
        if ch == ".":
            i += 1
            continue
        if ch == "[":
            depth, j = 1, i + 1
            while depth:
                if path[j] == "[":
                    depth += 1
                elif path[j] == "]":
                    depth -= 1
                j += 1
            toks.append(("sel", path[i + 1: j - 1]))
            i = j
            continue
        j = i
        while j < len(path) and path[j] not in ".[":
            j += 1
        toks.append(("key", path[i:j]))
        i = j
    return toks, nth


def resolve(data, path):
    toks, nth = tokenize(path)
    cur = data
    for kind, tok in toks:
        if isinstance(cur, dict) and set(cur.keys()) >= {"value", "unit"} and kind == "key" and tok not in cur:
            cur = cur["value"]
        if kind == "key":
            if not isinstance(cur, dict) or tok not in cur:
                raise KeyError(f"key '{tok}' not found")
            cur = cur[tok]
        else:
            if isinstance(cur, (list, tuple)):
                if re.fullmatch(r"\d+", tok):
                    cur = cur[int(tok)]
                elif "=" in tok:
                    field, pat = tok.split("=", 1)
                    hits = [e for e in cur if isinstance(e, dict)
                            and fnmatch.fnmatchcase(str(e.get(field)), pat)]
                    if len(hits) != 1:
                        raise KeyError(f"selector [{tok}] matched {len(hits)} elements")
                    cur = hits[0]
                else:
                    raise KeyError(f"selector [{tok}] on a list")
            elif isinstance(cur, dict):
                if tok in cur:
                    cur = cur[tok]
                else:
                    hits = [k for k in cur if fnmatch.fnmatchcase(k, tok)]
                    if len(hits) != 1:
                        raise KeyError(f"selector [{tok}] matched {len(hits)} keys")
                    cur = cur[hits[0]]
            else:
                raise KeyError(f"selector [{tok}] on a {type(cur).__name__}")
    if isinstance(cur, dict) and "value" in cur:
        cur = cur["value"]
    if nth is not None:
        nums = numbers_in(cur)
        if len(nums) < nth:
            raise KeyError(f"#{nth}: the text '{cur}' has {len(nums)} numbers")
        return nums[nth - 1][0]
    if isinstance(cur, bool) or cur is None:
        raise KeyError(f"value is {cur!r}")
    if isinstance(cur, (int, float)):
        return float(cur)
    if isinstance(cur, str):
        nums = numbers_in(cur)
        if len(nums) == 1:
            return nums[0][0]
        raise KeyError(f"text value '{cur}' needs #n")
    raise KeyError(f"value is a {type(cur).__name__}")


def checkable_refs(source):
    """[(file, [keypath, ...]) ...] and [file cited without a key ...]"""
    refs, bare = [], []
    for seg in split_outside_brackets(source, ";"):
        seg = seg.strip()
        for f in CHECKABLE:
            pos = seg.find(f)
            if pos < 0:
                continue
            rest = seg[pos + len(f):]
            if rest.startswith(" ") and rest[1:2] and (rest[1].isalpha() or rest[1] in "_-"):
                expr = expr_after(rest[1:])
                keys = [k.strip() for k in split_outside_brackets(expr, " + ")]
                refs.append((f, keys))
            else:
                bare.append(f)
            break
    return refs, bare


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else FACTS
    problems, mismatches, unresolved = [], [], []
    with open(path, encoding="utf-8") as fh:
        facts = json.load(fh)
    if not isinstance(facts, list):
        print("FAIL: the file is not a JSON list")
        return 1
    ids = [e.get("id") for e in facts if isinstance(e, dict)]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        problems.append(f"duplicate ids: {dup}")
    for n, e in enumerate(facts):
        if not isinstance(e, dict):
            problems.append(f"entry {n} is not an object")
            continue
        missing = [f for f in FIELDS if f not in e]
        extra = [f for f in e if f not in FIELDS]
        if missing or extra:
            problems.append(f"{e.get('id', n)}: missing {missing} extra {extra}")
        for f in FIELDS:
            if f in e and (e[f] is None or (isinstance(e[f], str) and not e[f].strip())):
                problems.append(f"{e.get('id', n)}: empty field '{f}'")
        if e.get("basis") not in BASIS_WORDS:
            problems.append(f"{e.get('id', n)}: basis '{e.get('basis')}' not in {sorted(BASIS_WORDS)}")
        for f in FIELDS:
            if "[pending" in str(e.get(f, "")):
                problems.append(f"{e.get('id', n)}: '[pending' marker in {f}")

    compared_entries, compared_numbers = 0, 0
    cited_files = {}
    bare_citations = []
    for e in facts:
        if not isinstance(e, dict):
            continue
        refs, bare = checkable_refs(str(e.get("source", "")))
        for f in bare:
            bare_citations.append((e["id"], f))
            cited_files[f] = cited_files.get(f, 0) + 1
        if not refs:
            continue
        keys = []
        for f, ks in refs:
            cited_files[f] = cited_files.get(f, 0) + 1
            keys += [(f, k) for k in ks]
        vals = numbers_in(e["value"]) if isinstance(e["value"], str) else (
            [(float(e["value"]), len(str(e["value"]).split(".")[1]) if "." in str(e["value"]) else 0)]
            if isinstance(e["value"], (int, float)) else [])
        if len(vals) != len(keys):
            unresolved.append(f"{e['id']}: {len(vals)} numbers in the value, {len(keys)} keys in the source")
            continue
        did = False
        for (v, dec), (f, k) in zip(vals, keys):
            if k == "_":
                continue
            neg = k.startswith("-")
            kk = k[1:] if neg else k
            scale = None
            ms = re.search(r"([*/])(\d+(?:\.\d+)?)$", kk)
            if ms and kk.count("[") == kk.count("]") and not kk.endswith("]"):
                scale = (ms.group(1), float(ms.group(2)))
                kk = kk[: ms.start()]
            try:
                src = resolve(load_source(f), kk)
            except Exception as exc:  # noqa: BLE001
                unresolved.append(f"{e['id']}: {f} {k}: {exc}")
                continue
            if scale:
                src = src * scale[1] if scale[0] == "*" else src / scale[1]
            if neg:
                src = -src
            tol = 0.5 * 10 ** (-dec) + 1e-9
            compared_numbers += 1
            did = True
            if abs(src - v) > tol:
                mismatches.append(f"{e['id']}: value {v} against {f} {k} = {src}")
        if did:
            compared_entries += 1

    print(f"design_facts.json: {len(facts)} entries, {len(set(ids))} unique ids")
    print(f"structure: {'OK' if not problems else str(len(problems)) + ' problem(s)'}")
    for p in problems:
        print("  PROBLEM", p)
    print(f"compared with their source files: {compared_entries} entries, {compared_numbers} numbers")
    for f in CHECKABLE:
        print(f"  cites {f}: {cited_files.get(f, 0)} entries")
    print(f"mismatches: {len(mismatches)}")
    for m in mismatches:
        print("  MISMATCH", m)
    print(f"unresolved keys or count errors: {len(unresolved)}")
    for u in unresolved:
        print("  UNRESOLVED", u)
    print(f"cited without a key (derived or text values, not compared): {len(bare_citations)}")
    for i, f in bare_citations:
        print(f"  no key: {i} ({f})")
    ok = not problems and not mismatches and not unresolved
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
