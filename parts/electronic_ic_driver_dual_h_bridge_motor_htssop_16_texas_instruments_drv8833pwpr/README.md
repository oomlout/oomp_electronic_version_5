# Texas Instruments DRV8833PWPR dual H-bridge driver

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/dual_h_bridge_motor/htssop_16/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5CYVG`** or the three words **maximum afford crack**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Texas Instruments DRV8833PWPR dual H-bridge driver on the millimetre mat](data/display_render/mat.png) | ![Texas Instruments DRV8833PWPR dual H-bridge driver studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

Display-only KiCad HTSSOP-16: nominal body and leads match PWP0016C. Its approximately 2.51 x 2.41 mm exposed pad is slightly larger than the TI drawing maximum 2.46 x 2.31 mm; underside and details are illustrative, not manufacturing CAD. TI documents DRV8833 for DRV8833PWPR. Relative orientation, font and placement are illustrative; logo and variable lot codes omitted.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_SO.3dshapes/HTSSOP-16-1EP_4.4x5mm_P0.65mm_EP3.4x5mm.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 5 &#x00D7; 4.4 mm. Height up to 1.2 mm. Pitch 0.65 mm. Typical lead span 6.4 mm.
- **land pattern** — Exposed metal up to 2.46 &#x00D7; 2.31 mm, down to 1.75 mm square. KiCad uses larger copper under mask. Verify thermal via fill and paste.
- **marking** — "DRV8833". PWP package. Omit trace fields.
- **marking source** — datsheet.pdf p. 18
- **model reference** — Package_SO:HTSSOP-16-1EP_4.4x5mm_P0.65mm_EP3.4x5mm_Mask2.46x2.31mm_ThermalVias
- **orientation** — Pin 1 active-low sleep, pin 8 active-low fault, ground 13 and 17.
- **package reference** — PWP0016C PowerPAD.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_driver_dual_h_bridge_motor_htssop_16_texas_instruments_drv8833pwpr` |
| Type | IC |
| Package / style | htssop 16 |
| Length &#x00D7; width | 5 &#x00D7; 4.4 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Drive current | Up to 1.5 A RMS per bridge for PWP under specified cooling |
| Motor supply | 2.7 to 10.8 V |
| Peak current | 2 A per bridge |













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
| Manufacturer part number | `DRV8833PWPR` |
| JLCPCB | [`C50506`](https://jlcpcb.com/partdetail/C50506) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{SLEEP} | input |
| 2 | AOUT1 | power_out |
| 3 | AISEN | bidirectional |
| 4 | AOUT2 | power_out |
| 5 | BOUT2 | power_out |
| 6 | BISEN | bidirectional |
| 7 | BOUT1 | power_out |
| 8 | ~{FAULT} | open_collector |
| 9 | BIN1 | input |
| 10 | BIN2 | input |
| 11 | VCP | bidirectional |
| 12 | VM | power_in |
| 13 | GND | power_in |
| 14 | VINT | power_in |
| 15 | AIN2 | input |
| 16 | AIN1 | input |
| 17 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI DRV8833 pp. 1 and 3 PWP pin map and drive limits. PWP0016C pp. 26&#x2013;28 outline and thermal lands.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_dual_h_bridge_motor_htssop_16_texas_instruments_drv8833pwpr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `dual_h_bridge_motor` |
| 5 | `htssop_16` |
| 14 | `texas_instruments` |
| 15 | `drv8833pwpr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_dual_h_bridge_motor_htssop_16_texas_instruments_drv8833pwpr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_dual_h_bridge_motor_htssop_16_texas_instruments_drv8833pwpr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_dual_h_bridge_motor_htssop_16_texas_instruments_drv8833pwpr)



[Browse this category](../../navigation/electronic/ic/driver/dual_h_bridge_motor/htssop_16/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).