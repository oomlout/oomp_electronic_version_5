# JST XH S2B-XH-A side-entry datum cross-check

Visually rechecked page 5 of the local JST XH family drawing (SHA-256 `9426b136902f11900825077535e5c65032b7fbc31ffb59c5e9e1f463bb20fb90`). The side-entry table distinguishes S2B-XH-A, C = 9.2 mm, from S2B-XH-A-1, C = 7.6 mm. The drawing depicts C between the front of the housing and the tail centreline.

The installed KiCad S2B-XH-A STEP (SHA-256 `edea89a94a06f4946b1dd906a0b601bef35ec7574aa9d0e441724a7919890214`) was inspected by face bounds. Its two PCB-tail end faces at Z = -3.4 mm have X centres 0 and 2.5 mm and both have Y centre 0; the housing-coloured face bounds extend to Y = -9.2 mm at the opposite end. This supports a 9.2 mm housing-front-to-tail-centre datum, rather than interpreting the full 11.5 mm model depth as C. The two tips and 2.5 mm spacing also agree with the circuit count and pitch.

This cross-check is for `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_2_pin_jst_s2b_xh_a` only. The KiCad model is an illustrative candidate, not manufacturer CAD; fine moulded features and exact material colours remain illustrative. The record's external datasheet URL and dimensions still refer to a generic 2.54 mm header, as recorded in `DISPLAY_RENDER_JST_XH_BOARD_SOURCE_AUDIT.md`; this does not repair that catalogue discrepancy. Other circuit counts require their own checks; positions 3-6 are documented below.

## Independent checks: S3B through S6B

The corresponding un-suffixed S3B, S4B, S5B and S6B KiCad models were each checked against the same page-5 drawing and their own pinned STEP hashes. For each, the housing-coloured front reaches Y = -9.2 mm and the PCB-tail end-face centres lie on Y = 0, at 2.5 mm X intervals. The number of distinct tail tips matches the circuit count. This supports the same C datum for each candidate; the generic KiCad model and finish remain illustrative. The incorrect external URL and generic dimensions remain unresolved for each exact record.

- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_3_pin_jst_s3b_xh_a`: 3 tail centres, STEP SHA-256 `50ea9ab6db05247b101b387270e871b96953e49fc6e1bd4f2a6c0fc3e9e49711`.
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_4_pin_jst_s4b_xh_a`: 4 tail centres, STEP SHA-256 `5a64a9bcf2a4e71d73522b5213a8af062113d5a0e626da3360749df87814ca36`.
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_5_pin_jst_s5b_xh_a`: 5 tail centres, STEP SHA-256 `8b9a61f825afc0bf58bcd662f74b34421e4b6332bc9d189e1c1a05b740aaef99`.
- `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_6_pin_jst_s6b_xh_a`: 6 tail centres, STEP SHA-256 `241db9819c8db1e605d53a4ed525e7f98e7ac91fe8d01f6e96f2ff1febd3be56`.
