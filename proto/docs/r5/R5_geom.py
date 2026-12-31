"""R5 design, revision C (after the safety changes and the clean-up of the shapes): every size used by the numbers, the section and the outside view.
Lengths in mm. Frame: r from the axis, z up, z = 0 at the glass top at the edge of its hole.
The pan-rim seat plane of a 10 in pan is z = -73.0 (SEAT). Height above the pan rim = z + 73.0."""
from math import sqrt, pi, cos, sin, tan, radians, asin

SEAT = 73.0
# ---- glass dome (r4 drawing M-D01, unchanged)
RO, TG, R_HOLE, R_EDGE = 172.0, 3.0, 46.0, 140.5
ZC = -sqrt(RO**2 - R_HOLE**2)
def go(r): return ZC + sqrt(RO**2 - r*r)            # glass top
def gu(r): return ZC + sqrt((RO-TG)**2 - r*r)       # glass underside
def arc(f, a, b, n=60): return [(a+(b-a)*i/n, f(a+(b-a)*i/n)) for i in range(n+1)]

# ---- hole gasket (part 3): one cast silicone ring, 40 A, with three hollow spring columns standing on its upper leg
GK_T, GK_RIN, GK_ROUT = 1.5, 44.5, 54.0
N_COL, COL_OD, COL_ID, COL_H = 3, 8.6, 6.4, 9.0     # spring columns at r 49.6, free height above the upper leg
COL_SQ, COL_TRAVEL = 1.8, 0.8                       # squeezed 1.8 at nominal sizes; design travel +-0.8
E_SIL40 = 1.5                                       # MPa, est. for 40 A silicone (+-0.4)

# ---- lower body (part 10)
R_DRUM = 61.5; SKIRT_T = 1.5; Z_FOOT = 0.3
LIP_IN, LIP_OUT = (55.87, 14.20), (61.5, 17.45)      # lower lip of the exhaust, 30 degrees
Z_DECK0, Z_DECK1 = 10.2, 11.7
R_SPIG_I, R_SPIG_O, Z_SPIG_END = 37.1, 39.5, -12.3
N_FEET, D_FOOT, R_FEET = 3, 12.0, 49.6             # three bosses under the deck; each seats one spring column and hides one body screw
R_FLANGE, FLANGE_H = 42.0, 2.0                      # flange at the end of the tube: sealing face for ring 10
SHELF = 2.0                                         # tube wall left under each lug
N_FIN, FIN_T = 3, 1.6                               # centring fins in the ring
N_VANE, VANE_T, VANE_R0, VANE_R1 = 36, 1.2, 52.9, 58.5
R_GRILLE, GRILLE_OPEN, Z_GR0, Z_GR1 = 35.0, 0.60, 9.0, 10.2
R_BELL, R_EYE = 31.0, 26.0

# ---- exhaust
VENT_W = 6.925                                        # square to the flow
VENT_ANG = 30.0
DZ_VENT = VENT_W / cos(radians(VENT_ANG))           # 5.20 on the face
BLANK_HALF, BLANK_R0, BLANK_R1 = 35, 55.9, 57.1            # vent closed over +-35 degrees at the two grip sides, set back behind the slats
UP_IN, UP_OUT = (LIP_IN[0], LIP_IN[1]+DZ_VENT), (LIP_OUT[0], LIP_OUT[1]+DZ_VENT)

# ---- upper body (part 11)
Z_DRUM_TOP = 27.8; ROOF_T = 2.4
R_NECK = 22.0
Z_HEAD_UNDER = 39.0
Z_FLOOR = 40.6
R_HEAD = 47.0; R_BOWL = 45.0
Z_WALL_TOP = 51.6
POCKET = 7.8; PAD = 1.0; PAD_SQ = 0.6; CELL_T_NEW, CELL_T_OLD = 6.2, 6.8
Z_BOARD0 = Z_FLOOR + POCKET; BOARD_T = 1.0; Z_BOARD1 = Z_BOARD0 + BOARD_T
PARTS_ROOM = 3.0; SEAL_WEB = 0.8; CAP_T = 1.4
Z_SEAL0 = Z_BOARD1 + PARTS_ROOM; Z_CAP0 = Z_SEAL0 + SEAL_WEB; Z_TOP = Z_CAP0 + CAP_T
R_CHAMF_TOP = 44.0; R_TOPCAP = 43.6
BUTTON_D, BUTTON_RECESS = 14.0, 0.6
Z_FRAME_FLANGE_TOP = -30.0
SCOOP_EDGE_RISE = 5.0                              # the underside of the head rises by this at left and right (open saddle, no hidden scoop)
SCOOP_ROOF = Z_HEAD_UNDER + SCOOP_EDGE_RISE         # underside of the head at its two raised sides
R_FLOOR_HOLE = 20.0                                 # head floor open to the full bore of the neck

# ---- fan
R_WHEEL, Z_WH0, Z_WH1 = 40.0, 13.6, 24.3
R_MOTOR, Z_MOT0, Z_MOT1 = 13.0, 14.9, 28.3

# ---- cap (part 4)
R_CHIM_I, R_CHIM_O, Z_CHIM_TOP = 34.2, 36.7, 7.5
CAP_FLOOR_T = 2.2
def slot_floor(r): return -13.5 if r <= 42 else -13.5 - (r-42)*4.4/32.0     # top face of the cap = floor of the air slot
R_NOZ = 75.5; NOZ_GAP = 2.0; N_RIB, RIB_T = 12, 1.5
GL_SLOPE = asin(R_NOZ/(RO-TG))
Z_NOZ_LIP = gu(R_NOZ) - NOZ_GAP/cos(GL_SLOPE)
R_SKIRT_I, R_SKIRT_O, Z_SKIRT_END = 70.9, 73.6, -27.0
LUG_N, LUG_W, LUG_H, LUG_PROUD = 3, 10.0, 2.2, 1.6
LUG_ANG = (0, 110, 235)                             # uneven: the cap goes in one way only
TOOTH_PROUD = 2.4; LEDGE = 1.0; EAR = 3.0
FIT_GAP = 0.4                                       # every turning fit between printed parts

# ---- filter cartridge (parts 7, 8)
R_PACK, PACK_H, Z_PACK_TOP = 67.0, 9.7, -21.9
N_PLEAT, PLEAT_PITCH = 22, 6.0
POST_W, POST_T, POST_R = 12.0, 2.0, 32.7            # T-shaped post: flange 12 x 2.0, outer face at r 32.7
POST_RIB_T, POST_RIB_D = 2.0, 4.0
Z_POST_TOP = 2.7
BEAM_W, Z_BEAM_TOP = 4.0, -18.5                           # cross beam on top of the frame

# ---- basket (part 5), mesh (6)
R_BK_O, BK_T, Z_BK_TOP, Z_BK_FLANGE, Z_BK_DISH = 75.2, 1.2, -22.3, -36.0, -44.5
Z_CONE_END, R_DISH = -43.0, 40.0                    # the slotted slope ends at z -43.0; the dish floor is 1.5 deeper
R_CONE_O, R_CONE_I = 50.0, 41.0
N_SLOT, SLOT_W, SLOT_L = 48, 3.0, 9.6

# ---- rim (part 2): four seats, each 1.2 higher than the one inside it; slanted steps 1.2 wide
SEATS = [(120.5, 132.8, -73.0), (134.0, 143.8, -71.8), (145.0, 153.5, -70.6), (154.7, 162.5, -69.4)]
RIM_W = 3.0                                         # assumed width of a pan's rim (est.; test 1 measures it)
PANS_ALL = {'10 in': 254.0, '26 cm': 260.0, '11 in': 279.4, '28 cm': 280.0, '30 cm': 300.0, '12 in': 304.8, '12.5 in': 317.5, '32 cm': 320.0}   # largest diameter over the rim
SEAT_OF = {'10 in': 0, '26 cm': 0, '11 in': 1, '28 cm': 1, '30 cm': 2, '12 in': 2, '12.5 in': 3, '32 cm': 3}
PANS = {k: (PANS_ALL[k]/2-RIM_W, PANS_ALL[k]/2) for k in ('10 in', '11 in', '12 in', '12.5 in')}                                            # contact band of the pan rim
RIM = [(119.0,-74.5),(120.3,-74.5),(120.5,-73.0),(132.8,-73.0),(134.0,-71.8),(143.8,-71.8),(145.0,-70.6),(153.5,-70.6),(154.7,-69.4),(162.5,-69.4),
       (163.4,-68.0),(162.8,-66.2),(152,-65.2),(145,-64.2),(138.6,-60.6),(138.0,-63.1),(140.5,-66.5),(138.7,-69.2),(136.0,-65.4),(134.3,-66.4),(134.8,-70.4),(119.0,-70.7)]

# ---- revision C: basket stop, etched mesh, tool slot, USB cover
A_HOOK = (90, 210, 320)                             # basket hooks for the mesh disc, uneven: one way only
R_MESH, Z_MESH0, MESH_T, R_MESH_HOLES = 71.1, -35.0, 0.25, 49.0
A_TOOL = 75                                         # slot for the opening tool, with a wall between it and the battery
FLAP_W, FLAP_T, Z_FLAP0, R_FLAP = 17.0, 1.0, 45.6, 46.2   # USB cover, one piece with the glow seal
