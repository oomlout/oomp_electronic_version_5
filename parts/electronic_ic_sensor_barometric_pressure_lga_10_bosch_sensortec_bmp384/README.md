# Bosch Sensortec BMP384 barometric pressure sensor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/barometric_pressure/lga_10/bosch_sensortec/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3OKGV`** or the three words **fury agent upset**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Bosch Sensortec BMP384 barometric pressure sensor on the millimetre mat](data/display_render/mat.png) | ![Bosch Sensortec BMP384 barometric pressure sensor studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

Display-only nominal BMP384 2 mm package and central port; ring size, cavity and finish are illustrative, not fabrication geometry. Top-side trace characters omitted because they vary; pin-one ring and port follow Bosch diagram. Rear product code P is outside this view.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://jlc-prod-smt.oss-eu-central-1.aliyuncs.com/smtDataManualFile/8600662719104638976-C5577555.pdf)

Model credit: Procedural model generated in this repository. Project source; procedural display geometry.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 2 &#x00D7; 2 mm. Height up to 1 mm. Pitch 0.5 mm.
- **land pattern** — Use bottom-view contacts with 0.50 and 0.515 mm offsets per Fig. 26. Verify mixed contact orientations before PCB use.
- **marking** — Omit top text. Trace information on top. P belongs on the rear only. Preserve vent.
- **marking source** — datsheet.pdf p. 49
- **model reference** — Use package drawing. No exact installed model selected.
- **orientation** — Pin 1 top right in top view. VDDIO at 1, VDD at 10. Keep vent uncovered.
- **package reference** — LGA10 0.95 mm nominal height.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Bosch Sensortec |
| OOMP ID | `electronic_ic_sensor_barometric_pressure_lga_10_bosch_sensortec_bmp384` |
| Type | IC |
| Package / style | lga 10 |
| Length &#x00D7; width | 2 &#x00D7; 2 mm |
| Documented pins | 10 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C or SPI |
| Interface voltage | 1.2 to 3.6 V |
| Pressure range | 300 to 1250 hPa |
| Supply voltage | 1.65 to 3.6 V |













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
| Manufacturer part number | `BMP384` |
| JLCPCB | [`C5577555`](https://jlcpcb.com/partdetail/C5577555) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDDIO | power_in |
| 2 | SCK | input |
| 3 | VSS | power_in |
| 4 | SDI | bidirectional |
| 5 | SDO | bidirectional |
| 6 | CSB | input |
| 7 | INT | output |
| 8 | VSS | power_in |
| 9 | VSS | power_in |
| 10 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



BST-BMP384-DS003-11 pp. 6, 45 and 48. See Table 50 and Fig. 26.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_barometric_pressure_lga_10_bosch_sensortec_bmp384)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `barometric_pressure` |
| 5 | `lga_10` |
| 14 | `bosch_sensortec` |
| 15 | `bmp384` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_barometric_pressure_lga_10_bosch_sensortec_bmp384)



[Browse this category](../../navigation/electronic/ic/sensor/barometric_pressure/lga_10/bosch_sensortec/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).