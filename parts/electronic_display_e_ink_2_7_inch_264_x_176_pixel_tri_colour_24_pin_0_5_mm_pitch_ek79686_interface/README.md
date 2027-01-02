# 2.7 inch tri-colour E-Ink EK79686 interface for Adafruit EYESPI (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/e_ink/2_7_inch/264_x_176_pixel/tri_colour/24_pin/0_5_mm_pitch/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`6KJR6Q`** or the three words **position day same**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm bare panel order, tail face, pin 4 VGL/NC and high voltage network, waveform and EK79686 driver before substitution.
- **board evidence** — Adafruit 4098 breakout product revision 2023-03-28 and 4098-05 photo identify EK79686 with EYESPI replacing IL91874. Linked IL91874 sheet covers old version only. No panel order evidenced. C911127 GDEW027C44 lacks matching controller evidence. Board pads 0.275 &#x00D7; 1.25 for socket, two 3 &#x00D7; 2 anchors.
- **dimensions** — Board layer 21 45.8 &#x00D7; 69.3. Layer 51 window 38.192 &#x00D7; 58.288. Estimate 1.1 thickness, 10 free tail, 12.9 tongue. Glass border and fold approximate.
- **land pattern** — Original lands via ranked_intake --batch 601_1100 974 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 974. Approximate display only.
- **orientation** — EINK1 MR90. Package pin 1 x +5.75 through 24 x &#x2212;5.75. 24 contact 0.5 pitch flex folds behind glass. Blank display, photo content is programmable.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 974, EINK1. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_display_e_ink_2_7_inch_264_x_176_pixel_tri_colour_24_pin_0_5_mm_pitch_ek79686_interface` |
| Type | Display |
| Package / style | e ink |
| Outline | 69.3 &#x00D7; 45.8 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Display | 264 &#x00D7; 176 black, red, white |
| Interface | Board assignments. 8 and 17 grounded. 15 and 16 3.3V. 1,6,7 open. 2 Q5 gate, 3 source and sense. 9 BUSY, 10&#x2013;14 SPI and control. Boost and storage capacitors on 4,5,18&#x2013;24. |





## Engineering drawings


[![2.7 inch tri-colour E-Ink EK79686 interface for Adafruit EYESPI (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No manufacturer order verified. Confirm bare panel order, tail face, pin 4 VGL/NC and high voltage network, waveform and EK79686 driver before substitution.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 0.5 mm |
| Contact Span | 11.5 mm |
| Estimated Thickness | 1.1 mm |
| Length | 69.3 mm |
| Width | 45.8 mm |
| Window Length | 58.288 mm |
| Window Width | 38.192 mm |






## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC | passive |
| 2 | GDR | passive |
| 3 | RESE | passive |
| 4 | VGL/NC | passive |
| 5 | VSH2 | passive |
| 6 | TSCL | passive |
| 7 | TSDA | passive |
| 8 | BSI | passive |
| 9 | BUSY | passive |
| 10 | RES# | passive |
| 11 | D/C# | passive |
| 12 | CS# | passive |
| 13 | SCK | passive |
| 14 | SDIO | passive |
| 15 | VDDIO | passive |
| 16 | VCI | passive |
| 17 | VSS | passive |
| 18 | VDD | passive |
| 19 | VPP | passive |
| 20 | VSH1 | passive |
| 21 | VGH | passive |
| 22 | VSL | passive |
| 23 | VGL | passive |
| 24 | VCOM | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_e_ink_2_7_inch_264_x_176_pixel_tri_colour_24_pin_0_5_mm_pitch_ek79686_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `e_ink` |
| 4 | `2_7_inch` |
| 5 | `264_x_176_pixel` |
| 6 | `tri_colour` |
| 7 | `24_pin` |
| 8 | `0_5_mm_pitch` |
| 9 | `ek79686_interface` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **A4 engineering sheet** | <img src="data/drawings/a4_300.png" alt="A4 engineering sheet" width="160"> | [SVG](data/drawings/a4.svg) · [PDF](data/drawings/a4.pdf) · [PNG](data/drawings/a4.png) · [Preview](data/drawings/a4_300.png) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Package envelope dimensions** | <img src="data/drawings/dimensions_300.png" alt="Package envelope dimensions" width="160"> | [SVG](data/drawings/dimensions.svg) · [PNG](data/drawings/dimensions.png) · [Preview](data/drawings/dimensions_300.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_e_ink_2_7_inch_264_x_176_pixel_tri_colour_24_pin_0_5_mm_pitch_ek79686_interface)



[Browse this category](../../navigation/electronic/display/e_ink/2_7_inch/264_x_176_pixel/tri_colour/24_pin/0_5_mm_pitch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).