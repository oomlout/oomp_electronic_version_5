# onsemi FAN5333BSX boost LED driver with 30 V switch

[Catalogue](../../navigation/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`303JO`** or the three words **erupt police boring**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![onsemi FAN5333BSX boost LED driver with 30 V switch on the millimetre mat](data/display_render/mat.png) | ![onsemi FAN5333BSX boost LED driver with 30 V switch studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad package illustration. The materials and finish are illustrative. Model height adjusted to 1.45 mm for display. 33B with variable date code M. Typography and placement are illustrative. Variable codes are omitted.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_TO_SOT_SMD.3dshapes/SOT-23-5.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — 2.90 &#x00D7; 1.60 mm body, 2.80 mm lead span, height 0.90&#x2013;1.45 mm, pitch 0.95 mm.
- **land pattern** — SOT23-5@1 sample has 0.55 &#x00D7; 1.20 mm lands at 2.60 mm row spacing. No installed FAN5333B symbol.
- **marking** — 33B with variable date code M.
- **model reference** — Generic KiCad SOT-23-5.
- **orientation** — Lower row from index is SW, GND, FB. Upper right pin 4 shutdown, high enables. Upper left pin 5 input supply.
- **package reference** — SOT-23, five leads, case 527AH.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | onsemi |
| OOMP ID | `electronic_ic_driver_boost_led_driver_sot_23_5_onsemi_fan5333bsx` |
| Type | IC |
| Package / style | sot 23 5 |
| Length &#x00D7; width | 2.9 &#x00D7; 1.6 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Feedback voltage | 315 mV |
| Input voltage | 1.8 to 5.5 V |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Switch current | 1.5 A peak typical limit |
| Switching frequency | 1.5 MHz |








## Purchasing notes

3000 per reel. FAN5333A uses a different feedback threshold.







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
| Manufacturer part number | `FAN5333BSX` |
| JLCPCB | [`C457660`](https://jlcpcb.com/partdetail/C457660) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SW | passive |
| 2 | GND | power_in |
| 3 | FB | input |
| 4 | ~{SHDN} | input |
| 5 | VIN | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



onsemi FAN5333B/D Rev. 2, February 2022. Order and code p. 1, pin functions p. 2, operating range p. 3, case 527AH issue A p. 9.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_boost_led_driver_sot_23_5_onsemi_fan5333bsx)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `boost_led_driver` |
| 5 | `sot_23_5` |
| 14 | `onsemi` |
| 15 | `fan5333bsx` |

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
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_boost_led_driver_sot_23_5_onsemi_fan5333bsx.kicad_mod) |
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
| **Sot-23-5** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-23-5.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_boost_led_driver_sot_23_5_onsemi_fan5333bsx)




---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).