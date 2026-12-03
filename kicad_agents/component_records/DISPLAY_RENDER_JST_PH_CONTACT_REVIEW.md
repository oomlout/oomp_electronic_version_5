# JST PH crimp contact illustration review

The three existing catalogue images below were visually inspected. Their README files link the image and `model_3d_source.yaml`, which matches each exact manufacturer part number. Each local JST family PDF matches SHA-256 `447624f4f2f7d37c58c1eaa7ee314ad757fe7aff48f6186491ef6f69fbc00b96`. JST page 2 lists common nominal extents 5.7 × 1.5 × 2.08 mm and tin-plated copper alloy, consistent with the existing source YAML. These images show simplified reference geometry. The source YAML already discloses omitted spring/latch and simplified socket and crimp wings. Their precise individual variants are not established by the shared family drawing and should be compared to detailed exact-MPN drawings or manufacturer models before claiming a faithful variant-specific render.

| Exact catalogue ID | Evidence gap |
| --- | --- |
| `electronic_connector_jst_ph_2_mm_pitch_crimp_1_pin_socket_24_to_28_awg_tin_jst_sph_002t_p0_5l` | JST identifies the L variant as low insertion force and notes a different crimp height. The existing simplified illustration does not establish that difference. |
| `electronic_connector_jst_ph_2_mm_pitch_crimp_1_pin_socket_24_to_30_awg_tin_jst_sph_002t_p0_5s` | Exact crimp-wing and spring details for the standard contact remain unverified. Its PNG is byte-identical to the 004T image. |
| `electronic_connector_jst_ph_2_mm_pitch_crimp_1_pin_socket_28_to_32_awg_tin_jst_sph_004t_p0_5s` | The distinct smaller-wire crimp geometry remains unverified. Its PNG is byte-identical to the 002T standard image. |

The existing images remain attached with their provenance. P0.5L is 768 px/32 samples and the two S variants are 1024 px/96 samples. A labelled sheet is `report/studio_connector_jst_ph_contacts_existing.png`.
