# Torex XC6222B331MR-G 3.3 V 700 mA low-dropout regulator

[Catalogue](../../navigation/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5TL0U`** or the three words **news pistol method**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Torex XC6222B331MR-G 3.3 V 700 mA low-dropout regulator on the millimetre mat](data/display_render/mat.png) | ![Torex XC6222B331MR-G 3.3 V 700 mA low-dropout regulator studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad package illustration. The materials and finish are illustrative. Model height adjusted to 1.3 mm for display. NL3 plus two lot positions. N for series, L for B variant and range, 3 for 3.3 V. Typography and placement are illustrative. Variable codes are omitted.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_TO_SOT_SMD.3dshapes/SOT-23-5.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 2.90 &#x00D7; 1.60 mm, 2.80 mm span, pitch 0.95 mm and height 1.30 mm maximum.
- **land pattern** — Original SOT23-5 sample uses 0.55 &#x00D7; 1.20 mm pads on 2.60 mm row centres.
- **marking** — NL3 plus two lot positions. N for series, L for B variant and range, 3 for 3.3 V.
- **model reference** — KiCad SOT-23-5. Verify height for clearance.
- **orientation** — Top view with three leads below, VIN on lower left, VSS centre and CE to right. Pin 4 NC, 5 VOUT. No verified KiCad symbol.
- **package reference** — MR-G selects SOT-25.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Torex |
| OOMP ID | `electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_torex_xc6222b331mr_g` |
| Type | IC |
| Package / style | sot 23 5 |
| Length &#x00D7; width | 2.9 &#x00D7; 1.6 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Enable | Active high without pull-down, output auto-discharge |
| Input voltage | 1.7 to 6.0 V device range, allow headroom for regulation |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Output current | 700 mA maximum subject to thermal limits |
| Output voltage | 3.3 V &#x00B1;1% |








## Purchasing notes

3000 per reel. Use the SOT-25 column of the shared sheet. Do not use the PR-G pinout.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.95 mm |
| Length | 2.9 mm |
| Maximum Height | 1.3 mm |
| Overall Width Across Leads | 2.8 mm |
| Width | 1.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `XC6222B331MR-G` |
| JLCPCB | [`C42429391`](https://jlcpcb.com/partdetail/C42429391) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VIN | power_in |
| 2 | VSS | power_in |
| 3 | CE | input |
| 4 | NC | no_connect |
| 5 | VOUT | power_out |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Torex XC6222 ETR0344-005a family sheet via C3747687. See pp. 1&#x2013;2 for ratings, pin assignment and ordering key B + 33 + 1 + MR-G, p. 21 outline and p. 25 marking. C42429391 lists the exact order.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_torex_xc6222b331mr_g)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `linear_voltage_regulator_3_3_volt` |
| 5 | `sot_23_5` |
| 14 | `torex` |
| 15 | `xc6222b331mr_g` |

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
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_torex_xc6222b331mr_g.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_torex_xc6222b331mr_g)




---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).