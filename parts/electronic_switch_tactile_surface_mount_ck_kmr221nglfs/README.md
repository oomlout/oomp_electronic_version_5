# Switch KMR221NGLFS TACTILE

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/tactile/surface_mount/ck/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3IR71V`** or the three words **focus truly hawk**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Switch KMR221NGLFS TACTILE on the millimetre mat](data/display_render/mat.png) | ![Switch KMR221NGLFS TACTILE studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad KMR2 model matches the C&K datasheet nominal 4.6 mm terminal span, 2.8 mm width, and 1.9 mm height. Black actuator and silver metal shown as in the retained supplier photo; finish is illustrative. No inscription is visible in the retained upper-view supplier photo. Other surfaces and production variants are not established.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Button_Switch_SMD.3dshapes/SW_Push_1P1T_NO_CK_KMR2.step)

Model credit: KiCad contributors. CC-BY-SA-4.0 with KiCad library exception.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — 4.2 &#x00D7; 2.8 mm body, 4.6 mm terminal span. PCB pads 0.9 &#x00D7; 1.0 mm on 4.1 &#x00D7; 1.6 mm centres. Omit the optional ground land.
- **marking** — No fixed package text specified in the drawing. Model appearance is illustrative.
- **model reference** — KiCad SW_Push_1P1T_NO_CK_KMR2, without the optional ground terminal.
- **package reference** — KMR 2, 1.9 mm high, top actuated, without ground terminal. C&K B&#x2013;12.
- **terminals** — Top view. Each horizontal pair is internally common. KiCad uses 1 above and 2 below, four gull-wing leads in all. The two contacts are interchangeable.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | C&K |
| OOMP ID | `electronic_switch_tactile_surface_mount_ck_kmr221nglfs` |
| Type | Switch |
| Package / style | tactile |
| Length &#x00D7; width | 4.2 &#x00D7; 2.8 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact form | SPST normally open, momentary |
| Contact resistance | 100 m&#x03A9; maximum |
| Ground terminal | No |
| Maximum power | 1 VA |
| Mechanical life | 200,000 cycles |
| Operating force | 2.0 &#x00B1;0.5 N |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Rated current | 1 to 50 mA |
| Rated voltage | 20 mV to 32 V DC |
| Travel | 0.25 &#x00B1;0.1 mm |








## Purchasing notes

Selected 2 N standard-current variant. Do not assume force or grounding from KMR2 alone. Original EAGLE layouts include 0.9 mm square and 1 mm square lands. BTN_KMR2_SLIM uses 0.9 &#x00D7; 0.85 mm lands on 4.1 &#x00D7; 1.65 mm centres. No board alias or interchangeability is implied.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.9 mm |
| Length | 4.2 mm |
| Overall Length | 4.6 mm |
| Width | 2.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `KMR221NGLFS` |
| JLCPCB | [`C269272`](https://jlcpcb.com/partdetail/C269272) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Contact A | passive |
| 2 | Contact B | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



C&K KMR 2 series, 8 June 2016. B&#x2013;11 (p. 1) gives the order key and force table. Type 221, standard silver, NG without ground terminal, LFS lead-free silver finish. B&#x2013;12 (p. 2) gives dimensions and land pattern.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_tactile_surface_mount_ck_kmr221nglfs)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `tactile` |
| 4 | `surface_mount` |
| 5 | `ck` |
| 6 | `kmr221nglfs` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_switch_tactile_surface_mount_ck_kmr221nglfs.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_switch_tactile_surface_mount_ck_kmr221nglfs.kicad_mod) |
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
| **Sw push 1p1t no ck kmr2** | — | [STEP](data/kicad_models/Button_Switch_SMD.3dshapes/SW_Push_1P1T_NO_CK_KMR2.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_tactile_surface_mount_ck_kmr221nglfs)



[Browse this category](../../navigation/electronic/switch/tactile/surface_mount/ck/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).