# Aosong AHT20 humidity and temperature sensor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/smd_6/aosong/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4LL33D`** or the three words **invest avocado useless**.






## Drawing and model handoff

- **dimensions** — Body 3 &#x00D7; 3 mm. Height up to 1.2 mm. Pitch 1 mm.
- **land pattern** — Six contacts 0.55 &#x00D7; 0.40 mm on 2 mm rows. Avoid routing and copper below sensor. Keep port open.
- **marking** — "AHT20". Drawing shows product identifier. Omit variable trace code.
- **marking source** — datsheet.pdf p. 1
- **model reference** — Use package drawing. No exact installed model selected.
- **orientation** — Upper left pin 1 NC, leave 6 open too. SCL 3 and SDA 4.
- **package reference** — 3 mm square base. 2.8 mm cap. Height 1 mm nominal.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Aosong |
| OOMP ID | `electronic_ic_sensor_humidity_temperature_smd_6_aosong_aht20` |
| Type | IC |
| Package / style | smd 6 |
| Outline | 3 &#x00D7; 3 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C |
| Supply voltage | 2.2 to 5.5 V |
| Typical humidity accuracy | &#x00B1;2 %RH |
| Typical temperature accuracy | &#x00B1;0.3 &#x00B0;C |





## Engineering drawings


[![Aosong AHT20 humidity and temperature sensor A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 1 mm |
| Length | 3 mm |
| Maximum Height | 1.2 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AHT20` |
| JLCPCB | [`C2757850`](https://jlcpcb.com/partdetail/C2757850) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC | no_connect |
| 2 | VDD | power_in |
| 3 | SCL | bidirectional |
| 4 | SDA | bidirectional |
| 5 | GND | power_in |
| 6 | NC | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Aosong AHT20 July 2024 Chinese manual pp. 1&#x2013;3 drawing and ratings. Pages 7&#x2013;8 placement, pin table and application.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_humidity_temperature_smd_6_aosong_aht20)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `humidity_temperature` |
| 5 | `smd_6` |
| 14 | `aosong` |
| 15 | `aht20` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_humidity_temperature_smd_6_aosong_aht20)



[Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/smd_6/aosong/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).