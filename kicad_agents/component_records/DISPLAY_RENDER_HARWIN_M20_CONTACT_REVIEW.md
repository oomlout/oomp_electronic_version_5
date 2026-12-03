# Harwin M20 loose crimp contacts

Inspected the existing tin image and both catalogue records against the
local Harwin M20-11800XX drawing, SHA-256
`979e855cdbbca9692c5eaff306cb775658cefeb24303ba21f640e210f1021ca9`.
The drawing specifies brass, 22–30 AWG, and nominal dimensions 11.7 × 2.3 ×
2.6 mm. Its finish code 42 is **gold plus 100% tin**, whereas code 46 is
**100% tin over nickel**. Both records use the same verified drawing copy.

- `electronic_connector_header_2_54_mm_pitch_crimp_1_pin_socket_22_to_30_awg_tin_harwin_m20_1180046`:
  Existing 96-sample studio image is framed and tin-coloured. The provenance
  identifies a drawing-based reference model and correctly discloses that
  its stamped profile, wings and socket are simplified and spring and latch
  geometry omitted. The image and provenance are linked from the README.
- `electronic_connector_header_2_54_mm_pitch_crimp_1_pin_socket_22_to_30_awg_gold_harwin_m20_1180042`:
  A 1400-pixel, 256-sample display render is installed using the existing
  tin variant’s drawing-based reference geometry. The drawing shows the same
  basic family profile but identifies a combined gold-and-tin finish. The extent
  of each plating region is not established by this drawing; do not assume
  the entire contact is gold or silently reuse the tin appearance. Harwin's
  [M20-1180042 product page](https://www.harwin.com/products/M20-1180042)
  confirms gold on the contact surface and 100% tin over nickel on the
  termination. This establishes the two material roles, although their exact
  boundary and coverage on outer surfaces remain unverified. The installed
  render uses an illustrative material split; its provenance retains the
  reference model’s simplified geometry limitations. No new CAD file was
  created.
