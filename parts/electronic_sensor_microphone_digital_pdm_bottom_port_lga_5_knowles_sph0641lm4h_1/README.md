# Knowles SPH0641LM4H-1 digital bottom port MEMS microphone

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/sensor/microphone/digital_pdm_bottom_port/lga_5/knowles/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6PWDUH`** or the three words **age eager find**.






## Drawing and model handoff

- **dimensions** — 3.50 &#x00D7; 2.65 &#x00D7; 0.98 mm, all &#x00B1;0.10 mm. Acoustic port diameter 0.325 &#x00B1;0.05 mm.
- **land pattern** — Four 0.725 &#x00D7; 0.522 mm lands on 1.675 mm centres, 0.822 mm within each column. Ground ring OD 1.625 ID 1.025 mm. Aperture 0.6&#x2013;1.0 mm. Sample PCB uses 0.8 mm.
- **marking** — "S". SiSonic production identifier. Preserve pin 1 dot. Omit the eight-digit job ID. E and P denote samples.
- **marking source** — datsheet.pdf p. 9
- **model reference** — Do not cover the port. The KiCad LU variant provides compatible signal names only.
- **open questions** — KiCad Knowles_LGA-5_3.5x2.65mm uses a 0.5 mm aperture below the LM minimum. Requires a separate reviewed land pattern.
- **orientation** — Top view dot at pin 1 DATA. Bottom view pin 1 is upper right. Ground pad 3 surrounds the port. Pin 2 SELECT must be strapped.
- **package reference** — 5-contact bottom port SiSonic microphone, LM version.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Knowles |
| OOMP ID | `electronic_sensor_microphone_digital_pdm_bottom_port_lga_5_knowles_sph0641lm4h_1` |
| Type | Sensor |
| Package / style | microphone |
| Outline | 3.5 &#x00D7; 2.65 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | PDM digital output |
| Normal mode clock | 1.0 to 4.8 MHz |
| Supply voltage | 1.6 to 3.6 V |





## Engineering drawings


[![Knowles SPH0641LM4H-1 digital bottom port MEMS microphone A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Do not substitute LU for LM based on symbol name.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Acoustic Port Diameter | 0.325 mm |
| Height | 0.98 mm |
| Length | 3.5 mm |
| Pcb Aperture Maximum | 1.0 mm |
| Pcb Aperture Minimum | 0.6 mm |
| Width | 2.65 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SPH0641LM4H-1` |
| JLCPCB | [`C497724`](https://jlcpcb.com/partdetail/C497724) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | DATA | output |
| 2 | SEL | input |
| 3 | GND | power_in |
| 4 | CLOCK | input |
| 5 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Knowles SPH0641LM4H-1 Rev D, 2018. Timing p. 5. Mechanical specifications, pin table and acoustic path on p. 8.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_sensor_microphone_digital_pdm_bottom_port_lga_5_knowles_sph0641lm4h_1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `sensor` |
| 3 | `microphone` |
| 4 | `digital_pdm_bottom_port` |
| 5 | `lga_5` |
| 14 | `knowles` |
| 15 | `sph0641lm4h_1` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_sensor_microphone_digital_pdm_bottom_port_lga_5_knowles_sph0641lm4h_1.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_sensor_microphone_digital_pdm_bottom_port_lga_5_knowles_sph0641lm4h_1)



[Browse this category](../../navigation/electronic/sensor/microphone/digital_pdm_bottom_port/lga_5/knowles/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).