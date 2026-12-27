# Texas Instruments PCA9306DCUR dual bidirectional I2C level translator

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/bidirectional_i2c_level_translator/vssop_8/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`FCOL`** or the three words **april hurry forum**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Texas Instruments PCA9306DCUR dual bidirectional I2C level translator on the millimetre mat](data/display_render/mat.png) | ![Texas Instruments PCA9306DCUR dual bidirectional I2C level translator studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

Illustrative KiCad VSSOP-8, 3.1 x 2.0 x 0.85 mm overall. TI DCU drawing permits 3.0&#x2013;3.2 x 1.9&#x2013;2.1 mm and 0.9 mm maximum height. Materials illustrative. 29O4 is one of four manufacturer-listed alternatives, not the only valid marking. Typeface, placement, and orientation relative to pin one are illustrative; lot information is omitted.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_SO.3dshapes/VSSOP-8_2.3x2mm_P0.5mm.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — 2.0 &#x00D7; 2.3 mm body, 3.0&#x2013;3.2 mm span, 0.9 mm maximum height and 0.5 mm pitch.
- **land pattern** — TI recommends 0.85 &#x00D7; 0.30 mm lands at 3.10 mm row spacing. VSSOP_8PIN uses 0.80 &#x00D7; 0.30 mm at the same spacing.
- **marking** — "29O4". Third character is capital O. Other valid markings are 7BDP, 7BDS and 7BDY.
- **marking source** — datsheet.pdf p. 24
- **model reference** — KiCad VSSOP-8, 0.5 mm pitch.
- **orientation** — Pin 1 GND at index, 8 EN opposite. Low side SCL1/SDA1 on 3/4.
- **package reference** — 8 pin VSSOP, TI DCU0008A 4225266/A.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur` |
| Type | IC |
| Package / style | vssop 8 |
| Length &#x00D7; width | 2 &#x00D7; 2.3 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | Two bidirectional I2C / SMBus channels |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Reference voltage | 1.2 V to 3.3 V low side, 1.8 V to 5 V high side per valid pairs on p. 1 |








## Purchasing notes

3000 per reel. Board DC and DC-1 names are package leads only. They do not identify a supplier.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.5 mm |
| Length | 2 mm |
| Maximum Height | 0.9 mm |
| Overall Width Across Leads | 3.1 mm |
| Width | 2.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PCA9306DCUR` |
| JLCPCB | [`C33196`](https://jlcpcb.com/partdetail/C33196) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | VREF1 | power_in |
| 3 | SCL1 | bidirectional |
| 4 | SDA1 | bidirectional |
| 5 | SDA2 | bidirectional |
| 6 | SCL2 | bidirectional |
| 7 | VREF2 | power_in |
| 8 | EN | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI PCA9306, Chinese edition. DCU pinout p. 4 Fig. 5-2, ordering p. 24 (15 July 2026), DCU0008A drawing and example lands pp. 31&#x2013;33.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `bidirectional_i2c_level_translator` |
| 5 | `vssop_8` |
| 14 | `texas_instruments` |
| 15 | `pca9306dcur` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Manifest** | — | [JSON](data/intake_render/manifest.json) |
| **Mat** | <img src="data/intake_render/mat.png" alt="Mat" width="160"> | [PNG](data/intake_render/mat.png) |
| **Mat manifest** | — | [JSON](data/intake_render/mat_manifest.json) |
| **Mat preview** | <img src="data/intake_render/mat_preview.webp" alt="Mat preview" width="160"> | [WEBP](data/intake_render/mat_preview.webp) |
| **Preview** | <img src="data/intake_render/preview.webp" alt="Preview" width="160"> | [WEBP](data/intake_render/preview.webp) |
| **Render** | <img src="data/intake_render/render.png" alt="Render" width="160"> | [PNG](data/intake_render/render.png) |
| **Scene** | — | [BLEND](data/intake_render/scene.blend) |
| **Vssop-8 2.3x2mm p0.5mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/VSSOP-8_2.3x2mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur)



[Browse this category](../../navigation/electronic/ic/interface/bidirectional_i2c_level_translator/vssop_8/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).