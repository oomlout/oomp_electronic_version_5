# XH board-header source-data audit

The 16 catalogue IDs matching
`electronic_connector_jst_xh_2_5_mm_pitch_through_hole_{n}_pin_jst_b{n}b_xh_a`,
for n = 2–16 and 20, have the JST XH family PDF URL and source dimensions
matching page 5: width 7.4 + 2.5 × (n − 2) mm and depth 5.75 mm.

The 15 side-entry IDs matching
`electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_{n}_pin_jst_s{n}b_xh_a`,
for n = 2–16, instead have an unrelated LCSC generic PZ254 header URL and
generic 2.54 mm header dimensions. Their generated local `data/datasheet.pdf`
files have the correct JST family drawing SHA-256
`9426b136902f11900825077535e5c65032b7fbc31ffb59c5e9e1f463bb20fb90`.
Individual evidence gaps and model measurements are recorded in the three
`DISPLAY_RENDER_JST_XH_SIDE_*_RESEARCH.md` batch files. Do not use their
source dimension data as a model specification. Correction of the underlying
part data and dependent dimensional drawings requires targeted catalogue work.

The source-folder `datasheet.pdf` is absent for these exact IDs, although the generated page copy exists and the targeted generator reports a skipped file copy:

- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_2_pin_jst_s2b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_3_pin_jst_s3b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_4_pin_jst_s4b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_5_pin_jst_s5b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_6_pin_jst_s6b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_7_pin_jst_s7b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_8_pin_jst_s8b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_9_pin_jst_s9b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_10_pin_jst_s10b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_11_pin_jst_s11b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_12_pin_jst_s12b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_13_pin_jst_s13b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_14_pin_jst_s14b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_15_pin_jst_s15b_xh_a`
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_16_pin_jst_s16b_xh_a`

The six-position generated copy was rechecked against the JST hash above after publication. The generated copies for positions 13–16 also match that hash, while their source-folder PDFs remain absent; their renders may still be in progress. Keep the source-folder distinction explicit until those files and their provenance are restored.
