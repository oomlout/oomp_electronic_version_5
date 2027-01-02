# ScioSense ENS160-BGLM digital metal oxide gas sensor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/air_quality/lga_9/sciosense/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`UXKMLZ`** or the three words **bid close rifle**.






## Drawing and model handoff

- **dimensions** — Body 3 &#x00D7; 3 mm. Height up to 0.9 mm. Pitch 1.05 mm.
- **land pattern** — 3 &#x00D7; 3 layout, 0.70 mm nominal terminals. Keep the sensing area clear.
- **marking** — "160". Figure 19. Keep sensor aperture clear.
- **marking source** — datsheet.pdf p. 41
- **model reference** — Use package drawing. No exact installed model selected.
- **open questions** — Verify orientation of the 3 &#x00D7; 3 land array before releasing a footprint.
- **orientation** — Pin 1 MOSI and SDA. Centre pad 9 and pad 8 to VSS.
- **package reference** — Nine lands, 0.83 mm nominal height.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | ScioSense |
| OOMP ID | `electronic_ic_sensor_air_quality_lga_9_sciosense_ens160_bglm` |
| Type | IC |
| Package / style | lga 9 |
| Outline | 3 &#x00D7; 3 mm |
| Documented pins | 9 |


## Electrical specifications

| Property | Value |
| --- | --- |
| I2c addresses | 0x52 or 0x53 |
| Interface | I&#x00B2;C or SPI |
| Interface supply voltage | 1.71 to 3.6 V |
| Supply voltage | 1.719 to 1.98 V |





## Engineering drawings


[![ScioSense ENS160-BGLM digital metal oxide gas sensor A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

BGLM is the 500 piece reel. Verify sensor warmup and humidity compensation.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 1.05 mm |
| Length | 3 mm |
| Maximum Height | 0.9 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ENS160-BGLM` |
| JLCPCB | [`C3659288`](https://jlcpcb.com/partdetail/C3659288) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | MOSI/SDA | bidirectional |
| 2 | SCLK/SCL | input |
| 3 | MISO/ADDR | bidirectional |
| 4 | VDD | power_in |
| 5 | VDDIO | power_in |
| 6 | INTn | output |
| 7 | CSn | input |
| 8 | VSS | power_in |
| 9 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ScioSense ENS160 SC-001224-DS-9 v1.3 pp. 5, 7, 40 and 41. BGLM material ID 507870026.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_air_quality_lga_9_sciosense_ens160_bglm)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `air_quality` |
| 5 | `lga_9` |
| 14 | `sciosense` |
| 15 | `ens160_bglm` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_air_quality_lga_9_sciosense_ens160_bglm)



[Browse this category](../../navigation/electronic/ic/sensor/air_quality/lga_9/sciosense/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).