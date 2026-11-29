#!/usr/bin/env python3
"""Regenerate page/assets/ from the project originals listed in page/assets_manifest.json.

Usage (from anywhere):
    python3 /home/user/panhalo/page/build_assets.py            # build every asset
    python3 /home/user/panhalo/page/build_assets.py --check    # only report what each asset would resolve to

CAD version: assets_manifest.json has "cad_version": "v4" (CAD V4 final), which forces v4 for every CAD
asset and stops with an error if one is missing. 'auto' would take a v4 file wherever one exists and fall
back to v3 file by file. Assets with "pin" keep their pinned version (the failed-airflow cutaway stays on v3
on purpose).

Interim sources: an entry with "interim_source" uses that file only while its own "source" does not exist,
and asset_info.json marks the asset "status": "interim" (the page labels it so). The fix pathlines
(assets/streamlines_fixed.json) use this: interim = the interior study's chosen basket
(analysis/cfd/fix/streamlines_fix_int_step50w.json); final = analysis/cfd/fix/streamlines_medium.json,
picked up by the next build as soon as it exists.

Standard library plus Pillow (for the image conversion). Nothing is downloaded.
"""
import argparse
import csv
import datetime
import glob
import hashlib
import json
import math
import os
import re
import shutil
import sys

PAGE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(PAGE)                      # /home/user/panhalo
MANIFEST = os.path.join(PAGE, "assets_manifest.json")
MAX_ASSET_BYTES = 4 * 1024 * 1024


def rel(p):
    return os.path.relpath(p, ROOT)


def load_manifest():
    with open(MANIFEST) as f:
        return json.load(f)


# ------------------------------------------------------------------ version resolution
def versions_for(entry, man):
    if entry.get("pin"):
        return [entry["pin"]]
    cv = man.get("cad_version", "auto")
    if cv == "auto":
        return list(man.get("cad_version_order", ["v4", "v3"]))
    return [cv]


def resolve(entry, man, key="source"):
    """Return (absolute path, version or None) for an entry's source template."""
    tmpl = entry[key]
    if entry.get("cad"):
        for v in versions_for(entry, man):
            p = os.path.join(ROOT, tmpl.format(v=v))
            if os.path.exists(p):
                return p, v
        if man.get("cad_version", "auto") != "auto" and not entry.get("pin"):
            raise SystemExit("missing %s for forced cad_version %s" % (tmpl.format(v=man["cad_version"]), man["cad_version"]))
        return None, None
    cands = entry.get("source_candidates") or [tmpl]
    for c in cands:
        hits = sorted(glob.glob(os.path.join(ROOT, c)))
        if hits:
            return hits[0], None
    return None, None


# ------------------------------------------------------------------ builders
def build_image(src, dst, entry, man):
    from PIL import Image
    d = dict(man.get("image_defaults", {}))
    d.update({k: entry[k] for k in ("width", "format", "quality") if k in entry})
    im = Image.open(src)
    im = im.convert("RGB")
    # optional "crop": [left, top, right, bottom] as fractions of the source, applied before resizing.
    # Used to drop empty studio background (and a baked-in title) so the product fills the frame on the page.
    # Check it still frames the product when a new render replaces the source (the page's <img> width/height
    # attributes carry the cropped aspect ratio; asset_info.json records the new size).
    if entry.get("crop"):
        l, t, r, b = [float(x) for x in entry["crop"]]
        im = im.crop((round(l * im.width), round(t * im.height), round(r * im.width), round(b * im.height)))
    w = int(d.get("width", 1200))
    if im.width > w:
        h = round(im.height * w / im.width)
        im = im.resize((w, h), Image.LANCZOS)
    fmt = d.get("format", "webp").lower()
    if fmt == "webp":
        im.save(dst, "WEBP", quality=int(d.get("quality", 82)), method=6)
    else:
        im.save(dst, "JPEG", quality=int(d.get("quality", 84)), optimize=True, progressive=True)
    return {"width": im.width, "height": im.height}


VIEWER_PATCHES = [
    # 1. tell the page when the meshes are built (used to wire the part-highlight buttons)
    ("root.classList.add('pv-ready');",
     "root.classList.add('pv-ready');\n      if (opts.onReady) { try { opts.onReady(parts); } catch (e) { if (window.console) console.warn(e); } }"),
    # 2. expose the meshes and a redraw hook
    ("return { setView: setView, setSection: setSection, setGroupHidden: setGroupHidden };",
     "return { setView: setView, setSection: setSection, setGroupHidden: setGroupHidden, parts: parts,\n"
     "             redraw: function () { needs = true; } };"),
]


def build_viewer_js(src, dst):
    s = open(src).read()
    applied = []
    for old, new in VIEWER_PATCHES:
        if old in s:
            s = s.replace(old, new, 1)
            applied.append(True)
        else:
            applied.append(False)
            print("  WARNING viewer.js patch anchor not found: %r" % old[:50])
    head = "/* Copied from cad/viewer.js by page/build_assets.py. Do not edit here; edit cad/viewer.js and rebuild. */\n"
    open(dst, "w").write(head + s)
    return {"patched": all(applied)}


def r2(x, nd=2):
    return round(float(x), nd)


def build_section(src, dst):
    d = json.load(open(src))
    keep = ("name", "label", "group", "role", "material", "kind")
    parts = []
    for p in d.get("parts", []):
        q = {k: p.get(k) for k in keep}
        q["outlines_rz"] = [[[r2(a), r2(b)] for a, b in poly] for poly in (p.get("outlines_rz") or [])]
        q["features_rz"] = [[[r2(a), r2(b)] for a, b in poly] for poly in (p.get("features_rz") or [])]
        parts.append(q)
    out = {k: d.get(k) for k in ("units", "model", "coordinates", "roles", "levels", "flow_paths", "pans")}
    out["parts"] = parts
    json.dump(out, open(dst, "w"), separators=(",", ":"))
    return {"model": d.get("model"), "parts": len(parts)}


def build_streamlines(src, dst):
    d = json.load(open(src))
    lines = []
    for s in d.get("streamlines", []):
        q = {k: s.get(k) for k in ("kind", "end", "travel_time_s", "seed_mass_fraction")}
        q["points"] = [[r2(a), r2(b)] for a, b in s["points"]]
        if s.get("speed_m_s"):
            q["speed_m_s"] = [r2(v, 3) for v in s["speed_m_s"]]
        lines.append(q)
    json.dump({"meta": d.get("meta"), "streamlines": lines}, open(dst, "w"), separators=(",", ":"))
    return {"case": (d.get("meta") or {}).get("case"), "lines": len(lines)}


# --- hero callouts: same camera model as cad/make_renders_v3.py:project()
def _norm(v):
    L = math.sqrt(sum(c * c for c in v))
    return [c / L for c in v]


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def project(shot, p):
    W, H = shot["resolution"]
    t = shot["target"]
    if "cam" in shot:
        c = shot["cam"]
    else:
        o = shot["orbit"]
        a, e = math.radians(o["az"]), math.radians(o["el"])
        c = [t[0] + o["dist"] * math.sin(a) * math.cos(e), t[1] - o["dist"] * math.cos(a) * math.cos(e), t[2] + o["dist"] * math.sin(e)]
    f = _norm([t[i] - c[i] for i in range(3)])
    r = _norm(_cross(f, [0, 0, 1]))
    u = _cross(r, f)
    d = [p[i] - c[i] for i in range(3)]
    x, y, z = (sum(d[i] * v[i] for i in range(3)) for v in (r, u, f))
    big = max(W, H)
    if shot.get("ortho_scale"):
        s = big / shot["ortho_scale"]
        return (W / 2 + x * s + shot.get("shift_x", 0) * big, H / 2 - y * s - shot.get("shift_y", 0) * big)
    k = shot.get("lens", 50) / 36.0 * big
    return (W / 2 + k * x / z + shot.get("shift_x", 0) * big, H / 2 - k * y / z - shot.get("shift_y", 0) * big)


def build_callouts(entry, man, hero_version, crop=None):
    """Marker positions as fractions of the hero image as the page shows it: when the hero asset is cropped,
    the positions projected on the full render are mapped into the crop (markers outside it are dropped)."""
    out = {"version": hero_version, "markers": [], "note": ""}
    if not hero_version:
        out["note"] = "no hero image"
        return out
    scene_p = os.path.join(ROOT, entry["source"].format(v=hero_version))
    geom_p = os.path.join(ROOT, entry["source_geometry"].format(v=hero_version))
    if not (os.path.exists(scene_p) and os.path.exists(geom_p)):
        out["note"] = "scene or section file missing for %s; markers left out" % hero_version
        return out
    sc = json.load(open(scene_p))
    shot = next((s for s in sc.get("shots", []) if s.get("name") == "hero"), None)
    if not shot:
        out["note"] = "no 'hero' shot in %s" % rel(scene_p)
        return out
    off = (sc.get("scene_offset_mm") or [0, 0, 0])[2]
    sp = json.load(open(geom_p))
    parts = {p["name"]: p for p in sp.get("parts", [])}
    levels = sp.get("levels", {})
    az = math.radians(shot.get("orbit", {}).get("az", 0)) if "orbit" in shot else 0.0
    base = math.atan2(-math.cos(az), math.sin(az))            # horizontal direction toward the camera
    W, H = shot["resolution"]
    for a in entry["anchors"]:
        p = parts.get(a["part"])
        pts = [pt for poly in ((p or {}).get("outlines_rz") or []) for pt in poly] if p else []
        if not pts:
            continue
        rs = [q[0] for q in pts]
        zs = [q[1] for q in pts]
        if a["zfrac"] == "surface":                                  # a point on the glass top surface
            R = levels.get("glass_R", 172.0)
            zc = levels.get("glass_sphere_centre_z", -165.73)
            rr = float(a["r"])
            zz = zc + math.sqrt(max(R * R - rr * rr, 0.0))
        else:
            rr = max(rs) if a["r"] == "max" else float(a["r"])
            zz = min(zs) + float(a["zfrac"]) * (max(zs) - min(zs))
        ang = base + math.radians(a.get("angle", 0))
        x, y = project(shot, (rr * math.cos(ang) / 1000.0, rr * math.sin(ang) / 1000.0, (zz + off) / 1000.0))
        fx, fy = x / W, y / H
        if crop:
            l, t, r, b = [float(c) for c in crop]
            fx, fy = (fx - l) / (r - l), (fy - t) / (b - t)
            if not (0.02 <= fx <= 0.98 and 0.02 <= fy <= 0.98):
                out["note"] += "marker %d outside the crop; " % a["n"]
                continue
        out["markers"].append({"n": a["n"], "key": a["key"], "x": round(fx, 4), "y": round(fy, 4)})
    out["image"] = [W, H]
    if crop:
        out["crop"] = crop
    return out


def build_bom(src, dst):
    research = "".join(open(f, errors="ignore").read() for f in glob.glob(os.path.join(ROOT, "research", "*.md")))

    def num(s):
        try:
            return float(s)
        except (TypeError, ValueError):
            return None

    rows, totals, notes = [], {}, ""
    for r in csv.DictReader(open(src)):
        cat = (r.get("category") or "").strip()
        if cat == "total":
            totals[r["stage"]] = {"subtotal": num(r["subtotal_usd"]), "note": r.get("notes", "")}
            continue
        if cat == "notes":
            notes = r.get("item", "")
            continue
        url = (r.get("url") or "").strip()
        link = None
        if url:
            n = re.sub(r"^https?://", "", url).rstrip("/")
            if n in research or re.sub(r"^www\.", "", n) in research:
                link = url if url.startswith("http") else "https://" + url
        rows.append({
            "stage": r["stage"], "id": r["id"], "item": r["item"], "part": r["exact_part"], "vendor": r["vendor"],
            "link": link, "unit": num(r["unit_price_usd"]), "qty": num(r["qty"]), "subtotal": num(r["subtotal_usd"]),
            "part_status": r["part_status"], "price_status": r["price_status"], "source": r["source"],
            "order_first": bool((r.get("order_first") or "").strip()), "optional": bool((r.get("optional") or "").strip()),
            "category": cat, "notes": r.get("notes", ""),
        })
    json.dump({"rows": rows, "totals": totals, "revision": notes}, open(dst, "w"), separators=(",", ":"))
    return {"rows": len(rows), "links": sum(1 for x in rows if x["link"])}


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="resolve only, write nothing")
    a = ap.parse_args()
    man = load_manifest()
    os.makedirs(os.path.join(PAGE, "assets"), exist_ok=True)
    info = {"built_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
            "cad_version_setting": man.get("cad_version"), "assets": {}, "pending": []}
    resolved = {}
    hero_version = None
    order = sorted(man["assets"].items(), key=lambda kv: kv[1]["kind"] in ("callouts", "info"))
    for path, e in order:
        kind = e["kind"]
        dst = os.path.join(PAGE, path)
        if kind == "info":
            continue
        interim = False
        if kind == "callouts":
            src, ver = None, hero_version
        else:
            src, ver = resolve(e, man)
        if kind != "callouts" and not src and e.get("interim_source"):
            # the final file is not written yet: use the named interim file and say so in asset_info.json.
            # As soon as the final source exists, resolve() finds it and the interim file is no longer used.
            p = os.path.join(ROOT, e["interim_source"])
            if os.path.exists(p):
                src, interim = p, True
        if kind != "callouts" and not src:
            if e.get("optional"):
                info["pending"].append(path)
                info["assets"][path] = {"status": "pending", "source": e["source"]}
                resolved[path] = {"status": "pending"}
                if os.path.exists(dst) and not a.check:
                    os.remove(dst)                       # a stale optional file must not survive
                print("  pending  %-28s (no %s yet)" % (path, e["source"]))
                continue
            raise SystemExit("missing source for %s: %s" % (path, e["source"]))
        if kind == "image" and path == "assets/hero.webp":
            hero_version = ver
        print("  %-8s %-28s <- %s%s" % (ver or "-", path, rel(src) if src else e["source"].format(v=ver),
                                        "  (INTERIM until %s exists)" % e["source"] if interim else ""))
        if a.check:
            continue
        extra = {}
        if kind == "image":
            extra = build_image(src, dst, e, man)
        elif kind == "copy":
            shutil.copyfile(src, dst)
        elif kind == "viewer_js":
            extra = build_viewer_js(src, dst)
        elif kind == "section":
            extra = build_section(src, dst)
        elif kind == "streamlines":
            extra = build_streamlines(src, dst)
        elif kind == "callouts":
            co = build_callouts(e, man, hero_version, man["assets"].get("assets/hero.webp", {}).get("crop"))
            json.dump(co, open(dst, "w"), indent=1)
            src = os.path.join(ROOT, e["source"].format(v=hero_version)) if hero_version else None
            extra = {"markers": len(co["markers"]), "note": co["note"]}
        elif kind == "bom":
            extra = build_bom(src, dst)
        size = os.path.getsize(dst)
        if size > MAX_ASSET_BYTES:
            raise SystemExit("%s is %.1f MB, over the 4 MB limit" % (path, size / 1e6))
        sha = hashlib.sha1(open(dst, "rb").read()).hexdigest()[:12]
        rec = {"version": ver, "source": rel(src) if src else None, "bytes": size, "sha1": sha}
        rec.update(extra)
        if e.get("interim_source"):
            rec["status"] = "interim" if interim else "final"
            if interim:
                rec["final_source"] = e["source"]
                rec["note"] = e.get("interim_note", "")
                info.setdefault("interim", []).append(path)
        info["assets"][path] = rec
        resolved[path] = {"version": ver, "source": rel(src) if src else None, "bytes": size}
        if "status" in rec:
            resolved[path]["status"] = rec["status"]
    if a.check:
        return
    vers = sorted({r.get("version") for r in info["assets"].values() if r.get("version")})
    info["cad_versions_in_use"] = vers
    json.dump(info, open(os.path.join(PAGE, "assets", "asset_info.json"), "w"), indent=1)
    man["resolved"] = {"built_at": info["built_at"], "cad_versions_in_use": vers, "pending": info["pending"],
                       "interim": info.get("interim", []), "assets": resolved}
    with open(MANIFEST, "w") as f:
        json.dump(man, f, indent=2)
        f.write("\n")
    total = sum(r.get("bytes", 0) for r in resolved.values())
    print("done: %d assets, %.2f MB, CAD versions in use: %s, pending: %s, interim: %s" % (
        len(resolved), total / 1e6, vers, info["pending"] or "none", info.get("interim") or "none"))


if __name__ == "__main__":
    main()


# The page host serves data only as JSON, so the binary mesh pack is also written as base64 in
# assets/model_bin.json (the page's viewer reads that file; assets/model.bin stays for local use).
def _write_model_bin_json():
    import base64 as _b64, json as _json, os as _os
    here = _os.path.dirname(_os.path.abspath(__file__))
    src = _os.path.join(here, 'assets', 'model.bin')
    if _os.path.exists(src):
        raw = open(src, 'rb').read()
        _json.dump({'b64': _b64.b64encode(raw).decode('ascii'), 'bytes': len(raw),
                    'note': 'base64 of model.bin (the 3D mesh pack)'},
                   open(_os.path.join(here, 'assets', 'model_bin.json'), 'w'))


try:
    _write_model_bin_json()
except Exception as _e:  # never break the build over the convenience copy
    print('model_bin.json not written:', _e)
