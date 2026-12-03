# JST PH housing 7–11 source checks

On 2026-12-03 each exact record, model provenance, nominal dimensions and generated local JST PH drawing were checked. Every generated drawing matches SHA-256 `447624f4f2f7d37c58c1eaa7ee314ad757fe7aff48f6186491ef6f69fbc00b96`. The [JST family drawing](https://www.jst.com/wp-content/uploads/2025/06/ePH.pdf#page=3) identifies natural-white PA and the housing widths. Existing OOMP models are drawing-based and simplify cavity, taper and retention geometry. The earlier images were reviewed in `DISPLAY_RENDER_JST_PHR_7_11_REVIEW.md` and must be preserved with their provenance. Each STEP was checked as one valid solid with bounds matching its source-axis dimensions; this does not establish exact latch or cavity geometry. Previews and finals still need individual inspection.

- `electronic_connector_jst_ph_2_mm_pitch_housing_7_pin_white_jst_phr_7`: STEP `fef741d05e960796acd80c22284194f60ad8a72f7be4807918f2693b623feda5`; source PDF absent.
- `electronic_connector_jst_ph_2_mm_pitch_housing_8_pin_white_jst_phr_8`: STEP `a739d3bac65aebd22bc40771ac2d0de1a92da28fd4d065ec0c58416c96879e9c`; source PDF absent.
- `electronic_connector_jst_ph_2_mm_pitch_housing_9_pin_white_jst_phr_9`: STEP `8c6bbecb3954a5e3bbbb27aa69de1766352d8519365ab2bb99a15ffbd2f84208`; source PDF absent.
- `electronic_connector_jst_ph_2_mm_pitch_housing_10_pin_white_jst_phr_10`: STEP `1bd083588fde696d746e07895a1c8e7b7e92c5630a99e4528f924f4e6522992d`; source PDF absent.
- `electronic_connector_jst_ph_2_mm_pitch_housing_11_pin_white_jst_phr_11`: STEP `1f6055aeb1fd9e61cfb2d6578d38fa78311e759590bf3861d2b850bd4d7663be`; source PDF absent.

The generated copies exist and match the drawing hash, but a clean regeneration may skip them until the source captures and provenance are restored.
