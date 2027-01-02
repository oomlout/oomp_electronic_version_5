# CEVA BNO080 nine-axis sensor hub

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/absolute_orientation/lga_28/ceva/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3Q5NAI`** or the three words **garbage awful peanut**.






## Drawing and model handoff

- **dimensions** — Body 5.2 &#x00D7; 3.8 mm. Height up to 1.18 mm. Pitch 0.5 mm.
- **land pattern** — 10/4/10/4 land pattern. Verify against Bosch BMF055 mechanical data before release.
- **marking** — "701". Shared identifier. Preserve pin 1 index and omit trace fields.
- **marking source** — datsheet.pdf p. 55
- **model reference** — Package_LGA:LGA-28_5.2x3.8mm_P0.5mm
- **orientation** — Pin 1 NC upper left. CLKSEL0 pin 10, interrupt 14. Verify clock selection at pin 26.
- **package reference** — 28-pad LGA.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | CEVA |
| OOMP ID | `electronic_ic_sensor_absolute_orientation_lga_28_ceva_bno080` |
| Type | IC |
| Package / style | lga 28 |
| Outline | 5.2 &#x00D7; 3.8 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C, SPI or UART |
| Interface voltage | 1.65 to 3.6 V |
| Supply voltage | 2.4 to 3.6 V |





## Engineering drawings


[![CEVA BNO080 nine-axis sensor hub A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

BNO080 order. Shares dimensions with BNO055 but has distinct pin functions.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.5 mm |
| Length | 5.2 mm |
| Maximum Height | 1.18 mm |
| Width | 3.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BNO080` |
| JLCPCB | [`C717991`](https://jlcpcb.com/partdetail/C717991) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RESV_NC | no_connect |
| 2 | GND | power_in |
| 3 | VDD | power_in |
| 4 | BOOTN | input |
| 5 | PS1 | input |
| 6 | PS0/WAKE | input |
| 7 | RESV_NC | no_connect |
| 8 | RESV_NC | no_connect |
| 9 | CAP | passive |
| 10 | CLKSEL0 | input |
| 11 | NRST | input |
| 12 | RESV_NC | no_connect |
| 13 | RESV_NC | no_connect |
| 14 | H_INTN | output |
| 15 | ENV_SCL | bidirectional |
| 16 | ENV_SDA | bidirectional |
| 17 | SA0/H_MOSI | input |
| 18 | H_CSN | input |
| 19 | H_SCL/SCK/RX | bidirectional |
| 20 | H_SDA/H_MISO/TX | bidirectional |
| 21 | RESV_NC | no_connect |
| 22 | RESV_NC | no_connect |
| 23 | RESV_NC | no_connect |
| 24 | RESV_NC | no_connect |
| 25 | GND | power_in |
| 26 | XOUT32/CLKSEL1 | bidirectional |
| 27 | XIN32 | input |
| 28 | VDDIO | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



CEVA BNO08X 1000-3927 v1.17 p. 10 Fig. 1-6 and p. 53 Fig. 7-1 reproduced Bosch outline.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_absolute_orientation_lga_28_ceva_bno080)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `absolute_orientation` |
| 5 | `lga_28` |
| 14 | `ceva` |
| 15 | `bno080` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_absolute_orientation_lga_28_ceva_bno080.kicad_mod) |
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
| **PCB pad numbers** | <img src="data/drawings/pad_map_300.png" alt="PCB pad numbers" width="160"> | [SVG](data/drawings/pad_map.svg) · [PNG](data/drawings/pad_map.png) · [Preview](data/drawings/pad_map_300.png) |
| **KiCad footprint coordinates in mm** | — | [CSV](data/drawings/pads.csv) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Front PCB placement** | <img src="data/drawings/placement_300.png" alt="Front PCB placement" width="160"> | [SVG](data/drawings/placement.svg) · [PNG](data/drawings/placement.png) · [Preview](data/drawings/placement_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Lga-28 5.2x3.8mm p0.5mm** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/LGA-28_5.2x3.8mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_absolute_orientation_lga_28_ceva_bno080)



[Browse this category](../../navigation/electronic/ic/sensor/absolute_orientation/lga_28/ceva/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).