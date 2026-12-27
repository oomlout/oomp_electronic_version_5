# Texas Instruments BQ25185DLHR single-cell linear charger

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/single_cell_linear_battery_charger/wson_10/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`48LPR`** or the three words **hole buyer wall**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Texas Instruments BQ25185DLHR single-cell linear charger on the millimetre mat](data/display_render/mat.png) | ![Texas Instruments BQ25185DLHR single-cell linear charger studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad package shape [2.2, 1.975, 0.8] mm, checked against TI outline p. 29; materials are illustrative. Documented fixed manufacturer code; typography, exact placement and orientation relative to pin one are illustrative. Production-specific characters omitted.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_DFN_QFN.3dshapes/Texas_DLH0010A_WSON-10-1EP_2.2x2mm_P0.4mm_EP0.9x1.5mm.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 2.2 &#x00D7; 2 mm. Height up to 0.8 mm. Pitch 0.4 mm. Exposed pad 1.5 &#x00D7; 0.9 mm.
- **land pattern** — Solder exposed pad 11. Verify thermal connection and power paths against reference layout.
- **marking** — "B185". Package option addendum.
- **marking source** — datsheet.pdf p. 26
- **model reference** — KiCad Package_DFN_QFN.3dshapes/Texas_DLH0010A_WSON-10-1EP_2.2x2mm_P0.4mm_EP0.9x1.5mm.step matches TI DLH0010A outline (datasheet p. 29).
- **open questions** — Marking orientation relative to pin one not yet established; verify actual package photo.
- **orientation** — System output at 1, battery at 2. Pin 4 active low enable. Ground 5.
- **package reference** — DLH WSON.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_power_management_single_cell_linear_battery_charger_wson_10_texas_instruments_bq25185dlhr` |
| Type | IC |
| Package / style | wson 10 |
| Length &#x00D7; width | 2.2 &#x00D7; 2 mm |
| Documented pins | 11 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Cells | 1 |
| Charge current | Up to 1 A subject to thermal limits |
| Input voltage | 3 to 18 V operating |













## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 1.5 mm |
| Exposed Pad Width | 0.9 mm |
| Lead Pitch | 0.4 mm |
| Length | 2.2 mm |
| Maximum Height | 0.8 mm |
| Width | 2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BQ25185DLHR` |
| JLCPCB | [`C19725033`](https://jlcpcb.com/partdetail/C19725033) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SYS | power_out |
| 2 | BAT | passive |
| 3 | STAT2 | open_collector |
| 4 | ~{CE} | input |
| 5 | GND | power_in |
| 6 | TS/MR | bidirectional |
| 7 | ILIM/VSET | bidirectional |
| 8 | ISET | bidirectional |
| 9 | STAT1 | open_collector |
| 10 | IN | power_in |
| 11 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI BQ25185 Chinese edition pp. 1 and 4. DLHR reel p. 28. DLH0010A pp. 29&#x2013;31.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_single_cell_linear_battery_charger_wson_10_texas_instruments_bq25185dlhr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `single_cell_linear_battery_charger` |
| 5 | `wson_10` |
| 14 | `texas_instruments` |
| 15 | `bq25185dlhr` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_single_cell_linear_battery_charger_wson_10_texas_instruments_bq25185dlhr)



[Browse this category](../../navigation/electronic/ic/power_management/single_cell_linear_battery_charger/wson_10/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).