# Bosch Sensortec BMP085 barometric pressure sensor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/barometric_pressure/lcc_8/bosch_sensortec/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6U6ETC`** or the three words **quantum autumn gown**.






## Drawing and model handoff

- **dimensions** — Body 5 &#x00D7; 5 mm. Height up to 1.32 mm. Pitch 1.27 mm.
- **land pattern** — Three side contacts on each side at 1.27 mm pitch plus distinct top and bottom contacts. Use the dimensioned top view and account for the angled pad.
- **marking** — "144". Retain vent and index.
- **marking source** — datsheet.pdf p. 22
- **model reference** — Use package drawing. No exact installed model selected.
- **orientation** — Pin 1 ground. Pin 8 XCLR active low. Keep pressure port clear.
- **package reference** — LCC8 1.20 &#x00B1;0.12 mm high.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Bosch Sensortec |
| OOMP ID | `electronic_ic_sensor_barometric_pressure_lcc_8_bosch_sensortec_bmp085` |
| Type | IC |
| Package / style | lcc 8 |
| Outline | 5 &#x00D7; 5 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C |
| Interface voltage | 1.62 to 3.6 V |
| Supply voltage | 1.8 to 3.6 V |





## Engineering drawings


[![Bosch Sensortec BMP085 barometric pressure sensor A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Legacy part. Verify lifecycle and supply before ordering.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 1.27 mm |
| Length | 5 mm |
| Maximum Height | 1.32 mm |
| Width | 5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BMP085` |
| JLCPCB | [`C20555436`](https://jlcpcb.com/partdetail/C20555436) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | EOC | output |
| 3 | VDDA | power_in |
| 4 | VDDD | power_in |
| 5 | NC | no_connect |
| 6 | SCL | input |
| 7 | SDA | bidirectional |
| 8 | XCLR | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Bosch BMP085 Rev. 1.2 p. 6 supplies and pp. 19&#x2013;20 pin configuration and ceramic package.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_barometric_pressure_lcc_8_bosch_sensortec_bmp085)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `barometric_pressure` |
| 5 | `lcc_8` |
| 14 | `bosch_sensortec` |
| 15 | `bmp085` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_barometric_pressure_lcc_8_bosch_sensortec_bmp085)



[Browse this category](../../navigation/electronic/ic/sensor/barometric_pressure/lcc_8/bosch_sensortec/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).