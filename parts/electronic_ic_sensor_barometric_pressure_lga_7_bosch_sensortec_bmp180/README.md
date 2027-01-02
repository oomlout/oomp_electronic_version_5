# Bosch Sensortec BMP180 digital pressure sensor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/barometric_pressure/lga_7/bosch_sensortec/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`KMH1AG`** or the three words **attitude involve legend**.






## Drawing and model handoff

- **dimensions** — Body 3.8 &#x00D7; 3.6 mm. Height up to 1 mm. Pitch 1.5 mm.
- **land pattern** — Two rows of three at 1.5 mm pitch and single side ground land 7. Preserve vent access.
- **model reference** — Use package drawing. No exact installed model selected.
- **open questions** — Verify extended and standard layout clearances separately. No verified LGA7 master selected.
- **orientation** — Pin 1 CSB. Solder all contacts. Leave pins 1 and 4 electrically open.
- **package reference** — Metal lid, 0.93 &#x00B1;0.07 mm.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Bosch Sensortec |
| OOMP ID | `electronic_ic_sensor_barometric_pressure_lga_7_bosch_sensortec_bmp180` |
| Type | IC |
| Package / style | lga 7 |
| Outline | 3.8 &#x00D7; 3.6 mm |
| Documented pins | 7 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C |
| Interface supply voltage | 1.62 to 3.6 V |
| Pressure range | 300 to 1100 hPa |
| Supply voltage | 1.8 to 3.6 V |





## Engineering drawings


[![Bosch Sensortec BMP180 digital pressure sensor A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 1.5 mm |
| Length | 3.8 mm |
| Maximum Height | 1 mm |
| Width | 3.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BMP180` |
| JLCPCB | [`C438474`](https://jlcpcb.com/partdetail/C438474) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CSB | no_connect |
| 2 | VDD | power_in |
| 3 | VDDIO | power_in |
| 4 | SDO | no_connect |
| 5 | SCL | input |
| 6 | SDA | bidirectional |
| 7 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Bosch Sensortec BST-BMP180-DS000-09 pp. 2 and 23&#x2013;25. Standard I&#x00B2;C configuration, table 9 and bottom view figure 11.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_barometric_pressure_lga_7_bosch_sensortec_bmp180)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `barometric_pressure` |
| 5 | `lga_7` |
| 14 | `bosch_sensortec` |
| 15 | `bmp180` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_barometric_pressure_lga_7_bosch_sensortec_bmp180)



[Browse this category](../../navigation/electronic/ic/sensor/barometric_pressure/lga_7/bosch_sensortec/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).