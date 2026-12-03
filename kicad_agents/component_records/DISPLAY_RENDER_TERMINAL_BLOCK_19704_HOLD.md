# Exact-ID render evidence hold: 4UCON 19704

Checked 2026-12-03. Do not use a generic 3.5 mm footprint or model as proof
of the exact shape of
`electronic_connector_terminal_block_3_5_mm_pitch_through_hole_10_pin_green_4ucon_technology_19704`.

- Its source record identifies 4UCON 19704, ten through-hole positions and
  3.5 mm pitch, but its `dimensions_mm` of 10 × 5 mm conflicts with the
  separate `package_drawing.body` of 34.9 × 7.4 mm. The latter is described
  in the record as following a three-position exemplar, not as a verified
  exact 19704 drawing. The height, wire-entry and screw profiles are not
  established by these fields.
- The assigned KiCad footprint is
  `TerminalBlock_4Ucon:TerminalBlock_4Ucon_1x10_P3.50mm_Vertical`. Its
  [KiCad footprint description](https://gitlab.com/kicad/libraries/kicad-footprints/-/blob/e4191d1fd7b9522beb2980b83ae3c0c2fe41a9e1/TerminalBlock_4Ucon.pretty/TerminalBlock_4Ucon_1x10_P3.50mm_Vertical.kicad_mod)
  identifies **4UCON 10701**, not 19704, and describes a 36 × 8.3 mm body.
  This is a comparison footprint, not verification of 19704 geometry. The
  coverage snapshot reports that its referenced STEP was not installed.
- No exact local PDF was present at the time of the coverage snapshot and a
  search did not establish an authoritative 19704 drawing. Search results
  alone do not prove that no drawing or model exists.

Obtain and inspect an authoritative drawing or manufacturer model for 19704,
including height, cable-entry direction and terminals, then compare its exact
dimensions and finish to any candidate STEP. Preserve the mismatch in the
record until resolved. Do not publish a 10701 or guessed three-position-style
model under the 19704 identity. Continue with another supported part.
