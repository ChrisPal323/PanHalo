#!/usr/bin/env python3
"""Pictures of the board file: python3 plot.py <out.png> <layer,layer> [x0 y0 x1 y1 (model mm)] [pixels wide]"""
import os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__))
def svg(pcb, layers, out):
    subprocess.run(["kicad-cli", "pcb", "export", "svg", "--layers", layers, "--mode-single", "--page-size-mode", "0", "--drill-shape-opt", "2", "-o", out, pcb], check=True, capture_output=True)
if __name__ == "__main__":
    pcb = os.environ.get("PCB", os.path.join(H, "P1_R5_board20.kicad_pcb"))
    out, layers = sys.argv[1], sys.argv[2]
    box = [float(v) for v in sys.argv[3:7]] or [-45, -45, 45, 45]
    px = int(sys.argv[7]) if len(sys.argv) > 7 else 1500
    s = out + ".svg"
    svg(pcb, layers, s)
    import re
    import cairosvg
    t = open(s).read()
    x, y, w, h = 100 + box[0], 100 - box[3], box[2] - box[0], box[3] - box[1]
    t = re.sub(r'width="[\d.]+mm" height="[\d.]+mm" viewBox="[^"]+"', f'width="{w}mm" height="{h}mm" viewBox="{x} {y} {w} {h}"', t, count=1)
    cairosvg.svg2png(bytestring=t.encode(), write_to=out, output_width=px, output_height=int(px * h / w), background_color="white")
    os.remove(s)
