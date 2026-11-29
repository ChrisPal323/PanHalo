# Pictures of P1, release r3 (29 Nov 2026)

Simple shaded pictures (flat shading in a numpy z-buffer, no ray tracing) made by `python3 renders_simple.py` from the current
model. Colours are the true colours of `part_style.py`, the same table that colours the assembly STEP: black nylon, black anodised
aluminium and black acetal dark; clear-anodised aluminium light grey; stainless mid grey; silicones in their listing's colour
(red pan ring, sponge and cord; translucent silicone pale on bright metal and dark grey on black parts); the fan board green and
the head board black (its solder mask is black: `pcb/head_board/DESIGN.md`); the light arcs pale (translucent, hidden under the
cap). Only the glass dome is see-through. In these pictures parts darker than 0.22 are drawn 0.10 lighter so that their shape
shows; they still read black.

The four overall pictures:
- `P1_lid.png`: the whole lid, 3.0 mm glass, from above the cook's side.
- `P1_section.png`: section through the axis (the half y > 0, seen along +y), every part cut.
- `P1_lower_exploded.png`: the lower lid pulled apart along the axis.
- `P1_upper_exploded.png`: the upper lid (drum, fan group, head, the two boards) pulled apart along the axis.

Close-ups (brief 10.14):
- `P1_close_1_head_from_above.png`: the head from above, cook's side: black head cap, 18 light slits with the light arcs under them, four flush black screws, button cap, collar.
- `P1_close_2_usb_side_cover_closed.png`: the head from the USB side at eye level, the TPU cover flush in the rounded opening.
- `P1_close_3_usb_side_cover_open.png`: the USB-C port with the cover open, hanging on its strap; the socket in its black surround.
- `P1_close_4_collar_from_below.png`: the collar and the head's underside from below (the drum top is cut away under z 29 so the collar can be seen): one smooth ring with two lobes, no nut pocket showing.
- `P1_close_5_rim_low_angle.png`: the rim from a low angle: one closed band, the fine V-line between seat ring and top ring, the rounded brim, the red pan silicone.

Make one again: `python3 renders_simple.py lid` (or `section`, `lower`, `upper`, `closeups`, `close_3_usb_open` ...).
Before-and-after close-ups of each correction: `review/after_png/`.
