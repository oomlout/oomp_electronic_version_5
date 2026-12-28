# Texas Instruments TMP102AIDRLR digital temperature sensor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/temperature/sot_563/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`35T3B`** or the three words **extra club scan**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Texas Instruments TMP102AIDRLR digital temperature sensor on the millimetre mat](data/display_render/mat.png) | ![Texas Instruments TMP102AIDRLR digital temperature sensor studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad SOT-563 model is 1.6 x 1.6 mm in plan; its 0.63 mm height scaled to 0.55 mm to stay within TI DRL package maximum 0.6 mm. Finish illustrative. CBZ and pin-end line follow the TI diagram; font, line dimensions and finish are illustrative. The retained KiCad recessed index is illustrative and its exact appearance is unverified. Variable production codes omitted.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_TO_SOT_SMD.3dshapes/SOT-563.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 1.6 &#x00D7; 1.2 mm. Height up to 0.6 mm. Pitch 0.5 mm. Typical lead span 1.6 mm.
- **land pattern** — Use DRL 0.50 mm pitch land layout.
- **marking** — "CBZ". DRL package.
- **marking source** — datsheet.pdf p. 26
- **model reference** — Package_TO_SOT_SMD:SOT-563
- **orientation** — Pin 1 clock. ADD0 at 4.
- **package reference** — DRL SOT563.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_sensor_temperature_sot_563_texas_instruments_tmp102aidrlr` |
| Type | IC |
| Package / style | sot 563 |
| Length &#x00D7; width | 1.6 &#x00D7; 1.2 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C / SMBus |
| Resolution | 12 bits |
| Supply voltage | 1.4 to 3.6 V |













## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.5 mm |
| Length | 1.6 mm |
| Maximum Height | 0.6 mm |
| Overall Width Across Leads | 1.6 mm |
| Width | 1.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TMP102AIDRLR` |
| JLCPCB | [`C99269`](https://jlcpcb.com/partdetail/C99269) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SCL | input |
| 2 | GND | power_in |
| 3 | ALERT | open_collector |
| 4 | ADD0 | input |
| 5 | V+ | power_in |
| 6 | SDA | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI TMP102 p. 3 pin layout and p. 30 DRL0006A package.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_temperature_sot_563_texas_instruments_tmp102aidrlr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `temperature` |
| 5 | `sot_563` |
| 14 | `texas_instruments` |
| 15 | `tmp102aidrlr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_temperature_sot_563_texas_instruments_tmp102aidrlr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_temperature_sot_563_texas_instruments_tmp102aidrlr.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Sot-563** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-563.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_temperature_sot_563_texas_instruments_tmp102aidrlr)



[Browse this category](../../navigation/electronic/ic/sensor/temperature/sot_563/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).