# JST XH vertical board headers: initial research

The local JST XH family PDF, generated copy SHA-256
`9426b136902f11900825077535e5c65032b7fbc31ffb59c5e9e1f463bb20fb90`,
was inspected on pages 2 and 5. Page 5 lists the exact B2B-XH-A through
B6B-XH-A top-entry, without-boss models: 2.5 mm pitch; overall housing
widths 7.4, 9.9, 12.4, 14.9 and 17.4 mm respectively; 5.75 mm housing
depth; 7 mm housing height; 0.64 mm square contacts. The housing is natural
white PA 66; the brass posts are copper-undercoated and tin-plated. The
side-entry S-series and boss-equipped AM series are different products.

The catalogue's pre-existing family model audit identifies the B2B-XH-A
selected KiCad STEP as `Connector_JST.3dshapes/JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical.step`,
SHA-256 `7287616fdad677e9b54cf5494f17efc4b3fb77be002659d73e215772393f20c6`,
with overall bounds 7.40 × 5.75 × 10.40 mm including leads. The measured
overall height is consistent with 7 mm housing plus 3.4 mm leads, but this
does not establish all exterior details or the contact colour assignments.

The five selected STEP files have valid geometry and two authored face-colour
regions, `0.894,0.890,0.812` and `0.824,0.820,0.780`. Their measured bounds
are respectively 7.4, 9.9, 12.4, 14.9 and 17.4 mm wide, all 5.75 mm deep
and 10.4 mm high including leads. The file hashes for 2–6 positions are:

1. `7287616fdad677e9b54cf5494f17efc4b3fb77be002659d73e215772393f20c6`
2. `8800a66e739fc222ec36495d2d05fd0f79ba9423c3587c7169630591d024f36f`
3. `7eb17ded8ec4a3216753a234254e22a2d8e07826f0816045bfb803a19cac75ea`
4. `8af7ded5ecaefc019081b2092b15a5a7a5b727e110fed3328bc806903f5d1a63`
5. `5a74ac21b099c174928a7afd6783a9e1d26e23a1f2418d4cb4856ad6430e9c2a`

For each exact catalogue ID below, inspect the individual catalogue page,
assign and visually verify material roles and contact count, and review an
image preview against the manufacturer drawing before publishing. The
colour-region inspection alone does not prove which material each region
represents. Do not treat this research as a completed render.

- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_2_pin_jst_b2b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_3_pin_jst_b3b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_4_pin_jst_b4b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_5_pin_jst_b5b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_6_pin_jst_b6b_xh_a`
