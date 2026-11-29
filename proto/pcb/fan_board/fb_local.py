"""Run 3 scripted copper round the motor driver U1 and the step-up U2 (called by fb_route.power_copper).
Board frame (mm from the centre, +y back). Every coordinate is taken from the pads where it matters; the lanes were
laid out by hand after TI's layout example (MCF8316A datasheet figure 10-1) and are checked by DRC like everything else.
Widths: VM 0.3 to 1.0 (Power class floor 0.3), the driver's small nets 0.2 to 0.4, the step-up's 0.15 to 0.4."""
import pcbnew

F, B, I1, I2 = pcbnew.F_Cu, pcbnew.B_Cu, pcbnew.In1_Cu, pcbnew.In2_Cu


def motor_phases(c):
    """U1's outputs to J1: MOT_W on F.Cu 0.8 mm; MOT_V and MOT_U through one via each to In2 (1.0 mm), two vias each
    between J1's pads and 1.0 mm F.Cu to the poles (run 2's scheme, moved with U1)."""
    T = c.track
    p = {n: c.pxy("U1", n) for n in ("13", "14", "16", "17", "19", "20")}
    yb, yv = 1.6, 2.3                          # vias at y 2.3 leave room for a 1.0 mm VM lane on In2 at y 1.175
    for n, net in (("13", "MOT_U"), ("14", "MOT_U"), ("16", "MOT_V"), ("17", "MOT_V"), ("19", "MOT_W"), ("20", "MOT_W")):
        T(net, [p[n], (p[n][0], yb)], 0.3, F)
    xw = (p["19"][0] + p["20"][0]) / 2
    xv = (p["16"][0] + p["17"][0]) / 2
    xu = (p["13"][0] + p["14"][0]) / 2
    T("MOT_W", [(p["20"][0], yb), (p["19"][0], yb)], 0.3, F)
    T("MOT_W", [(xw, yb), (xw, 3.2), (6.35, 3.2), (6.35, 4.6)], 0.8, F)
    T("MOT_V", [(p["17"][0], yb), (p["16"][0], yb)], 0.3, F)
    T("MOT_V", [(xv, yb), (xv, yv)], 0.5, F)
    T("MOT_U", [(p["14"][0], yb), (p["13"][0], yb)], 0.3, F)
    T("MOT_U", [(xu, yb), (xu, yv)], 0.5, F)
    c.via("MOT_V", (xv, yv)); c.via("MOT_U", (xu, yv))
    T("MOT_V", [(xv, yv + 0.2), (xv, 5.6), (8.35, 5.6)], 1.0, I2)
    T("MOT_U", [(xu, yv + 0.2), (xu, 3.9), (12.35, 3.9)], 1.0, I2)
    for v in ((8.35, 5.6), (8.35, 6.9)):
        c.via("MOT_V", v)
    T("MOT_V", [(8.35, 5.6), (8.35, 6.9)], 1.0, I2)
    T("MOT_V", [(8.35, 5.6), (8.35, 6.9)], 1.0, F)
    T("MOT_V", [(8.35, 6.25), (10.35, 6.25)], 1.0, F)
    for v in ((12.35, 3.9), (12.35, 5.2)):
        c.via("MOT_U", v)
    T("MOT_U", [(12.35, 3.9), (12.35, 5.2)], 1.0, I2)
    T("MOT_U", [(12.35, 3.9), (12.35, 5.2)], 1.0, F)
    T("MOT_U", [(12.35, 4.55), (14.35, 4.55)], 1.0, F)
    return [f"phases: MOT_W F.Cu 0.8 mm from U1 via (x {xw:.2f}, y 3.15) to J1 pole 3; MOT_V, MOT_U one via each to In2 "
            f"1.0 mm, two vias each between J1's pads, F.Cu 1.0 mm to poles 2 and 1"]


def driver_right(c):
    """Pins 1-12 (DVDD .. PGND) to their capacitors and the buck resistor (DESIGN.md 11)."""
    T = c.track
    P = lambda n: c.pxy("U1", n)
    xe = P("9")[0] + 0.15                       # just inside the pads' outer half
    xo = P("9")[0] + 0.3                        # pad outer edge
    log = []
    # VM: bar over pins 9-11, to C15 (100 nF) and along the VM lane (y -0.3) to C16 (10 uF), C23 (CP cap) and the feed vias
    T("VM", [(xe, P("9")[1]), (xe, P("11")[1])], 0.3, F)
    c15v = c.pxy("C15", "1")
    T("VM", [(xe, c15v[1]), c15v], 0.3, F)
    yl = -0.3
    c16v, c23v = c.pxy("C16", "1"), c.pxy("C23", "2")
    T("VM", [(c15v[0], yl), (7.0, yl)], 0.3, F)
    T("VM", [(c15v[0], c15v[1]), (c15v[0], yl)], 0.3, F)
    T("VM", [(c16v[0], yl + 0.1), (c16v[0], c16v[1] - 0.5)], 0.5, F)
    T("VM", [(c23v[0], yl), (c23v[0], c23v[1] + 0.3)], 0.4, F)
    v1, v2 = (7.0, -0.4), (7.1, -1.3)
    c.via("VM", v1); c.via("VM", v2)
    T("VM", [v1, v2], 0.5, F)
    T("VM", [v2, (c23v[0] + 0.3, v2[1])], 0.5, F)
    log.append("VM: bar on pins 9-11, C15 at the pins, lane y -0.3 to C16, C23 and two feed vias (7.0, -0.4), (7.1, -1.3)")
    # pin 12 (PGND) to C15's ground pad (the 100 nF returns next to pin 12, as TI shows)
    T("GND", [(xe, P("12")[1]), (xo + 0.1, P("12")[1]), c.pxy("C15", "2")], 0.3, F)
    # CP (pin 8): up-right jog to y -1.35, then to C23's CP pad
    c23c = c.pxy("C23", "1")
    T("DRV_CP", [(xe, P("8")[1]), (xo, P("8")[1]), (xo + 0.3, -1.35), (c23c[0] - 0.2, -1.35)], 0.2, F)
    # CPH (7), CPL (6) straight to C22
    T("DRV_CPH", [(xe, P("7")[1]), (xo, P("7")[1]), (c.pxy("C22", "1")[0] - 0.2, c.pxy("C22", "1")[1])], 0.2, F)
    T("DRV_CPL", [(xe, P("6")[1]), (xo, P("6")[1]), (c.pxy("C22", "2")[0] - 0.2, c.pxy("C22", "2")[1])], 0.2, F)
    # BUCK_SW (5): short step down, lane y -3.45 to above R13's BUCK_SW pad
    r13sw, r13b = c.pxy("R13", "1"), c.pxy("R13", "2")
    T("DRV_BUCK_SW", [(xe, P("5")[1]), (xo + 0.05, P("5")[1]), (xo + 0.35, -3.45), (r13sw[0], -3.45),
                      (r13sw[0], r13sw[1] + 0.8)], 0.25, F)
    # BUCK (3): lane y -4.15 then down to R13's BUCK pad, then to C20 (TI: FB_BK as wide as possible)
    T("DRV_BUCK", [(xe + 0.1, P("3")[1]), (r13b[0] - 0.25, P("3")[1]), (r13b[0], P("3")[1] - 0.25), (r13b[0], r13b[1] + 0.8)], 0.4, F)
    c20b = c.pxy("C20", "1")
    T("DRV_BUCK", [(r13b[0], r13b[1] - 0.8), (r13b[0], c20b[1] + 0.8)], 0.5, F)
    # DVDD (1): around the corner to C19
    c19 = c.pxy("C19", "1")
    T("DRV_DVDD", [(xe, P("1")[1]), (xo + 0.05, P("1")[1]), (c19[0], P("1")[1] - 0.3), (c19[0], c19[1] + 0.2)], 0.25, F)
    log.append("U1 right side: CP, CPH, CPL straight to C23 / C22; BUCK_SW lane y -3.45, BUCK lane y -4.15 (0.4 mm) to "
               "R13 and C20; DVDD round the corner to C19")
    return log


def driver_left(c):
    """AVDD (27) and AGND (26) to C24 straight across."""
    P = lambda n: c.pxy("U1", n)
    xe = P("27")[0] - 0.15
    a = c.pxy("C24", "1")
    g = c.pxy("C24", "2")
    c.track("DRV_AVDD", [(xe, P("27")[1]), (a[0] + 0.15, a[1])], 0.2, F)
    return ["U1 left: AVDD straight to C24 (its ground pad goes to its own via: fb_patches)"]


def vm_feed(c):
    """VM from the thermostat terminal J3 pole 2 to U1: two vias beside J3's long pad, In2 1.0 mm to the left of U1,
    0.8 mm over U1's top between its pad vias and the phase vias, down the right side to the two feed vias."""
    T = c.track
    j = c.pad("J3", "2")
    jl = [p for p in j if p.GetSizeY() > p.GetSizeX() or True]
    long_pad = max(c.pad("J3", "2"), key=lambda p: pcbnew.ToMM(p.GetSizeX()) * pcbnew.ToMM(p.GetSizeY()))
    from fb_routing_base import BF
    jx, jy = BF(long_pad.GetPosition())
    sx = jx + pcbnew.ToMM(long_pad.GetBoundingBox().GetWidth()) / 2       # pad's right edge
    va, vb = (sx + 0.6, -3.5), (sx + 0.6, -4.4)
    for v in (va, vb):
        T("VM", [(sx - 0.4, v[1]), v], 0.6, F)
        c.via("VM", v)
    T("VM", [vb, va], 1.0, I2)
    T("VM", [va, (-5.4, 1.175)], 1.0, I2)
    T("VM", [(-5.4, 1.175), (7.2, 1.175)], 1.0, I2)     # between U1's pad vias (top 0.5) and the phase vias (from 2.0)
    T("VM", [(7.2, 1.175), (7.2, -1.3), (7.1, -1.3)], 0.8, I2)
    T("VM", [(7.2, -0.4), (7.0, -0.4)], 0.8, I2)
    return [f"VM feed: J3 pole 2 -> vias {va}, {vb} -> In2 1.0 mm, also over U1 (y 1.175) -> vias (7.0, -0.4), (7.1, -1.3)"]


def stepup_local(c):
    """VIN (pin 9) to C3 and L1's VBAT end; SS (pin 10) to C6; BOOT (pin 8) to a via (the router takes it to C5)."""
    T = c.track
    p9, p10, p8 = c.pxy("U2", "9"), c.pxy("U2", "10"), c.pxy("U2", "8")
    c3 = c.pxy("C3", "1")
    T("VBAT_SW", [(p9[0] + 0.2, p9[1]), (-11.35, p9[1] + 0.3), (-11.35, 11.6), (-9.3, 11.6)], 0.3, F)
    T("VBAT_SW", [(-11.35, c3[1]), (c3[0], c3[1])], 0.3, F)
    T("STEPUP_SS", [(p10[0], p10[1] + 0.15), (p10[0], 10.22), (-13.6, 10.22), c.pxy("C6", "1")], 0.15, F)
    T("STEPUP_BOOT", [(p8[0] + 0.2, p8[1]), (-11.25, p8[1]), (-10.95, 8.95)], 0.2, F)
    c.via("STEPUP_BOOT", (-10.95, 8.95))
    return ["U2: VIN to C3 and L1, SS to C6, BOOT to a via under L1's edge"]


def nine_volt_paths(c):
    """The 0.65 A (1.0 A at the eFuse limit) path after the step-up, drawn by hand because the small pads round U2
    leave the router no room for 0.5 mm copper:
      +9V       C10 pad 1 -> two vias -> In2 1.0 mm down the left edge -> via at U3 pin 4 (IN);
      9V_FUSED  U3 pin 5 (OUT) -> via -> B.Cu 0.6 mm along y -3.6 -> shunt R12 pad 1 (underside), and R12 to NT1;
      TSTAT_OUT R12 pad 2 -> via -> In2 1.0 mm under U3 -> via -> J3 pole 1's front pad (the thermostat terminal)."""
    T = c.track
    log = []
    # +9V
    c10 = c.pxy("C10", "1")
    va, vb = (-23.0, 4.15), (-23.3, 3.4)
    T("+9V", [c10, (c10[0] - 0.1, 4.9), va, vb], 0.8, F)
    c.via("+9V", va); c.via("+9V", vb)
    T("+9V", [va, vb], 1.0, I2)
    u34 = c.pxy("U3", "4")
    vc = (-16.2, -12.2)
    T("+9V", [vb, (-22.9, 2.9), (-22.9, -2.6), (-20.5, -9.5), (-18.0, -11.6), vc], 1.0, I2)
    c.via("+9V", vc)
    T("+9V", [vc, (u34[0], u34[1] - 0.6)], 0.6, F)
    log.append("+9V: C10 -> vias (-23.0, 4.15), (-23.3, 3.4) -> In2 1.0 mm down the left edge -> via (-16.2, -12.2) -> U3 pin 4")
    # 9V_FUSED
    u35 = c.pxy("U3", "5")
    vf = (-15.9, -5.2)
    T("9V_FUSED", [(u35[0], vf[1]), vf], 0.6, F)
    c.via("9V_FUSED", vf)
    r121 = c.pxy("R12", "1")
    T("9V_FUSED", [vf, (-16.5, -3.6), (r121[0] + 0.4, -3.6), (r121[0] + 0.4, r121[1])], 0.6, B)
    T("9V_FUSED", [r121, c.pxy("NT1", "1")], 0.4, B)
    log.append("9V_FUSED: U3 pin 5 -> via (-15.9, -5.2) -> B.Cu 0.6 mm along y -3.6 -> R12 pad 1 -> NT1")
    # TSTAT_OUT
    r122 = c.pxy("R12", "2")
    vt1, vt2 = (-22.4, -8.9), (-14.3, -13.5)
    T("TSTAT_OUT", [r122, (r122[0] - 0.3, -8.3), vt1], 0.6, B)
    T("TSTAT_OUT", [r122, c.pxy("NT2", "1")], 0.4, B)
    c.via("TSTAT_OUT", vt1)
    T("TSTAT_OUT", [vt1, (-20.6, -12.0)], 0.8, I2)
    T("TSTAT_OUT", [(-20.6, -12.0), (-19.8, -13.5), vt2], 1.0, I2)
    c.via("TSTAT_OUT", vt2)
    T("TSTAT_OUT", [vt2, (-13.4, -13.7)], 0.6, F)
    log.append("TSTAT_OUT: R12 pad 2 -> via (-22.4, -8.9) -> In2 0.8/1.0 mm under U3 -> via (-14.3, -13.5) -> J3 pole 1 front pad")
    return log


def stepup_right(c):
    """Run 3b: U2's right-hand small nets below the chip (C4, R6, R1, C5 fixed in placement.py)."""
    T = c.track
    p1, p2, p3 = c.pxy("U2", "1"), c.pxy("U2", "2"), c.pxy("U2", "3")
    c4v, c4g = c.pxy("C4", "1"), c.pxy("C4", "2")
    T("STEPUP_VCC", [(p1[0] + 0.1, p1[1] - 0.15), (p1[0] + 0.1, c4v[1] + 0.3)], 0.2, F)
    T("GND", [(-13.88, 5.2), (-13.88, c4g[1] + 0.3)], 0.3, F)          # C4's ground pad to the thermal pad's foot
    r6e, r6v = c.pxy("R6", "2"), c.pxy("R6", "1")
    T("STEPUP_EN", [(p2[0] + 0.2, p2[1]), (-11.6, p2[1]), (-11.45, p2[1] - 0.15), (-11.45, r6e[1] + 0.2)], 0.15, F)
    r1f, r1s = c.pxy("R1", "1"), c.pxy("R1", "2")
    T("STEPUP_FSW", [(p3[0] + 0.2, p3[1]), (-11.2, p3[1]), (-10.95, p3[1] - 0.25), (-10.95, r1f[1]), (r1f[0] - 0.2, r1f[1])],
      0.15, F)
    c5s, c5b = c.pxy("C5", "2"), c.pxy("C5", "1")
    T("SW_STEPUP", [r1s, (c5s[0], r1s[1])], 0.3, F)
    T("SW_STEPUP", [(c5s[0], c5s[1]), (c5s[0], 5.45)], 0.4, F)          # up into L1's SW pad
    vb = (c5b[0], 1.6)
    T("STEPUP_BOOT", [(-10.95, 8.95), (-10.2, 8.2), (-10.2, 2.2), (vb[0] - 0.6, vb[1]), vb], 0.25, I2)
    c.via("STEPUP_BOOT", vb)
    T("STEPUP_BOOT", [vb, (c5b[0], c5b[1] - 0.2)], 0.25, F)
    vv1, vv2 = (-11.35, 9.95), (r6v[0], 1.95)
    c.via("VBAT_SW", vv1)
    T("VBAT_SW", [vv1, (-11.8, 9.5), (-11.8, 2.4), (vv2[0] + 0.4, vv2[1]), vv2], 0.3, I2)
    c.via("VBAT_SW", vv2)
    T("VBAT_SW", [vv2, (r6v[0], r6v[1] - 0.2)], 0.3, F)
    return ["U2 right: VCC to C4 (ground pad to the thermal pad's foot), EN to R6, FSW to R1, R1 and C5 to L1's SW pad; "
            "BOOT via In2 to C5; VBAT via In2 to R6"]


def stepup_left(c):
    """Run 5: FB, COMP and ILIM straight out of U2's left-hand pins to three vias, the divider, compensation and
    current-limit parts on the underside right below (B.Cu, outside the bare ring), +9V for the divider through a via
    on the +9V bar. Their ground pads sit in the underside ground pour."""
    T = c.track
    p17, p18, p19 = c.pxy("U2", "17"), c.pxy("U2", "18"), c.pxy("U2", "19")
    vfb, vco, vil, v9 = (-16.2, 6.85), (-16.2, 5.95), (-15.9, 4.75), (-17.4, 7.75)
    T("STEPUP_FB", [(p17[0] - 0.15, p17[1]), (-15.85, p17[1]), vfb], 0.2, F)
    T("STEPUP_COMP", [(p18[0] - 0.15, p18[1]), (-15.8, p18[1]), (-15.95, vco[1]), vco], 0.2, F)
    T("STEPUP_ILIM", [(p19[0] - 0.15, p19[1]), vil], 0.2, F)
    for net, v in (("STEPUP_FB", vfb), ("STEPUP_COMP", vco), ("STEPUP_ILIM", vil), ("+9V", v9)):
        c.via(net, v)
    r4, r3f, r39 = c.pxy("R4", "1"), c.pxy("R3", "2"), c.pxy("R3", "1")
    T("STEPUP_FB", [vfb, (vfb[0], r4[1] - 0.15)], 0.2, B)
    T("STEPUP_FB", [vfb, (r3f[0] + 0.2, r3f[1])], 0.2, B)
    T("+9V", [v9, (r39[0] + 0.15, r39[1] + 0.2)], 0.3, B)
    c8, r5c, r5r, c7 = c.pxy("C8", "1"), c.pxy("R5", "1"), c.pxy("R5", "2"), c.pxy("C7", "1")
    T("STEPUP_COMP", [vco, (c8[0] + 0.15, c8[1])], 0.2, B)
    T("STEPUP_COMP", [vco, (-16.55, 5.45), (r5c[0] + 0.1, r5c[1] + 0.1)], 0.2, B)
    T("STEPUP_COMP_RC", [(r5r[0] + 0.06, r5r[1] - 0.2), (c7[0] - 0.02, c7[1] + 0.2)], 0.2, B)
    r2 = c.pxy("R2", "1")
    T("STEPUP_ILIM", [vil, (r2[0], r2[1] + 0.15)], 0.2, B)
    return ["U2 left: FB, COMP, ILIM to vias (-16.2, 6.85), (-16.2, 5.95), (-15.9, 4.75); R3, R4, C8, R5, C7, R2 on the "
            "underside below; +9V for R3 through a via on the bar (-17.4, 7.75)"]
