# Microchip 23K256-I/SN 256 Kbit SPI SRAM

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/memory/serial_sram_256_kilobit/soic_8/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8ED8W`** or the three words **struggle behind bone**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Microchip 23K256-I/SN 256 Kbit SPI SRAM on the millimetre mat](data/display_render/mat.png) | ![Microchip 23K256-I/SN 256 Kbit SPI SRAM studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad package illustration. Materials and finish are illustrative. Marking layout follows the manufacturer example; font, symbol size, white KiCad index and finish are illustrative.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_SO.3dshapes/SOIC-8_3.9x4.9mm_P1.27mm.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 4.9 &#x00D7; 3.9 mm. Height up to 1.75 mm. Pitch 1.27 mm. Typical lead span 6 mm.
- **land pattern** — Microchip C04-2057A recommends 0.60 &#x00D7; 1.55 mm lands, 5.40 mm row spacing.
- **marking** — "23K256I\nSN". Industrial temperature SOIC example. Omit variable fields.
- **marking source** — datsheet.pdf p. 14
- **model reference** — Package_SO:SOIC-8_3.9x4.9mm_P1.27mm
- **open questions** — No exact master symbol found. The 23AA02M master has SIO2 on pin 3 instead of NC.
- **orientation** — Pin 1 active-low CS by index, pin 3 NC, pin 7 active-low HOLD.
- **package reference** — SN, narrow 3.90 mm plastic SOIC.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn` |
| Type | IC |
| Package / style | soic 8 |
| Length &#x00D7; width | 4.9 &#x00D7; 3.9 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Capacity | 32,768 &#x00D7; 8 bits |
| Interface | SPI up to 20 MHz |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Page size | 32 bytes |
| Supply voltage | 2.7 to 3.6 V |








## Purchasing notes

Industrial SN package.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 1.27 mm |
| Length | 4.9 mm |
| Maximum Height | 1.75 mm |
| Overall Width Across Leads | 6 mm |
| Width | 3.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `23K256-I/SN` |
| JLCPCB | [`C219986`](https://jlcpcb.com/partdetail/C219986) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{CS} | input |
| 2 | SO | tri_state |
| 3 | NC | no_connect |
| 4 | VSS | power_in |
| 5 | SI | input |
| 6 | SCK | input |
| 7 | ~{HOLD} | input |
| 8 | VCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS22100F, p. 1 device selection and pinout, p. 13 pin descriptions, pp. 16&#x2013;18 SN dimensions and lands, p. 25 order code.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `memory` |
| 4 | `serial_sram_256_kilobit` |
| 5 | `soic_8` |
| 14 | `microchip` |
| 15 | `23k256_i_sn` |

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
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Soic-8 3.9x4.9mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-8_3.9x4.9mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn)



[Browse this category](../../navigation/electronic/ic/memory/serial_sram_256_kilobit/soic_8/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).