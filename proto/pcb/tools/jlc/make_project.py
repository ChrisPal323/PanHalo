#!/usr/bin/env python3
"""Create (or refresh) a KiCad 9 project set up for JLCPCB.

    python3 make_project.py <project_dir> <name> [--layers 2|4] [--title "..."]

Writes in <project_dir>:
  <name>.kicad_pro   board-setup minimums and net classes from jlc_rules.json
  <name>.kicad_dru   custom rules (copy of jlcpcb_<n>layer.kicad_dru)
  fp-lib-table, sym-lib-table   the shared PanHalo project library (../lib or proto/pcb/lib)
An existing .kicad_pro is updated in place (its other settings are kept).
Plain Python 3; no KiCad needed.
"""
import argparse
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PCB_ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))       # proto/pcb
LIB_DIR = os.path.join(PCB_ROOT, "lib")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project_dir")
    ap.add_argument("name")
    ap.add_argument("--layers", type=int, default=2, choices=(2, 4))
    a = ap.parse_args()

    rules = json.load(open(os.path.join(HERE, "jlc_rules.json")))
    use = rules["use"][f"{a.layers}layer"]
    os.makedirs(a.project_dir, exist_ok=True)
    pro_path = os.path.join(a.project_dir, a.name + ".kicad_pro")
    base = pro_path if os.path.exists(pro_path) else os.path.join(HERE, "base_kicad9.kicad_pro")
    pro = json.load(open(base))
    pro["meta"]["filename"] = a.name + ".kicad_pro"

    ds = pro["board"]["design_settings"]
    r = ds["rules"]
    r.update({
        "min_clearance": use["min_clearance"],
        "min_track_width": use["min_track_width"],
        "min_connection": use["min_track_width"],
        "min_via_diameter": use["min_via_diameter"],
        "min_via_annular_width": use["min_via_annular_width"],
        "min_through_hole_diameter": use["min_through_hole_diameter"],
        "min_hole_to_hole": use["min_hole_to_hole"],
        "min_hole_clearance": use["min_hole_clearance"],
        "min_copper_edge_clearance": use["min_copper_edge_clearance"],
        "min_silk_clearance": use["min_silk_clearance"],
        "min_text_height": use["min_text_height"],
        "min_text_thickness": use["min_text_thickness"],
        "solder_mask_to_copper_clearance": 0.0,
    })
    d = ds["defaults"]
    d.update({"silk_line_width": 0.15, "silk_text_size_h": 1.0, "silk_text_size_v": 1.0,
              "silk_text_thickness": 0.15, "board_outline_line_width": 0.1,
              "zones": {"min_clearance": use["zone_clearance"]}})
    # every DRC finding that matters for manufacture is an error; nothing is ignored
    sev = ds.setdefault("rule_severities", {})
    for k in ("annular_width", "clearance", "connection_width", "copper_edge_clearance", "courtyards_overlap",
              "drill_out_of_range", "duplicate_footprints", "extra_footprint", "hole_clearance", "hole_to_hole",
              "holes_co_located", "invalid_outline", "item_on_disabled_layer", "malformed_courtyard",
              "missing_footprint", "net_conflict", "npth_inside_courtyard", "pth_inside_courtyard",
              "shorting_items", "solder_mask_bridge", "starved_thermal", "text_height", "text_thickness",
              "through_hole_pad_without_hole", "track_width", "tracks_crossing", "unconnected_items",
              "via_dangling", "track_dangling", "zones_intersect", "footprint_symbol_mismatch",
              "lib_footprint_issues"):
        sev[k] = "error"
    for k in ("silk_over_copper", "silk_overlap", "silk_edge_clearance", "lib_footprint_mismatch",
              "isolated_copper", "copper_sliver", "footprint_type_mismatch", "missing_courtyard",
              "footprint_filters_mismatch", "mirrored_text_on_front_layer", "nonmirrored_text_on_back_layer",
              "text_on_edge_cuts", "unresolved_variable", "padstack", "track_angle", "track_segment_length"):
        sev.setdefault(k, "warning")
    ds["track_widths"] = [0.0, 0.2, 0.3, 0.5, 1.0, 1.5]
    ds["via_dimensions"] = [{"diameter": 0.0, "drill": 0.0}, {"diameter": 0.6, "drill": 0.3},
                            {"diameter": 0.8, "drill": 0.4}]

    ns = pro["net_settings"]
    tmpl = ns["classes"][0]
    classes, patterns = [], []
    for i, (name, nc) in enumerate(rules["netclasses"].items()):
        c = dict(tmpl)
        c.update({"name": name, "track_width": nc["track_width"], "clearance": nc["clearance"],
                  "via_diameter": nc["via_diameter"], "via_drill": nc["via_drill"],
                  "priority": 2147483647 if name == "Default" else i})
        for k in ("diff_pair_width", "diff_pair_gap"):
            if k in nc:
                c[k] = nc[k]
        classes.append(c)
        for p in nc.get("patterns", []):
            # nets named by power symbols or global labels have no prefix ("VBUS");
            # nets named by local labels carry the sheet path ("/USB_DP"): match both
            patterns.append({"netclass": name, "pattern": p})
            patterns.append({"netclass": name, "pattern": "/" + p})
    ns["classes"] = classes
    ns["netclass_patterns"] = patterns

    pro.setdefault("text_variables", {})["JLC_RULES"] = f"JLCPCB standard {a.layers}-layer (PanHalo jlc_rules.json)"
    with open(pro_path, "w") as f:
        json.dump(pro, f, indent=2)
        f.write("\n")

    shutil.copyfile(os.path.join(HERE, f"jlcpcb_{a.layers}layer.kicad_dru"),
                    os.path.join(a.project_dir, a.name + ".kicad_dru"))

    rel = os.path.relpath(LIB_DIR, os.path.abspath(a.project_dir))
    with open(os.path.join(a.project_dir, "fp-lib-table"), "w") as f:
        f.write("(fp_lib_table\n  (version 7)\n"
                f'  (lib (name "panhalo_p1")(type "KiCad")(uri "${{KIPRJMOD}}/{rel}/panhalo_p1.pretty")'
                '(options "")(descr "PanHalo P1 project footprints"))\n)\n')
    with open(os.path.join(a.project_dir, "sym-lib-table"), "w") as f:
        f.write("(sym_lib_table\n  (version 7)\n"
                f'  (lib (name "panhalo_p1")(type "KiCad")(uri "${{KIPRJMOD}}/{rel}/panhalo_p1.kicad_sym")'
                '(options "")(descr "PanHalo P1 project symbols"))\n)\n')
    print("wrote", pro_path, "and rules, library tables")


if __name__ == "__main__":
    main()
