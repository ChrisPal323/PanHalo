"""Build the delivery package of the printed R5 lid: exactly the 18 print files (the set cut for a 220 mm bed), the shopping list, the build guide and the board order files.

    python3 make_package.py      writes package/PanHalo_R5_ABS and package/PanHalo_R5_ABS.zip (needs pandoc and node with playwright for the PDFs)
The picture of all parts in the guide comes from parts_picture.py (needs vtk)."""
import os, shutil, subprocess, sys, zipfile, glob, re, hashlib
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "package")
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")) + "/"
os.makedirs(HERE, exist_ok=True)
NAME = "PanHalo_R5_ABS"
W = os.path.join(HERE, NAME)
shutil.rmtree(W, ignore_errors=True)
os.makedirs(W)
CSS = """<style>body{font-family:Arial,Helvetica,sans-serif;font-size:10.5pt;line-height:1.42;color:#111;max-width:none;margin:0}
h1{font-size:19pt;margin:0 0 8pt}h2{font-size:14pt;margin:16pt 0 5pt;border-bottom:1px solid #bbb;padding-bottom:2pt;break-after:avoid}h3{font-size:11.5pt;margin:12pt 0 4pt;break-after:avoid}
img{max-width:100%;max-height:170mm;display:block;margin:6pt auto;break-inside:avoid}table{border-collapse:collapse;width:100%;margin:6pt 0;font-size:8.8pt}th,td{border:1px solid #999;padding:2.5pt 4pt;text-align:left;vertical-align:top}th{background:#e8e8e8}tr{break-inside:avoid}
code{font-family:Consolas,monospace;font-size:9pt;background:#f1f1f1;padding:0 2pt}li{margin:2.5pt 0}p{margin:5pt 0}h1,h2,h3{break-after:avoid}p:has(+ul),p:has(+ol){break-after:avoid}</style>"""
PDFJS = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [h,o,land] of JSON.parse(process.argv[2])){await p.goto('file://'+h);await p.pdf({path:o,format:'A4',landscape:land,margin:{top:'14mm',bottom:'14mm',left:'13mm',right:'13mm'},
displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:7pt;width:100%;text-align:center;color:#666"><span class="pageNumber"></span> / <span class="totalPages"></span></div>'});}await b.close()})()"""
jobs = []
def pdf(md, out, title, land=False):
    h = os.path.join(HERE, os.path.basename(out) + ".html")
    subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "-s", "--metadata", "title=" + title, "-H", os.path.join(HERE, "css.html"), md, "-o", h], check=True)
    s = open(h).read(); s = re.sub(r'<header id="title-block-header">.*?</header>', "", s, flags=re.S); open(h, "w").write(s)
    jobs.append([h, out, land])
open(os.path.join(HERE, "css.html"), "w").write(CSS)
# 1 print files
d = os.path.join(W, "1_Print_files"); os.makedirs(d)
stl = sorted(glob.glob(R + "cad/r5_abs/out/stl/*.stl"), key=lambda f: int(re.match(r"A(\d+)", os.path.basename(f)).group(1)))
assert len(stl) == 18, len(stl)
TWICE = ("A1_dome-quarter-a", "A17_dome-quarter-b", "A2_rim-quarter-with-catch", "A18_rim-quarter-plain")     # the files of which two are printed
assert all(os.path.exists(R + "cad/r5_abs/out/stl/" + t + ".stl") for t in TWICE)
for f in stl:
    b = os.path.basename(f)[:-4]
    shutil.copy2(f, os.path.join(d, b + ("_PRINT-TWICE" if b in TWICE else "") + ".stl"))
# 2 shopping list
d = os.path.join(W, "2_Shopping_list"); os.makedirs(d); shutil.copy2(R + "order/R5_abs/R5_ABS_BOM.xlsx", d)
# 3 board
d = os.path.join(W, "3_Circuit_board"); os.makedirs(d + "/fab/plots")
B = R + "pcb/r5_board/"
for f in ("README.md", "DESIGN.md", "STATUS.md", "COST.md"): shutil.copy2(B + f, d)
os.makedirs(d + "/kicad_source")
for f in ("kicad_pcb", "kicad_sch", "kicad_pro", "kicad_dru"): shutil.copy2(B + "P1_R5_board20." + f, d + "/kicad_source")
for f in ("gerbers.zip", "bom_jlc.csv", "cpl_jlc.csv", "bom_pcbway.csv", "pos_pcbway.csv", "bom_full.csv"): shutil.copy2(B + "fab/P1_R5_board20_" + f, d + "/fab")
shutil.copy2(B + "fab/P1_R5_board20.step", d + "/fab")
for f in ("board_fab.pdf", "schematic.pdf", "gerber_top.png", "gerber_bottom_seen_from_top.png"): shutil.copy2(B + "fab/plots/P1_R5_board20_" + f, d + "/fab/plots")
pdf(B + "README.md", d + "/README.pdf", "Circuit board: ordering and wiring")
pdf(B + "COST.md", d + "/COST.pdf", "Circuit board: what the order costs")
# guide
shutil.copy2(R + "docs/r5_abs/PRINT_AND_BUILD.md", W + "/BUILD_GUIDE.md")
shutil.copy2(R + "docs/r5_abs/parts_overview.png", W + "/parts_overview.png"); shutil.copy2(R + "docs/r5_abs/parts_overview.png", HERE + "/parts_overview.png")
pdf(R + "docs/r5_abs/PRINT_AND_BUILD.md", W + "/BUILD_GUIDE.pdf", "The lid printed in ABS", land=True)
open(os.path.join(HERE, "pdf.js"), "w").write(PDFJS)
import json
subprocess.run(["node", os.path.join(HERE, "pdf.js"), json.dumps(jobs)], check=True, cwd=HERE)
open(W + "/READ_ME_FIRST.txt", "w").write("""PanHalo R5, version printed in ABS
==================================

Have someone qualified check this design before it is used.
Nothing here has been printed or built yet. Not for a hot pan. Not food safe.

BUILD_GUIDE.pdf        how to print, build and use it (start here)
parts_overview.png     picture of all 18 print files with their numbers
1_Print_files          18 files = 22 pieces, cut to fit a Creality K1 (220 x 220 bed):
                       print the four files named PRINT-TWICE twice (the dome and the
                       pan rim are four quarters each), every other file once
2_Shopping_list        everything to buy, with shop links, and how to order the board
3_Circuit_board        order files for the board, revision 4 (README.pdf says which file goes where,
                       COST.pdf what the order costs);
                       kicad_source holds the drawing files, only needed to change the board

The circuit board has never been built and its program is not written yet.
Without it there is no light, no fan and no charging; everything mechanical works.
Do not connect the battery before the program is loaded (build guide, step 10).

The .md files hold the same text as the PDFs beside them. In 3_Circuit_board/fab, the
.step file, bom_full.csv and the folder plots are for looking things up only.
""")
z = os.path.join(HERE, NAME + ".zip")
if os.path.exists(z): os.remove(z)
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
    for root, _, files in os.walk(W):
        for f in sorted(files):
            p = os.path.join(root, f); zf.write(p, os.path.relpath(p, HERE))
n = sum(1 for i in zipfile.ZipFile(z).namelist() if i.endswith(".stl"))
print(z, "%.1f MB" % (os.path.getsize(z) / 1e6), "stl files:", n)
for i in zipfile.ZipFile(z).infolist(): print("  %-70s %9d" % (i.filename, i.file_size))
