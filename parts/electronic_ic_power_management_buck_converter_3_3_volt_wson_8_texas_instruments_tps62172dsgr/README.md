# Texas Instruments TPS62172DSGR fixed 3.3 V step-down regulator

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/buck_converter_3_3_volt/wson_8/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`X7KL`** or the three words **bless caution group**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Texas Instruments TPS62172DSGR fixed 3.3 V step-down regulator on the millimetre mat](data/display_render/mat.png) | ![Texas Instruments TPS62172DSGR fixed 3.3 V step-down regulator studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad package shape [2, 1.98, 0.82] mm, checked against TI outline p. 38; materials are illustrative. Height scaled to 0.75 mm to meet drawing. Documented fixed manufacturer code; typography, exact placement and orientation relative to pin one are illustrative. Production-specific characters omitted.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_SON.3dshapes/WSON-8-1EP_2x2mm_P0.5mm_EP0.9x1.6mm.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 2 &#x00D7; 2 mm. Height up to 0.8 mm. Pitch 0.5 mm. Exposed pad 1.6 &#x00D7; 0.9 mm.
- **land pattern** — Solder exposed ground pad and verify thermal via and stencil layout.
- **marking** — "QUG". Package option addendum.
- **marking source** — datsheet.pdf p. 33
- **model reference** — Package_SON:Texas_DSG0008A_WSON-8-1EP_2x2mm_P0.5mm_EP0.9x1.6mm_ThermalVias
- **orientation** — Pin 1 PGND. Use fixed version feedback instructions.
- **package reference** — DSG WSON8.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_power_management_buck_converter_3_3_volt_wson_8_texas_instruments_tps62172dsgr` |
| Type | IC |
| Package / style | wson 8 |
| Length &#x00D7; width | 2 &#x00D7; 2 mm |
| Documented pins | 9 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Input voltage | 3 to 17 V |
| Output current | 500 mA |
| Output voltage | 3.3 V |













## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 1.6 mm |
| Exposed Pad Width | 0.9 mm |
| Lead Pitch | 0.5 mm |
| Length | 2 mm |
| Maximum Height | 0.8 mm |
| Width | 2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TPS62172DSGR` |
| JLCPCB | [`C59873`](https://jlcpcb.com/partdetail/C59873) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PGND | power_in |
| 2 | VIN | power_in |
| 3 | EN | input |
| 4 | AGND | power_in |
| 5 | FB | input |
| 6 | VOS | input |
| 7 | SW | output |
| 8 | PG | open_collector |
| 9 | PAD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI ZHCS111E p. 3 fixed option and terminals, p. 30 DSG0008A.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_buck_converter_3_3_volt_wson_8_texas_instruments_tps62172dsgr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `buck_converter_3_3_volt` |
| 5 | `wson_8` |
| 14 | `texas_instruments` |
| 15 | `tps62172dsgr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_buck_converter_3_3_volt_wson_8_texas_instruments_tps62172dsgr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_buck_converter_3_3_volt_wson_8_texas_instruments_tps62172dsgr.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_buck_converter_3_3_volt_wson_8_texas_instruments_tps62172dsgr)



[Browse this category](../../navigation/electronic/ic/power_management/buck_converter_3_3_volt/wson_8/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).