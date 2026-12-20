# JST PH SMT side-entry headers, 2–14 positions

The [JST PH series drawing](https://www.jst-mfg.com/product/pdf/eng/ePH.pdf), page 4, specifies 2.00 mm contact pitch, a 6.00 mm housing depth, a 5.50 mm height and 8.60 mm overall depth including the rear solder feet. The existing catalogue copies of the drawing have SHA-256 `447624f4f2f7d37c58c1eaa7ee314ad757fe7aff48f6186491ef6f69fbc00b96`. Use its side-entry table for the exact S-series dimensions. The material table specifies natural ivory polyamide and tin-plated posts and reinforcement. The front view locates the moulded circuit-one indication above the leftmost contact.

| Part | Housing width (mm) | Contact centre span (mm) |
| --- | ---: | ---: |
| S2B-PH-SM4-TB | 7.90 | 2.00 |
| S3B-PH-SM4-TB | 9.90 | 4.00 |
| S4B-PH-SM4-TB | 11.90 | 6.00 |
| S5B-PH-SM4-TB | 13.90 | 8.00 |
| S6B-PH-SM4-TB | 15.90 | 10.00 |
| S7B-PH-SM4-TB | 17.90 | 12.00 |
| S8B-PH-SM4-TB | 19.90 | 14.00 |
| S9B-PH-SM4-TB | 21.90 | 16.00 |
| S10B-PH-SM4-TB | 23.90 | 18.00 |
| S11B-PH-SM4-TB | 25.90 | 20.00 |
| S12B-PH-SM4-TB | 27.90 | 22.00 |
| S13B-PH-SM4-TB | 29.90 | 24.00 |
| S14B-PH-SM4-TB | 31.90 | 26.00 |

Each exact catalogue record names its `Connector_JST:JST_PH_S{n}B-PH-SM4-TB_1x{nn}-1MP_P2.00mm_Horizontal` footprint. The corresponding installed KiCad footprints have the same 2.00 mm signal-centre spacing, with circuit one at the negative end of the contact row in the mating view. Each places the two reinforcement pads 2.35 mm beyond the end contacts on the mating side. The side-entry records flagged in the [earlier SM4 review](DISPLAY_RENDER_JST_PH_SM4_RESEARCH.md) have conflicting dimensions from an unrelated 2.54 mm family. Use the exact JST drawing for the size check and the selected footprint for contact and reinforcement locations.

The installed KiCad library has the footprints but lacks the referenced SM4 STEP models. The JST STEP endpoint for S5B returned HTTP 403. This supports a drawing-based display illustration. Internal terminal bends, wall thickness, latch details and reinforcement shapes require approximation.
