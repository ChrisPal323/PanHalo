"""Battery pack: BP-52 Jauch LP103450JH+PCM+PTC+2 WIRES 70MM, 1,920 mAh, discharge to 60 C: the one pack of P1 [brief 10.12
item 4]. (The USE-104060 pack is removed.)

LOCAL FRAME: origin at the centre of the pack's footprint on its BOTTOM face; length along x with the protection
board and the lead exit at +x; width along y; thickness up z. Place on the spreader plate's tape (z 39.56 in the
head) with .translate((0, 0, z)).

Source: proto/research/R7_flat_battery.md 3.1, 5, 8.3, 11; architecture r2 3.6 (pocket, gate G2), 3.8 (leads).
"""
import cadquery as cq
from cadquery import Vector as V

from . import dim

PACKS = {
    "BP-52": dict(name="Jauch LP103450JH+PCM+PTC+2 WIRES 70MM", L=54.0, W=34.5, T=10.5, T_gate=10.34, lead_awg=None, lead_len=70.0,
                  lead_od=1.2, lead_zone=(27.0, 32.0, 8.0), plug="bare wires", mass=35.0),
}
dim("BP-52 Jauch LP103450JH", "L x W x T", "54.0 x 34.5 x 10.5 (listed, about)", "-", "UNCONFIRMED: maker sheet to read; drawn at 10.5", "R7 8.3")
dim("BP-52 Jauch LP103450JH", "leads", "2 bare wires 70 mm, gauge not seen", "into E1-J2; thinner than 24 AWG: strip 16, fold back double (brief 10.11 item 3)", "UNCONFIRMED", "arch 2.4; brief 10.11")


def pack(pn="BP-52", worst=True, swollen=False, leads=True):
    """Pack body at its maxima, thickness at the G2 acceptance limit (10.34) when worst, +1.0 swelling room when swollen
    (brief 10.3), and the leads as they leave the board end (a flat pair 5 mm long in the lead zone, then up).
    Source: R7 3.1 and 5; architecture 3.6 gate G2."""
    p = PACKS[pn]
    T = (p["T_gate"] if worst and p["T"] <= p["T_gate"] else p["T"]) + (1.0 if swollen else 0.0)
    body = cq.Solid.makeBox(p["L"], p["W"], T, V(-p["L"] / 2, -p["W"] / 2, 0))
    if not leads:
        return body
    d = p["lead_od"]
    x0, x1, _ = p["lead_zone"]
    zc = min(T, p["T"]) * 0.5
    run = cq.Solid.makeBox(x1 - x0 - 1.0, 2 * d, d, V(p["L"] / 2, -d, zc - d / 2))
    up = cq.Solid.makeBox(d, 2 * d, T - zc + 0.5, V(p["L"] / 2 + (x1 - x0) - 1.0 - d, -d, zc - d / 2))
    return cq.Compound.makeCompound([body, run, up])
