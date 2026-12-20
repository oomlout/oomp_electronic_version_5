# 2.54 mm straight headers: one and seven positions

These records have selected KiCad vertical, single-row footprints. The
existing catalogue drawing is a comparison family, not the exact manufacturer
drawing, so the following distributor listings are recorded as separate
evidence. Fine mould details and the exact manufacturer's tolerance remain
unverified; any KiCad render is an illustration, not manufacturer CAD.

- `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`: Megastar
  `ZX-PZ2.54-1-1PZZ`. [Manufacturer family page](https://www.zx-precise.com/product/348.html)
  lists the MPN; [JLCPCB](https://jlcpcb.com/partdetail/ZX-PZ2.54-1-1PZZ/C7501259)
  describes one position, black 2.5 mm insulator, 6 mm mating pin, 3 mm
  tail and gold finish. The selected KiCad STEP has a valid root, bounds
  2.54 × 2.54 × 11.54 mm, SHA-256
  `e8c49ca8dadec0cccdda815f693b649b4eecfea22429e8c3bce881ac3ce235b9`.
- `electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`: XUNPU
  `PH2.54-01-07PZD`. [JLCPCB](https://jlcpcb.com/partdetail/XUNPU-PH2_54_0107PZD/C7501585)
  describes 1 × 7 positions and the same nominal body, pin lengths and
  finish. Its selected KiCad STEP has a valid root, bounds 2.54 × 17.78 ×
  11.54 mm, SHA-256
  `e2494ee514c349bfd27fc085f05e73e35a61d73b2303a72b707c562b1f6b7dc6`.

Both STEP models are copyright 2017 kicad StepUp, and have authored colour
regions `0.148,0.145,0.145` and `0.859,0.738,0.496`. Their bounding-box
height is 0.04 mm above the sum of the distributor's nominal dimensions;
the source catalogue width 2.48 mm differs from the model's 2.54 mm. Inspect
the pins, material roles and framing in individual previews before use.
