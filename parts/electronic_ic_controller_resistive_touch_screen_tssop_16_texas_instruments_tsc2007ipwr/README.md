# Texas Instruments TSC2007IPWR four-wire touchscreen controller

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/controller/resistive_touch_screen/tssop_16/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8WUH5`** or the three words **tongue false gesture**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Texas Instruments TSC2007IPWR four-wire touchscreen controller on the millimetre mat](data/display_render/mat.png) | ![Texas Instruments TSC2007IPWR four-wire touchscreen controller studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad package illustration. Materials and finish are illustrative. "TSC2007". PW package. Typography and placement are illustrative. Variable codes are omitted.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_SO.3dshapes/TSSOP-16_4.4x5mm_P0.65mm.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 5 &#x00D7; 4.4 mm. Height up to 1.2 mm. Pitch 0.65 mm. Typical lead span 6.4 mm.
- **land pattern** — Use PW land example. Check NC at 7, 8, 9 and 15.
- **marking** — "TSC2007". PW package.
- **marking source** — datsheet.pdf p. 35
- **model reference** — Package_SO:TSSOP-16_4.4x5mm_P0.65mm
- **orientation** — Pin 1 VDD/REF, AUX 16.
- **package reference** — PW TSSOP16.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_controller_resistive_touch_screen_tssop_16_texas_instruments_tsc2007ipwr` |
| Type | IC |
| Package / style | tssop 16 |
| Length &#x00D7; width | 5 &#x00D7; 4.4 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C |
| Resolution | 12 bits |
| Supply voltage | 1.2 to 3.6 V |













## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.65 mm |
| Length | 5 mm |
| Maximum Height | 1.2 mm |
| Overall Width Across Leads | 6.4 mm |
| Width | 4.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TSC2007IPWR` |
| JLCPCB | [`C38398`](https://jlcpcb.com/partdetail/C38398) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD/REF | power_in |
| 2 | X+ | input |
| 3 | Y+ | input |
| 4 | X- | input |
| 5 | Y- | input |
| 6 | GND | power_in |
| 7 | NC | no_connect |
| 8 | NC | no_connect |
| 9 | NC | no_connect |
| 10 | ~{PENIRQ} | open_collector |
| 11 | SDA | bidirectional |
| 12 | SCL | bidirectional |
| 13 | A1 | input |
| 14 | A0 | input |
| 15 | NC | no_connect |
| 16 | AUX | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI TSC2007 p. 5 PW pins, p. 40 PW0016A.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_controller_resistive_touch_screen_tssop_16_texas_instruments_tsc2007ipwr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `controller` |
| 4 | `resistive_touch_screen` |
| 5 | `tssop_16` |
| 14 | `texas_instruments` |
| 15 | `tsc2007ipwr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_controller_resistive_touch_screen_tssop_16_texas_instruments_tsc2007ipwr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_controller_resistive_touch_screen_tssop_16_texas_instruments_tsc2007ipwr.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Tssop-16 4.4x5mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/TSSOP-16_4.4x5mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_controller_resistive_touch_screen_tssop_16_texas_instruments_tsc2007ipwr)



[Browse this category](../../navigation/electronic/ic/controller/resistive_touch_screen/tssop_16/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).