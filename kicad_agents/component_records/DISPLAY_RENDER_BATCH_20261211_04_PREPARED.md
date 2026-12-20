# Generic radial LED tinted variants: preparation only

Prepared source-checked recipes for `electronic_led_3_mm_tint`, `electronic_led_3_mm_white_tint`, `electronic_led_5_mm_tint`, and `electronic_led_5_mm_white_tint`. The family package geometry, cathode flat and shorter lead follow the established 3 mm and 5 mm examples. Where tint hue is unspecified the neutral grey appearance is illustrative, not a claimed manufacturer colour.

Batch 03 is complete. These four adapters are staged and remain undelivered. Low-resolution previews are running for the 3 mm tint (session 76777) and 5 mm tint (session 76998). Review both before final studio and side-lying mat rendering, publication, and ledger updates. Preserve existing renders.

The fifth slot is the generic `electronic_led_0603_clear` SMD cathode-bar pilot, staged with `display_render_generic_smd_bar.py`; preview session 92351. Its geometry, material and underside marker require visual review and mat review before publication or reuse. The pilot is an unbranded illustration, with pin 1 cathode identified by an illustrative green bar. Its source permits unspecified emission colour; do not infer it from the lens.

The two tinted radial previews and the SMD preview were visually reviewed. An orthographic mesh inspection confirmed the green underside bar at the negative-X cathode end of the 0603 model (`tmp/display_render/terra_backfill/0603_clear_underside_qa.png`). Full studio sessions: 3 mm tint 21332, 3 mm white tint 61381, 5 mm tint 46203, 5 mm white tint 49394, and 0603 clear pilot 1225. Review full images and side-lying mats (SMD uses normal placement), publish and verify before ledger updates.

`display_render_generic_smd_bar_reuse.py` prepares matching generic variants from a completed reviewed pilot with source-hash and visual-recipe checks, including mat provenance. Its catalogue validation was extended for these exact generic size/lens identities. End-to-end reuse remains untested until the pilot is delivered; do not use for a different size or lens treatment.

Reuse checks: red and blue 0603 tinted recipes compare equal after removing identity/evidence, whereas different size or lens recipes do not. The 0603 preview's recorded fingerprint reproduces from current inputs and its recorded cathode material is green. Existing inductor and capacitor reuse regression tests passed (2 tests). Full-size pilot and mat review remain required before reuse.

All five batch 04 studio renders have finished and were visually reviewed. Four radial studios and the 0603 pilot were validated and installed. Mat sessions are running: 3 mm tint 40601, 3 mm white tint 52479, 5 mm tint 92441, 5 mm white tint 87929, 0603 clear 13225. Review mats before publishing and updating the ledger.

Batch 04 complete: all five studio and mat images reviewed, pages published, mat primary assets and provenance verified, and ledger entries marked delivered. The 0603 master is ready for the first guarded reuse test.
