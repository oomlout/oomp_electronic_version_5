# Short-tail right-angle header model audit

All 40 generic 2.54 mm pitch short-tail right-angle catalogue records were
checked for their carrier lengths and 3 mm board tails. Each matching KiCad
STEP file was individually imported, checked for a valid single root and
measured against a 10.36 × (2.54 × position count) × 5.54 mm envelope.
The black-housing and metal-contact face counts were checked against the
family pattern for each position count. The recorded source model SHA-256
hashes, measured envelopes and material counts are in
`source_file/display_render/right_angle_short_model_audit.json`.

The mechanical reference is [HCTL C3012223](https://www.lcsc.com/product-detail/C3012223.html).
It is a family reference, not a manufacturer identification for the generic
catalogue entries. These illustrations use generic black housings and metal
contacts; the actual manufacturers, finishes and mould markings are unknown.
Each rendered image still requires its own visual inspection. This family is
not interchangeable with the right-angle long-tail version.
