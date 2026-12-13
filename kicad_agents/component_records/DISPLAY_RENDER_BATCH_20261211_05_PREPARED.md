# Generic SMD LED family: next pilot batch (preparation only)

After batch 04 is complete and the 0603 clear pilot is published and reviewed, prepare separate source-checked masters for `electronic_led_0201_clear`, `electronic_led_0201_tint`, `electronic_led_0402_clear`, `electronic_led_0402_tint`, and `electronic_led_0603_tint`. These five have not been staged or rendered. They cover the first two package sizes and the remaining 0603 lens treatment. Their lens materials and underside cathode bars are illustrative.

For each master, inspect a preview, confirm its footprint cathode side and the underside bar, and review the full studio and mat images before publishing. Deliver batches within the five-part limit. Reuse a published master only after `display_render_generic_smd_bar_reuse.py` passes an end-to-end test and its checks confirm identical geometry and lens inputs. Existing renders are preserved. Other colours identify light output, not the unpowered lens hue.

The separate `electronic_led_0603_white_clear` reuse pilot passed end to end: guarded staging, source and target validation, independent manifests, reviewed 0603 clear mat reuse, publication, primary-asset verification and ledger update. Proceed with the five new masters listed above.

Five masters staged; low-resolution preview sessions: 0201 clear 88482, 0201 tint 52215, 0402 clear 52063, 0402 tint 86431, 0603 tint 48796. Inspect before full renders.

Preview images reviewed for all five. Orthographic underside QA confirmed green cathode bars at the negative-X pad-1 end on 0201 and 0402; 0603 had already passed. Full studio sessions started: 0201 clear 27457, 0201 tint 44036, 0402 clear 75312, 0402 tint 9121, 0603 tint 78490. Review full studios and mats before publication.

White tinted variants require separate treatment: the saved stock-ranked white examples have yellow encapsulant. Do not reuse a neutral-grey tinted master for those parts; prepare source-evidenced yellow treatment separately after this batch, without altering a completed existing render. The colour-emission-only reuse path remains appropriate for variants whose actual unpowered tint is unspecified.

The saved research also lists a green-lens 0603 example C7371905. Keep `electronic_led_0603_green_tint` out of neutral-grey reuse and consider its green treatment separately; the listing has not established a stock-leading matching tinted example or a drawing-reviewed polarity, so do not claim either.

Evidence-specific follow-up recipes have been prepared without staging: `display_render_generic_smd_white_tint.py` uses an illustrative yellow tint for the five documented yellow-encapsulant examples; `display_render_generic_smd_green_tint.py` uses illustrative green for the saved 0603 green-lens candidate. The page generator links each appropriate LCSC listing and distinguishes candidate from stock-ranked example. Do not claim exact manufacturer construction. Existing inductor/capacitor reuse regressions still pass.

All five full studio renders completed successfully, were visually reviewed, and were validated and installed. Mat sessions: 0201 clear 48138, 0201 tint 61370, 0402 clear 37962, 0402 tint 80101, 0603 tint 17709. Review mats, publish individually, then verify pages and ledger using `tmp/display_render/terra_backfill/verify_smd_masters.py`.

Batch 05 is complete: all five full studio and mat views reviewed, pages published, primary mat images and provenance verified, and ledger entries marked delivered. Matched neutral-tint emission variants may now use the guarded reuse path, excluding evidence-specific white tint and 0603 green tint.
