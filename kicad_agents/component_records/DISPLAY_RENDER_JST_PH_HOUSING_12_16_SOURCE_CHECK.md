# JST PH housing 12–16 source checks

On 2026-12-03 each exact record, model provenance, nominal dimensions and generated local JST PH drawing were checked. Every generated drawing matches SHA-256 `447624f4f2f7d37c58c1eaa7ee314ad757fe7aff48f6186491ef6f69fbc00b96`. The [JST family drawing](https://www.jst.com/wp-content/uploads/2025/06/ePH.pdf#page=3) identifies natural-white PA and housing widths. Existing OOMP models are drawing-based and simplify cavity, taper and retention geometry. Earlier images were reviewed in `DISPLAY_RENDER_JST_PHR_12_16_REVIEW.md` and must be preserved with their provenance. Each STEP was checked as one valid solid with bounds matching its source-axis dimensions; this does not establish exact latch or cavity geometry. Previews and finals still need individual inspection.

- `electronic_connector_jst_ph_2_mm_pitch_housing_12_pin_white_jst_phr_12`: STEP `5d44104ea79a66632b114816658dc987c00be5d5b9d3d497c18d3a43f120c92c`; source PDF absent.
- `electronic_connector_jst_ph_2_mm_pitch_housing_13_pin_white_jst_phr_13`: STEP `afa44679dfcb428256ff8103a13fd9d63fa055191cb9ea434a3d7a886642b0e2`; source PDF absent.
- `electronic_connector_jst_ph_2_mm_pitch_housing_14_pin_white_jst_phr_14`: STEP `0f387e00bab1d98c57c9a68b5afc0809280082eedd757db5a7377fa29a6c4f75`; source PDF absent.
- `electronic_connector_jst_ph_2_mm_pitch_housing_15_pin_white_jst_phr_15`: STEP `9c61761d897fd1946257ff48224fb171d7a48f171c0993b8f286b737402a482f`; source PDF absent.
- `electronic_connector_jst_ph_2_mm_pitch_housing_16_pin_white_jst_phr_16`: STEP `6c3bf5831eb67aa7750ef8481dbcec5f164b0f3f450fd17b083ef62686e8b25b`; source PDF absent.

The generated copies exist and match the drawing hash, but a clean regeneration may skip them until the source captures and provenance are restored.
