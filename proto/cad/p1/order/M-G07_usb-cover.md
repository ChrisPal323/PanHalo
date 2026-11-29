# M-G07 usb-cover: order sheet

USB-C cover: a soft plug for the port, flush with the head's side, with a strap and a toggle bar that keep it tethered inside the head.

| | |
|---|---|
| Revision | **r3** (release of 29 Nov 2026: tethered TPU cover of the USB-C port (new)) |
| Service | JLC3DP (3D printing) |
| Process | FDM TPU 95A (or print at home, below) |
| Material | TPU 95A flexible filament |
| Colour | black |
| Finish | as printed |
| Quantity | 3 (1 used, 2 spare) |
| Files to upload | `proto/cad/p1/out/step/P1_M-G07_usb-cover_r3.step` |

## Remarks to paste

> FDM TPU 95A, black. Print flat as the file lies: stopper, strap and bar all on the bed, the face that shows outward on top; no supports. The strap is 0.45 thick ON PURPOSE (it lies under a USB-C plug in the opening): please print it as two or three layers, do not thicken it. Stopper 1.95, toggle bar 1.2.

## On arrival (by eye and ruler only; trying parts together by hand is allowed)

- Look: stopper, strap and bar in one piece; the small scallop at the stopper's lower edge.
- Try: push the stopper into the head's USB-C opening with a thumb: it goes in flush and stays; a fingernail in the scallop pulls it out; it hangs below the port on its strap, and a USB-C cable goes into the socket.

## Or print it at home (FDM)

- File: `proto/cad/p1/out/step/P1_M-G07_usb-cover_r3.step` (lying flat as it prints: the face that shows outward on top).
- Material: TPU 95A (or 85A-95A), black. A direct-drive extruder is best; a Bowden printer prints 95A slowly.
- Orientation: as the file lies: stopper, strap and bar all flat on the bed, the face that shows outward on top. No supports.
- Settings (est.): layer 0.15 mm (the 0.45 strap is three layers); 3 walls; 100 % infill; nozzle 225-235 C, bed 50 C; 15-20 mm/s; retraction off or 0.5 mm; cooling 50 %.
- Fit: the stopper is drawn 0.1 larger a side than the opening so that it stays shut by its own grip. If it falls out, print it at 101 % in the bed's two directions (x and y, not the height); if it will not go in, at 99 %.
- Fitting: before the head cap goes on, hold the cap upside down, lay the toggle bar inside it against the wall under the USB-C opening and lead the strap and stopper out through the opening; then put the cap on (assembly step 34). Push the stopper in last.

Source: drawing and STEP above; PART_LIST.md; brief 10.12 (simplified design); brief 10.14 (appearance).
