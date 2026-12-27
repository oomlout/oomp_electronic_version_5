# Microchip 24LC02BT-I/OT 2 Kbit I&#x00B2;C EEPROM

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/memory/serial_eeprom_2_kilobit/sot_23_5/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`825N4`** or the three words **soldier mass claw**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Microchip 24LC02BT-I/OT 2 Kbit I&#x00B2;C EEPROM on the millimetre mat](data/display_render/mat.png) | ![Microchip 24LC02BT-I/OT 2 Kbit I&#x00B2;C EEPROM studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad package illustration. Materials and finish are illustrative. Model height adjusted to 1.45 mm for display. "M2". Industrial SOT-23 M2NN. Omit trace characters NN. Typography and placement are illustrative. Variable codes are omitted. Orientation follows the one-line marking example on datasheet p. 15; pin-indicator appearance is illustrative.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_TO_SOT_SMD.3dshapes/SOT-23-5.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 2.9 &#x00D7; 1.6 mm. Height up to 1.45 mm. Pitch 0.95 mm. Typical lead span 2.8 mm.
- **land pattern** — Verify SOT23-5 land pattern against OT package.
- **marking** — "M2". Industrial SOT-23 M2NN. Omit trace characters NN.
- **marking source** — datsheet.pdf p. 16
- **model reference** — Package_TO_SOT_SMD:SOT-23-5
- **open questions** — No verified five-pin master symbol selected. Dimensions based on nominal SOT-23-5 geometry.
- **orientation** — Pin 1 SCL by index. VCC pin 4 and WP pin 5.
- **package reference** — OT five-lead SOT-23.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_memory_serial_eeprom_2_kilobit_sot_23_5_microchip_24lc02bt_i_ot` |
| Type | IC |
| Package / style | sot 23 5 |
| Length &#x00D7; width | 2.9 &#x00D7; 1.6 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Capacity | 256 &#x00D7; 8 bits |
| Interface | I&#x00B2;C up to 400 kHz |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Page size | 8 bytes |
| Supply voltage | 2.5 to 5.5 V |








## Purchasing notes

Tape and reel industrial.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.95 mm |
| Length | 2.9 mm |
| Maximum Height | 1.45 mm |
| Overall Width Across Leads | 2.8 mm |
| Width | 1.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `24LC02BT-I/OT` |
| JLCPCB | [`C2655410`](https://jlcpcb.com/partdetail/C2655410) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SCL | input |
| 2 | VSS | power_in |
| 3 | SDA | bidirectional |
| 4 | VCC | power_in |
| 5 | WP | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS20001709L pp. 1 and 6 OT pinout and device limits, pp. 15&#x2013;16 package identification, p. 44 ordering.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_memory_serial_eeprom_2_kilobit_sot_23_5_microchip_24lc02bt_i_ot)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `memory` |
| 4 | `serial_eeprom_2_kilobit` |
| 5 | `sot_23_5` |
| 14 | `microchip` |
| 15 | `24lc02bt_i_ot` |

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
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_memory_serial_eeprom_2_kilobit_sot_23_5_microchip_24lc02bt_i_ot.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Sot-23-5** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-23-5.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_memory_serial_eeprom_2_kilobit_sot_23_5_microchip_24lc02bt_i_ot)



[Browse this category](../../navigation/electronic/ic/memory/serial_eeprom_2_kilobit/sot_23_5/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).