# Bosch Sensortec BNO055 nine-axis orientation sensor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/absolute_orientation/lga_28/bosch_sensortec/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`185QS`** or the three words **buyer level august**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Bosch Sensortec BNO055 nine-axis orientation sensor on the millimetre mat](data/display_render/mat.png) | ![Bosch Sensortec BNO055 nine-axis orientation sensor studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad LGA-28 display model; short-side pads are 0.475 mm long versus 0.375 mm in Bosch drawing; materials and index appearance illustrative. Layout follows datasheet diagram; typeface, size, ink and index appearance illustrative.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_LGA.3dshapes/LGA-28_5.2x3.8mm_P0.5mm.step)

Model credit: KiCad contributors. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 5.2 &#x00D7; 3.8 mm. Height up to 1.18 mm. Pitch 0.5 mm.
- **land pattern** — Use 10/4/10/4 lands, 0.50 mm pitch. Check axis orientation before placement.
- **marking** — "701". Shared identifier. Preserve pin 1 index and omit trace fields.
- **marking source** — datsheet.pdf p. 103
- **model reference** — Package_LGA:LGA-28_5.2x3.8mm_P0.5mm
- **orientation** — Pin 1 DNC upper left. Observe PS1 and PS0 settings per Table 5-1.
- **package reference** — 28-pad LGA.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Bosch Sensortec |
| OOMP ID | `electronic_ic_sensor_absolute_orientation_lga_28_bosch_sensortec_bno055` |
| Type | IC |
| Package / style | lga 28 |
| Length &#x00D7; width | 5.2 &#x00D7; 3.8 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C, HID-I&#x00B2;C or UART |
| Interface voltage | 1.7 to 3.6 V |
| Supply voltage | 2.4 to 3.6 V |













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
| Manufacturer part number | `BNO055` |
| JLCPCB | [`C93216`](https://jlcpcb.com/partdetail/C93216) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PIN1 | no_connect |
| 2 | GND | power_in |
| 3 | VDD | power_in |
| 4 | ~{BOOT_LOAD_PIN} | input |
| 5 | PS1 | input |
| 6 | PS0 | input |
| 7 | PIN7 | no_connect |
| 8 | PIN8 | no_connect |
| 9 | CAP | passive |
| 10 | BL_IND | output |
| 11 | ~{RESET} | input |
| 12 | PIN12 | no_connect |
| 13 | PIN13 | no_connect |
| 14 | INT | output |
| 15 | PIN15 | no_connect |
| 16 | PIN16 | no_connect |
| 17 | COM3 | input |
| 18 | COM2 | passive |
| 19 | COM1 | bidirectional |
| 20 | COM0 | bidirectional |
| 21 | PIN21 | no_connect |
| 22 | PIN22 | no_connect |
| 23 | PIN23 | no_connect |
| 24 | PIN24 | no_connect |
| 25 | GNDIO | power_in |
| 26 | XOUT32 | output |
| 27 | XIN32 | input |
| 28 | VDDIO | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



BST-BNO055-DS000-14 p. 12 supplies, pp. 96&#x2013;97 pinout and p. 102 outline.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_absolute_orientation_lga_28_bosch_sensortec_bno055)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `absolute_orientation` |
| 5 | `lga_28` |
| 14 | `bosch_sensortec` |
| 15 | `bno055` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_absolute_orientation_lga_28_bosch_sensortec_bno055.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_absolute_orientation_lga_28_bosch_sensortec_bno055.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Lga-28 5.2x3.8mm p0.5mm** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/LGA-28_5.2x3.8mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_absolute_orientation_lga_28_bosch_sensortec_bno055)



[Browse this category](../../navigation/electronic/ic/sensor/absolute_orientation/lga_28/bosch_sensortec/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).