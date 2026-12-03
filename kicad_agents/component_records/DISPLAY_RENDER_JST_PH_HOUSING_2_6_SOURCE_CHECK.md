# JST PH housing 2–6 source checks

On 2026-12-03 each exact record, model provenance, nominal dimensions and generated local JST PH drawing were checked. The generated drawing SHA-256 for each is `447624f4f2f7d37c58c1eaa7ee314ad757fe7aff48f6186491ef6f69fbc00b96`. The saved drawing is a family reference; existing OOMP models are drawing-based and simplify cavity, taper and retention geometry. The dimensions in the source use a different axis ordering from the drawing, as noted in `DISPLAY_RENDER_JST_PHR_2_6_REVIEW.md`. The [JST PH family drawing](https://www.jst.com/wp-content/uploads/2025/06/ePH.pdf#page=3) identifies the PHR housing material as natural-white PA; the rendered colour is illustrative. The earlier images were reviewed there and must be preserved with their provenance.

Each STEP was also checked as one valid solid with bounds matching its source-axis dimensions. Preview and final images still require individual inspection; the solid and envelope checks do not establish exact latch or cavity geometry.

- `electronic_connector_jst_ph_2_mm_pitch_housing_2_pin_white_jst_phr_2`: STEP `d49555b42458677cc48f1f632bc6f9341e727bcfffd22ed90712b6588e4fdd25`; source PDF present.
- `electronic_connector_jst_ph_2_mm_pitch_housing_3_pin_white_jst_phr_3`: STEP `29771d096c52085a192321c6d3b2177d2618c16537554d695d0b07a3f37ba97a`; source PDF absent.
- `electronic_connector_jst_ph_2_mm_pitch_housing_4_pin_white_jst_phr_4`: STEP `d15de2acf143acc0ec0131f602d96fccaf4499fc6f30809fabc8fd6355fc258d`; source PDF absent.
- `electronic_connector_jst_ph_2_mm_pitch_housing_5_pin_white_jst_phr_5`: STEP `626ba10bb03aecf4c54dedf282fff73a0fe3c938a8479fbfaec8e978027fc8ce`; source PDF absent.
- `electronic_connector_jst_ph_2_mm_pitch_housing_6_pin_white_jst_phr_6`: STEP `af7ebe1f061068d76d89cee391bab63f70b113e1cbf62da57e41e9110e816088`; source PDF absent.

For the four missing source-folder PDFs the generated page copy currently exists and matches the drawing hash, but a clean regeneration may skip it. Restore the source capture and provenance before relying on a rebuild.
