# MEMSIC MMC5983MA three-axis magnetic sensor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/three_axis_magnetometer/lga_16/memsic/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8IBD7`** or the three words **sure motion success**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![MEMSIC MMC5983MA three-axis magnetic sensor on the millimetre mat](data/display_render/mat.png) | ![MEMSIC MMC5983MA three-axis magnetic sensor studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

Procedural 3 x 3 x 1 mm LGA16 with 0.5 mm pitch based on MEMSIC Rev. A p. 20. Pad thickness, index size, body construction and finish are illustrative. Fixed 5983 with pin-one dot upper right follows pp. 9, 20. Lot omitted; font and finish illustrative.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://jlc-prod-smt.oss-eu-central-1.aliyuncs.com/smtDataManualFile/8588884711872090112-C404329.pdf)

Model credit: Procedural model generated in this repository. Project source; procedural display geometry.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 3 &#x00D7; 3 mm. Height 1 mm without specified limits. Pitch 0.5 mm.
- **land pattern** — 0.45 &#x00D7; 0.30 mm lands on 2.55 mm row centres. Rotate master 90 degrees clockwise for page 20 top-view axes.
- **marking** — "5983". Omit lot code below. Preserve pin 1 dot.
- **marking source** — datsheet.pdf p. 9
- **model reference** — Package_LGA:LGA-16_3x3mm_P0.5mm
- **open questions** — Height tolerance unspecified. Verify the sensor frame with board orientation after rotation.
- **orientation** — Pin 1 upper right on top edge in MEMSIC view. Pin 10 needs SET/RESET capacitor.
- **package reference** — LGA16 four contacts per side.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | MEMSIC |
| OOMP ID | `electronic_ic_sensor_three_axis_magnetometer_lga_16_memsic_mmc5983ma` |
| Type | IC |
| Package / style | lga 16 |
| Length &#x00D7; width | 3 &#x00D7; 3 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| I2c address | 0x30 |
| Interface | I&#x00B2;C or SPI |
| Range | &#x00B1;8 G |
| Resolution | 18 bits |
| Supply voltage | 2.8 to 3.6 V |













## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1 mm |
| Lead Pitch | 0.5 mm |
| Length | 3 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MMC5983MA` |
| JLCPCB | [`C404329`](https://jlcpcb.com/partdetail/C404329) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SCL/SPI_SCK | input |
| 2 | VDD | power_in |
| 3 | NC | no_connect |
| 4 | SPI_CS | input |
| 5 | SPI_SDO | output |
| 6 | NC | no_connect |
| 7 | NC | no_connect |
| 8 | NC | no_connect |
| 9 | GND | power_in |
| 10 | CAP | passive |
| 11 | GND | power_in |
| 12 | NC | no_connect |
| 13 | VDDIO | power_in |
| 14 | NC | no_connect |
| 15 | INT | output |
| 16 | SDA/SPI_SDI | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf)



MEMSIC MMC5983MA Rev. A pp. 1&#x2013;2, 9 and 20. Height 1.00 mm shown without limits. Treat as drawing value.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_three_axis_magnetometer_lga_16_memsic_mmc5983ma)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `three_axis_magnetometer` |
| 5 | `lga_16` |
| 14 | `memsic` |
| 15 | `mmc5983ma` |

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
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_three_axis_magnetometer_lga_16_memsic_mmc5983ma.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Lga-16 3x3mm p0.5mm** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/LGA-16_3x3mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_three_axis_magnetometer_lga_16_memsic_mmc5983ma)



[Browse this category](../../navigation/electronic/ic/sensor/three_axis_magnetometer/lga_16/memsic/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).