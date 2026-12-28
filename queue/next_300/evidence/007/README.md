# 007 · KLS1-202CE-10-T3-B-R

**Display candidate only. Hold assembly on all 20 sites.** The [guide](../../oomp_next_300_full.json) requests a keyed 1.27 mm 2 × 5 SMT header with locating posts. The [KLS table](https://klsele.com/products/connectors/Box-Header-Connectors-Ejector-header-connectors/7498.html) lists KLS1-202CE-XX-T3-B-R. Select 10 contacts, T3 with posts, black PA6T (B), reel with cap (R). See the [drawing](../../../../config/zcode_part_details/electronic_connector_header_1_27_mm_pitch_surface_mount_dual_row_10_pin_shrouded_with_posts_kls_kls1_202ce_10_t3_b_r/datsheet.pdf) p. 3 and [capture](datasheet.json).

Five board values mention 4UCON 20317. The [indexed 4UCON drawing](http://www.4uconnector.com/onlinep/Itemadrawing.asp?fldseries=20317&seriesno_a=0450) was unavailable. Keep the original references and leave the historical manufacturer unassigned. The Samtec approval at 001 applies only to the through-hole sites.

## How the geometry compares

Adafruit Feather RP2040 Original X2 uses `2X05_1.27MM_BOX_POSTS`. The original EAGLE board matches the guide hash. Layer 51 shows a 12.55 × 5.00 mm body, a 10.85 × 3.30 mm opening and a 2.50 mm key on the odd-numbered side. In EAGLE coordinates pin 1 is at (−2.54, −2.15) mm. In the converted guide Y changes sign. Pad size is 0.76 × 2.60 mm. The two 1 mm drills are at X ±1.905, Y 0.

| Feature (mm) | KLS T3, five columns | Original layout or documentation |
|---|---|---|
| Body | 1.27 × 5 + 6.2 = 12.55 long, 5.00 deep | 12.55 × 5.00 |
| Opening and key | 11.25 × 3.60, key 2.30 | 10.85 × 3.30, key 2.50 |
| Locators | Ø0.80, spacing 1.27 × 5 − 2.54 = 3.81 ±0.20 | Ø1.00 drill, spacing 3.81 |
| Lands | 0.74 × 2.60, Y ±2.00 | 0.76 × 2.60, Y ±2.15 |
| Outer pad span | 6.60, terminal span 5.50 ±0.25 | 6.90 |

The lands overlap by 2.45 mm along Y at nominal alignment. Only 0.10 mm nominal radial clearance remains per post. At the spacing limit this can be exhausted before fabrication tolerances. Check finished holes, solder joints, mating depth, polarization and available height.

Pin 1 is at lower left in the top view, odd row by the key, following X2. KLS does not assign these SWD numbers. Pin 7 is named KEY on all 20 boards. Ten have no net, nine connect it to GND and one uses N$4. The part has ten pins. Check the actual cable because a blocked cavity at 7 will prevent mating.

## Display details

The 5.50 mm moulding stands 0.20 mm off the board. The 1.00 mm posts project 0.80 mm below it. The 3.50 mm well contains 3.00 mm high, 0.40 mm square gold-plated brass contacts. The full envelope is 12.55 × 5.50 × 6.50 mm. The toe bends and corner radii are illustrative. Leave the body clear because the SMT drawing specifies no fixed marking. The footprint dot records the pin convention.

[Amphenol 20021521-00010C1LF](rejected.pdf) p. 1 lacks equivalent posts and uses 3.90 mm row spacing. [Capture](rejected.json). [KLS1-202C](https://img.klsele.com/admin/product_upload/20200622150255L-KLS1-202C.pdf) p. 3 puts its posts 8.23 mm apart. Keep both separate from 202CE.
