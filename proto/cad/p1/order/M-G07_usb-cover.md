# M-G07 usb-cover: order sheet

USB-C cover: a soft plug for the port, flush with the head's side, tethered by a strap to a flange behind the cap's wall.

| | |
|---|---|
| Revision | **r4** (release of 1 Dec 2026, changed: tongue and anchor flange, strap 0.6 bent to the cap's radius) |
| Service | PCBWay 3D printing |
| Process | FDM (or print at home, below) |
| Material | TPU (95A HF grade), flexible |
| Colour | black |
| Finish | as printed |
| Quantity | 3 (1 used, 2 spare) |
| Files to upload | `proto/cad/p1/out/step/P1_M-G07_usb-cover_r4.step` |
| How these words were confirmed | PCBWay's page words (MJF, HP-PA-12, FDM, TPU) read in search results, pages not opened; the order form not seen: UNCONFIRMED (proto/research/R14_pcbway.md). A dyed black for MJF was NOT seen on PCBWay's pages (only 'dark black (spray paint)'): `proto/order/ORDER_GUIDE.md` section 2 says what to do. |

## Remarks to paste (into PCBWay's notes field; addressed to PCBWay)

> FDM TPU 95A, black. Print as the file lies (closed shape, the face that shows outward on the side away from the bed); no supports. Strap 0.6, flange 0.45 ON PURPOSE: please do not thicken them.

## On arrival (by eye and ruler only; trying parts together by hand is allowed)

- Look: stopper, tongue, strap and flange in one piece; the small scallop at the stopper's top edge.
- Try: pushed into the head's USB-C opening with a thumb it goes in flush and stays; a fingernail in the scallop pulls it out; it hangs below the port on its strap and a USB-C cable goes into the socket.

## Or print it at home (FDM)

- File: `proto/cad/p1/out/step/P1_M-G07_usb-cover_r4.step` (the closed shape).
- Material: TPU 95A (or 85A-95A), black. A direct-drive extruder is best; a Bowden printer prints 95A slowly.
- Orientation: lying on its flange's flat back; no supports.
- Settings (est.): layer 0.15 mm; 3 walls; 100 % infill; nozzle 225-235 C, bed 50 C; 15-20 mm/s; retraction off or 0.5 mm; cooling 50 %.
- Fit: the stopper fills the opening by its own grip. If it falls out, print it at 101 % in x and y; if it will not go in, at 99 %.
- Fitting: before the head cap goes on, hold the cap upside down, lay the flange in its recess inside the wall under the USB-C opening and lead the stopper out through the opening; then put the cap on. Push the stopper in last.

Source: drawing (machined and sheet parts) and STEP above; `proto/cad/p1/PART_LIST.md`; brief 10.12 (simplified design), 10.14 (appearance) and 10.15 to 10.45 (round r4); `proto/docs/r4/RELEASE_r4.md`. Sheet written by `proto/cad/p1/order.py` (release r4, 1 Dec 2026; supplier PCBWay on the founder's instruction of 1 Dec 2026, brief 10.50: the supplier changed, the design did not; `proto/research/R14_pcbway.md`).
