# Bosch Sensortec BMA400 three-axis accelerometer

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/accelerometer/lga_12/bosch_sensortec/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4UA5K`** or the three words **lab nuclear audit**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Bosch Sensortec BMA400 three-axis accelerometer on the millimetre mat](data/display_render/mat.png) | ![Bosch Sensortec BMA400 three-axis accelerometer studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad LGA-12 display illustration; model height scaled to 0.82 mm. Pads are approximate and material, index size and finish are illustrative. Production text is omitted because the supply chain and counter codes vary. The physical package is marked; the indicator appearance is illustrative.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_LGA.3dshapes/LGA-12_2x2mm_P0.5mm.step)

Model credit: KiCad contributors. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 2 &#x00D7; 2 mm. Height up to 1 mm. Pitch 0.5 mm.
- **land pattern** — Check 4/2/4/2 perimeter pattern. Compare 0.28 &#x00D7; 0.29 mm contacts and land allowances.
- **marking** — Omit top text. Omit internal and counter fields. Retain index.
- **marking source** — datsheet.pdf p. 120
- **model reference** — Package_LGA:LGA-12_2x2mm_P0.5mm
- **orientation** — Top left pin 1 SDO. Pins 4 and 11 NC.
- **package reference** — 12-pad LGA. 0.82 mm reference height.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Bosch Sensortec |
| OOMP ID | `electronic_ic_sensor_accelerometer_lga_12_bosch_sensortec_bma400` |
| Type | IC |
| Package / style | lga 12 |
| Length &#x00D7; width | 2 &#x00D7; 2 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C or SPI |
| Interface voltage | 1.2 to 3.6 V |
| Supply voltage | 1.62 to 3.6 V |













## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.5 mm |
| Length | 2 mm |
| Maximum Height | 1 mm |
| Width | 2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BMA400` |
| JLCPCB | [`C437655`](https://jlcpcb.com/partdetail/C437655) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SDO | bidirectional |
| 2 | SDX | bidirectional |
| 3 | VDDIO | power_in |
| 4 | NC | no_connect |
| 5 | INT1 | bidirectional |
| 6 | INT2 | bidirectional |
| 7 | VDD | power_in |
| 8 | GNDIO | power_in |
| 9 | GND | power_in |
| 10 | CSB | input |
| 11 | NC | no_connect |
| 12 | SCX | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



BST-BMA400-DS000-03 p. 113 pin descriptions and p. 116 outline.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_accelerometer_lga_12_bosch_sensortec_bma400)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `accelerometer` |
| 5 | `lga_12` |
| 14 | `bosch_sensortec` |
| 15 | `bma400` |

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
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_accelerometer_lga_12_bosch_sensortec_bma400.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Lga-12 2x2mm p0.5mm** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/LGA-12_2x2mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_accelerometer_lga_12_bosch_sensortec_bma400)



[Browse this category](../../navigation/electronic/ic/sensor/accelerometer/lga_12/bosch_sensortec/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).