# JST XH side-entry board headers: positions 2–6

JST XH PDF page 5 (SHA-256
`9426b136902f11900825077535e5c65032b7fbc31ffb59c5e9e1f463bb20fb90`)
lists side-entry S2B-XH-A through S6B-XH-A at 2.5 mm pitch, widths 7.4,
9.9, 12.4, 14.9 and 17.4 mm, and C = 9.2 mm. The S...-1 variants have
C = 7.6 mm and are different products. The housing is natural white PA 66;
the brass posts are copper-undercoated and tin-plated.

The selected KiCad STEP candidates have valid roots, corresponding widths,
and overall bounds 11.5 mm deep and 9.5 mm high, including leads. The
relationship between the model's full bounds and the drawing's C dimension
must be checked using individual geometry; do not equate these measurements
without examining their datum and terminal extents. Each model has colour
regions `0.894,0.890,0.812` and `0.824,0.820,0.780`. Shape, material roles,
contact counts, view orientation and catalogue pages remain to be checked.

The S2B model's housing-coloured faces run from Y = -9.2 to +2.3 mm;
its contact-coloured faces run from Y = -8.7 to +0.32 mm and Z = -3.4 to
+4.07 mm. Thus the 11.5 mm total housing extent includes 2.3 mm on the
opposite side of the Y = 0 datum, while 9.2 mm lies on the other side.
This is consistent with, but does not independently establish, the drawing's
C measurement: visually check the datum and profile before final acceptance.

Evidence gap affecting every exact ID listed below: the generated local
`data/datasheet.pdf` has the JST family hash above, but the source record's
`datasheet_url` and dimension-reference notes point to an LCSC PZ254 generic
pin-header document, and its `dimensions_mm` values describe a 2.54 mm
generic header rather than these JST housings. Treat the verified local JST
family drawing as the render evidence; do not use those source dimensions or
claim that its external URL describes the JST part. Correcting the broader
catalogue dimension data needs a separate targeted review and regeneration.

- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_2_pin_jst_s2b_xh_a`: `edea89a94a06f4946b1dd906a0b601bef35ec7574aa9d0e441724a7919890214`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_3_pin_jst_s3b_xh_a`: `50ea9ab6db05247b101b387270e871b96953e49fc6e1bd4f2a6c0fc3e9e49711`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_4_pin_jst_s4b_xh_a`: `5a64a9bcf2a4e71d73522b5213a8af062113d5a0e626da3360749df87814ca36`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_5_pin_jst_s5b_xh_a`: `8b9a61f825afc0bf58bcd662f74b34421e4b6332bc9d189e1c1a05b740aaef99`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_6_pin_jst_s6b_xh_a`: `241db9819c8db1e605d53a4ed525e7f98e7ac91fe8d01f6e96f2ff1febd3be56`
