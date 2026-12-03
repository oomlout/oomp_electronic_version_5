# SHR-04V-S render framing correction

For `electronic_connector_jst_sh_1_mm_pitch_housing_4_pin_white_without_protrusions_jst_shr_04v_s`,
the previous 768 px, 32-sample catalogue image clipped the housing. The new
1400 px, 256-sample image was individually inspected: all four openings and
the full housing are visible. It uses the existing drawing-based STEP model,
without geometry changes, and the existing studio with the camera field of
view widened from 26 to 33 degrees by
`kicad_agents/display_render_shr04_reframe.py`. The renderer manifest and
hash checks were retained in `tmp/display_render/shr04_reframe_final.json`;
the prior render and source provenance were copied to scratch before update.

Both source and catalogue copies of `model_3d_render.png` and
`model_3d_source.yaml` were updated. The model SHA-256 remains
`f47e9652c659173fc560112cc2e0fd9c582b1d9b4d63221f510f53fabab49c7f`;
the new image SHA-256 is
`e7218cd819adff0bea61bee6eafd3fa4e2c0874b75072ec8755137ec656b0b8f`.
This is still simplified reference geometry: cavity taper and retention
details remain illustrative, as stated in the original provenance.
