# JST PH SMT vertical headers, 2–6 positions

The following exact catalogue IDs have the manufacturer family drawing in their generated `data/datasheet.pdf`, SHA-256 `447624f4f2f7d37c58c1eaa7ee314ad757fe7aff48f6186491ef6f69fbc00b96`. Page 4 lists B2B-PH-SM4-TB through B6B-PH-SM4-TB as 2 mm pitch top-entry surface-mount headers with natural ivory heat-resistant PA, tin-plated copper-alloy posts and reinforcement. Page 4 gives nominal B dimensions 7.95, 9.95, 11.95, 13.95 and 15.95 mm. Each source record has its own selected KiCad footprint.

The local KiCad `Connector_JST.3dshapes` directory contains the PH through-hole B and S variants but no file with `SM4` in its name. An exact manufacturer or other reviewed 3D model has not yet been established for the five IDs below. Search the manufacturer and installed libraries, and compare any candidate to the SMT drawing, including the surface-mount terminals and reinforcement. A drawing-based procedural model may be needed. Inspect contact spacing, retention features and the underside before rendering. No model or render is staged for these records yet.

- `electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_2_pin_jst_b2b_ph_sm4_tb`
- `electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_3_pin_jst_b3b_ph_sm4_tb`
- `electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_4_pin_jst_b4b_ph_sm4_tb`
- `electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_5_pin_jst_b5b_ph_sm4_tb`
- `electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_6_pin_jst_b6b_ph_sm4_tb`

JST's manufacturer product listing `https://www.jst-mfg.com/product/index.php?lang=2&series=153` has rows for these five MPNs with a STEP download column. The two-position STEP link targets `https://www.jst-mfg.com/product/index.php?doc=2&filename=B2B-PH-SM4-TB.zip&series=153&type=10`; the web text view returned the product page and the in-app browser initialization timed out. No manufacturer STEP has been captured or inspected. The listing is a lead to pursue with a working browser, and the exact model's reuse terms should be reviewed before publishing a render derived from it.

A first procedural display candidate is implemented in `kicad_agents/display_model_jst_ph_sm4_top.py`. It uses the drawing's 7.95 mm overall length for B2B, 5 mm body depth, 6.6 mm height and 2 mm pitch. A 2 mm nominal solder-foot projection produces a 7 mm overall depth. The selected KiCad footprint places signal-pad centres at x = -1 and +1 mm and reinforcement centres at x = -3.4 and +3.4 mm. The procedural model uses those x coordinates. Cavity, wall thickness, terminal bends and anchor shape are illustrative and require visual comparison. It has not yet been previewed or published.
