# JST XHP-1 housing profile hold

Exact catalogue ID: `electronic_connector_jst_xh_2_5_mm_pitch_housing_1_pin_white_jst_xhp_1`.

The locally saved JST XH family drawing (SHA-256 `9426b136902f11900825077535e5c65032b7fbc31ffb59c5e9e1f463bb20fb90`) page 4 shows a distinctive external latch and profile on the single-circuit housing. The existing reference render shows a simplified rectangular body. The source generator `kicad_agents/jst_crimp_3d.py`, `housing_model`, uses the common XH rectangular body and ribs for all position counts, with no single-circuit latch construction. Before creating a new studio publication, inspect the existing STEP from the corresponding drawing views and reconcile the latch geometry; source or construct a sufficiently evidenced display model and document remaining simplifications. Retain the existing reference and provenance in the meantime; continue with other supported parts.

JST's [XH product page](https://www.jst-mfg.com/product/index.php?lang=en&series=277) lists a STEP download specifically for XHP-1; its link points to a manufacturer download flow for `XHP-1.zip`. An in-app browser attempt on 2026-12-02 timed out while initializing, so the file and its terms have not been obtained or assessed. Do not claim the model was captured or use it until the actual local file and applicable terms are verified.

On 2026-12-02, the local Downloads folder contained no filename matching XHP, and the KiCad 10.0 `share/kicad/3dmodels` tree had no XHP housing model by filename. The matching XH connector models are board headers, not this cable housing; unrelated Cree XHP LED files are not candidates.

On 2026-12-03 a fresh in-app browser attempt timed out during `service_info` initialization, before the product page or download terms could be inspected. No new file was captured; the hold remains in effect.
