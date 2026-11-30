# Round r4: the head's light and its USB-C port (design definition)

Status: SKELETON (30 November 2026). Numbers below are the lead's baseline (`R4_head_baseline.md`) until a section
says "decided". Frame: lid frame of `proto/cad/p1/params.py`: r from the axis, z up, mm; angles counter-clockwise
from +x seen from above; +y (90 degrees) is the back with the USB-C port; 270 degrees faces the cook.
Scripts and pictures: `proto/docs/r4/head/light_*` and `port_*`. "(est.)" = estimate; "UNCONFIRMED" = nobody has
confirmed it.

# Part A. The light

## A1. In plain words
(written last)

## A2. Section of the light chamber, the tray M-G06 and the window M-G08
Baseline numbers this section starts from:
- Board top face z 51.9, edge r 37.3. LEDs 0603 on r 36.1, top z 52.7 nominal, 53.0 at most.
- Cap M-G02: top plate z 53.6 to 54.6; wall r 38.5 to 40.0; chamfer 45 degrees x 2.2 from (r 40.0, z 52.4) to
  (r 37.8, z 54.6).
- Light zone (ours): r 33.0 to 38.4, z 51.9 to 53.6, within +-37 degrees of 0, 180, 270; plus the chamfer corner
  r 37.3 to 40.0, z 52.4 to 54.6 in the same arcs.
- Tray floor 0.4 on the board; inner wall at about r 33; windows of the cap about +-35 degrees.

## A3. Materials and processes

## A4. The optics (Monte Carlo)

## A5. Amber and red, the look unlit, light leaks

## A6. Holding, printing, bench test

# Part B. The USB-C port
Baseline numbers: socket J4 shell 8.94 x 3.26, z 47.6 to 50.9, mouth at y 38.0; plug body up to 12.35 x 6.5;
port zone (ours) |x| 9 or less, y 28 to 40, z 44 to 53.6.

## B1. The opening, the chamfer above it, the cover M-G07 and its tether

## B2. The shroud round the socket's shell, and the order of assembly

## B3. Ray-cast: what can be seen through the open port

# Closing sections
## C1. Parts new / changed / deleted
## C2. Parameter block for params_r4_head.py
## C3. Checks the model must pass
## C4. Changed assembly steps
## C5. Firmware rules
## C6. Risks and UNCONFIRMED
## C7. Requests to the other definition (mechanics)
## C8. Questions for the lead
