# JST SH top-entry 2- and 3-position header research

JST family drawing locally stored in both generated part folders has SHA-256 `ea3071ca5ee5a6069eba534fa39a10f34c9fb742ee42135a69ab4156bfa0f5de`. Page 3 visually reviewed: exact BM02B-SRSS-TB and BM03B-SRSS-TB are top-entry SMT headers, 1 mm pitch, B widths 4 and 5 mm, 2.9 mm depth and 4.25 mm height above board. Contact and reinforcement are tin-plated copper alloy; housing is heat-resistant PA, natural ivory. Page 4 decodes the S colour code as natural ivory.

- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_2_pin_jst_bm02b_srss_tb`: footprint selects KiCad `JST_SH_BM02B-SRSS-TB_1x02-1MP_P1.00mm_Vertical.step`; local drawing exists. STEP geometry, bounds, surface colours and pin-one orientation still need examination. No preview or final has been produced.
- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_3_pin_jst_bm03b_srss_tb`: footprint selects KiCad `JST_SH_BM03B-SRSS-TB_1x03-1MP_P1.00mm_Vertical.step`; local drawing exists. STEP geometry, bounds, surface colours and pin-one orientation still need examination. No preview or final has been produced.

The generated drawing copies exist; verify the source-folder `file_copy` paths independently before publication.

## STEP import checks

Both KiCad STEP files import as one valid root. The two-position model SHA-256 is `df87a44803f392435a972f8b8837b8c2700842cc58412c1a4338fcdcf449fc3d`, overall bounds 4.0 × 3.6 × 4.32 mm. The three-position model SHA-256 is `fb9acc1441135cea709e362ab41c9b1c98580796ed4aa6ca7752c42638c31f78`, overall bounds 5.0 × 3.6 × 4.32 mm. Both have ivory face colour `0.895,0.891,0.813` and metal face colour `0.824,0.820,0.781`. Width matches the JST drawing; the 3.6 mm overall depth includes the 0.7 mm projecting foot and 2.9 mm body. Their 4.32 mm overall heights need a face-level check against the 4.25 mm drawing and 0.05 mm stand-off. Pin-one orientation and contact locations remain to be reviewed before staging.

- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_2_pin_jst_bm02b_srss_tb`: source-folder datasheet is missing; a hash-verified generated copy exists.

- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_3_pin_jst_bm03b_srss_tb`: source-folder datasheet is missing; a hash-verified generated copy exists.

Face-colour bounds: ivory housing z = 0.07–4.32 mm (4.25 mm tall), y = -1.1–1.8 mm (2.9 mm deep); metal z = 0–3.07 mm, y = -1.8–1.8 mm. The drawing gives 4.25 mm body height and 0.05 mm standoff, so the model differs by 0.02 mm in standoff. Housing width is 4/5 mm. Contact and pin-one orientation still need visual preview.
