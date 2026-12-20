# JST XHP-1 single-circuit display-model review

Exact ID: `electronic_connector_jst_xh_2_5_mm_pitch_housing_1_pin_white_jst_xhp_1`.
The local JST XH family drawing in `parts_source/<id>/datasheet.pdf` has
SHA-256 `9426b136902f11900825077535e5c65032b7fbc31ffb59c5e9e1f463bb20fb90`.
Page 4 separately illustrates the one-circuit XHP-1, with a 4.8 mm dimension B,
a 5.7 mm section depth, a 7.5 mm housing length plus a 0.25 mm projection,
one contact cavity and a central external latch. JST specifies natural-white
PA 6. These nominal dimensions are not evidence of the latch's detailed width,
wall thickness, internal shape or exact colour under studio lighting.

The earlier OOMP reference STEP has the correct outer envelope but its common
multi-position generator did not reproduce the distinct single-circuit latch.
`display_model_jst_xhp1.py` is a separate procedural reconstruction of the
drawing's silhouette, not a downloaded JST model. It represents the latch,
one square cavity and a smaller retention recess; their fine shapes and depths,
the parting lines and tapered surfaces are illustrative. It is intended only for
display. Preserve the earlier STEP, reference image and provenance as historical
references; do not silently replace them or imply they contain the new latch.

Review the scratch image against the drawing's side and end views, then use a
pinned per-part recipe and adapter. Inspect the full render and exact generated
page, archive the old image and YAML provenance, and identify the model's
simplifications in the page before considering this part complete. See
`DISPLAY_RENDER_JST_XHP_1_PROFILE_HOLD.md` for the original hold and the
unsuccessful manufacturer STEP retrieval attempts.
