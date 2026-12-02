# Hand-over: package "drum" (printed test version)

Module: `proto/cad/p1/fdm/pkg_drum.py` (`python3 fdm/pkg_drum.py [--only M-XXX] [--fast]`). Report: `fdm/out/drum_report.txt`
(printcheck and slicecheck rows of `run_package`, then my own check rows "D-..." appended by the same run).

## Lower drum M-FW01: print position chosen on paper before modelling

| | Right way up (skirt edge on the bed) | Upside down (seam lip on the bed) |
|---|---|---|
| On the bed | skirt foot ring r 60.5-61.5, 2.0 wide, flat | only the seam lip's R0.3 edge at r 61.5 (a knife edge), the stubs 1.2 above the bed |
| Feet tops (twist-lock seat) | top faces: clean | face DOWN: would lie on a support: not allowed |
| What hangs | deck underside r 38.6-56.6, land, guard recess, lower bellmouth, bosses, pockets, catches, ring beam, rails, stop blocks, feet and shelves | the whole deck top r 38-60 (the fan chamber floor), the bellmouth, the inside of the seam lip, the feet's seats |
| Designed support | one web inside the skirt, standing on the bed, 2 to 11 mm tall, pulled out downward | a web inside the chamber up to the deck top, 7 mm, plus webs on the feet seats |
| Seen faces | outside wall and seam lip upright or top: as printed | the seam face on the bed |

Choice: **right way up**. The feet tops stay top faces (the seat), the seen outside is upright wall, and every face that hangs is
under the deck inside the skirt, where one support web can stand on the bed and come out downward in one piece.
