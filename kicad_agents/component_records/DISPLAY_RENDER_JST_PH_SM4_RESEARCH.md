# JST PH SMT headers: drawing review

The JST PH family drawing in `parts_source/electronic_connector_jst_ph_2_mm_pitch_housing_10_pin_white_jst_phr_10/datasheet.pdf`, page 4, lists the exact SM4 series. For side-entry S2B/S3B/S4B-PH-SM4-TB, width B is respectively 7.9/9.9/11.9 mm, body depth 6 mm, height 5.5 mm and pitch 2 mm. For top-entry B2B-PH-SM4-TB, width B is 7.95 mm, body depth 5 mm, height 6.6 mm and pitch 2 mm. The drawing specifies natural ivory housing and tin-plated terminals.

The catalogue source records for these side-entry parts incorrectly carry 2.54 mm pin-header dimensions and cite an unrelated PZ254 family. These must not be used as PH geometry. The installed KiCad 10.99 JST 3D library contains no PH SM4 STEP model; the PH-K model is a through-hole connector and is not a substitute. Source or construct the exact SMT geometry before rendering.
