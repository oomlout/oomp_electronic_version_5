# FabFM 16 mm right-angle quadrature encoder interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/rotary_encoder/right_angle/16_mm/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`YZA1DV`** or the three words **body decide lawsuit**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm suffix, counts, contacts, pulse direction, shaft flat, panel key and PCB fit before procurement.
- **board evidence** — SparkFun FabFM KIT-11043 U2 deviceset ENCODER-QUADRATURE describes Top-Up EC16PHBF-B-20F-24-24C-16Y. No exact manufacturer drawing located. https://github.com/sparkfun/fabFM-Kit/wiki/BOM confirms black shaft. Assembly guide omits nut and washer. Linked finished-PCB and 11043-09 images returned 502.
- **dimensions** — Source layer 51 shows 16 wide, 6.4 deep, bushing &#x00D8;7.46 &#x00D7; 6.9, shaft &#x00D8;6 shown broken. Estimate 20 projection from face, 8.5 axis height and 3.5 lead protrusion. Terminal &#x00D8;1.25, ears &#x00D8;2.1 offset 3.1 toward rear.
- **land pattern** — Original lands via ranked_intake --batch 601_1100 983 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 983. Approximate display only.
- **orientation** — R90, local shaft toward +X. A at EAGLE y &#x2212;5, B centre, C at +5. Black shaft per BOM. Anti-rotation feature at six o&#x2019;clock per drawing note.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 983, U2. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_switch_rotary_encoder_right_angle_16_mm_fabfm_interface` |
| Type | Switch |
| Package / style | rotary encoder |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | A to IC2 PD3 INT1, B to IC2 PD2 INT0, C GND. Both mounting ears unrouted. Ratings and detent count unverified. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No manufacturer order verified. Confirm suffix, counts, contacts, pulse direction, shaft flat, panel key and PCB fit before procurement.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Depth | 6.4 mm |
| Body Width | 16 mm |
| Bushing Length | 6.9 mm |
| Estimated Shaft Length | 20 mm |
| Shaft Diameter | 6 mm |
| Tab Pitch | 14.4 mm |
| Terminal Pitch | 5 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_rotary_encoder_right_angle_16_mm_fabfm_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `rotary_encoder` |
| 4 | `right_angle` |
| 5 | `16_mm` |
| 6 | `fabfm_interface` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_rotary_encoder_right_angle_16_mm_fabfm_interface)



[Browse this category](../../navigation/electronic/switch/rotary_encoder/right_angle/16_mm/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).