# Bosch Sensortec BMI270 six-axis inertial sensor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/accelerometer_gyroscope/lga_14/bosch_sensortec/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7CXSF`** or the three words **route trick spend**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Bosch Sensortec BMI270 six-axis inertial sensor on the millimetre mat](data/display_render/mat.png) | ![Bosch Sensortec BMI270 six-axis inertial sensor studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad LGA-14 scaled to nominal height; pad dimensions differ from Bosch drawing. Index, ink and finish are illustrative. Font, placement and finish illustrative; remaining variable or unknown marking fields omitted.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_LGA.3dshapes/LGA-14_3x2.5mm_P0.5mm_LayoutBorder3x4y.step)

Model credit: KiCad contributors. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 3 &#x00D7; 2.5 mm. Height up to 0.87 mm. Pitch 0.5 mm.
- **land pattern** — Check 0.25 &#x00D7; 0.475 mm contacts in 4/3/4/3 arrangement.
- **marking** — "5". Family field only. Omit internal identifiers and CCC.
- **marking source** — datsheet.pdf p. 158
- **model reference** — Package_LGA:Bosch_LGA-14_3x2.5mm_P0.5mm
- **orientation** — Top view SDO upper left, SDx on pin 14. Observe axis orientation.
- **package reference** — Bosch 14-pad LGA. Nominal height 0.83 mm.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Bosch Sensortec |
| OOMP ID | `electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi270` |
| Type | IC |
| Package / style | lga 14 |
| Length &#x00D7; width | 3 &#x00D7; 2.5 mm |
| Documented pins | 14 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C or SPI |
| Interface voltage | 1.2 to 3.6 V |
| Supply voltage | 1.71 to 3.6 V |













## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.5 mm |
| Length | 3 mm |
| Maximum Height | 0.87 mm |
| Width | 2.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BMI270` |
| JLCPCB | [`C2836813`](https://jlcpcb.com/partdetail/C2836813) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SDO | bidirectional |
| 2 | ASDx | bidirectional |
| 3 | ASCx | bidirectional |
| 4 | INT1 | bidirectional |
| 5 | VDDIO | power_in |
| 6 | GNDIO | power_in |
| 7 | GND | power_in |
| 8 | VDD | power_in |
| 9 | INT2 | bidirectional |
| 10 | OCSB | input |
| 11 | OSDO | output |
| 12 | CSB | input |
| 13 | SCx | input |
| 14 | SDx | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf)



BST-BMI270-DS000-05 pp. 144&#x2013;146 terminals and p. 154 dimensions.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi270)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `accelerometer_gyroscope` |
| 5 | `lga_14` |
| 14 | `bosch_sensortec` |
| 15 | `bmi270` |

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
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi270.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Bosch lga-14 3x2.5mm p0.5mm** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/Bosch_LGA-14_3x2.5mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi270)



[Browse this category](../../navigation/electronic/ic/sensor/accelerometer_gyroscope/lga_14/bosch_sensortec/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).