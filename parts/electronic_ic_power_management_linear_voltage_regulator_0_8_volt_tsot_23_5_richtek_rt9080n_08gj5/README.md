# Richtek RT9080N-08GJ5 0.8 V LDO with sense input

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/linear_voltage_regulator_0_8_volt/tsot_23_5/richtek/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`XZNCBI`** or the three words **blouse noise afford**.



![Richtek RT9080N-08GJ5 0.8 V LDO with sense input provisional KiCad model](data/intake_render/mat.png)

Provisional illustration from the selected KiCad model. The text is a scene label, not a verified package marking. [Studio close-up](data/intake_render/render.png) · [Open Blender scene](data/intake_render/scene.blend) · [Render provenance](data/intake_render/manifest.json)




## Drawing and model handoff

- **dimensions** — Body 2.692&#x2013;3.099 &#x00D7; 1.397&#x2013;1.803 mm, span 2.591&#x2013;3.000 mm, height 0.700&#x2013;1.000 mm. Body values use range midpoints. Pitch range 0.838&#x2013;1.041 mm.
- **land pattern** — KiCad thin SOT-23, 0.95 mm pitch. No recommended land diagram on p. 13.
- **model reference** — KiCad TSOT-23-5. Richtek requires a separate marking enquiry.
- **open questions** — No installed exact symbol. Retain separate SNS input.
- **orientation** — Pin 1 VIN, pin 4 SNS must sense the output. Do not use the NC pinout of RT9080.
- **package reference** — J5 thin SOT-23-5. N includes output sense, 08 sets 0.8 V.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Richtek |
| OOMP ID | `electronic_ic_power_management_linear_voltage_regulator_0_8_volt_tsot_23_5_richtek_rt9080n_08gj5` |
| Type | IC |
| Package / style | tsot 23 5 |
| Outline | 2.8955 &#x00D7; 1.6 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Input voltage | 1.2 to 5.5 V |
| Output accuracy | &#x00B1;2% |
| Output current | 600 mA for VIN &#x2265; 2.3 V subject to thermal limits |
| Output voltage | 0.8 V |





## Engineering drawings


[![Richtek RT9080N-08GJ5 0.8 V LDO with sense input A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Green, lead-free J5 package. The older 3.3 V part has a different function on pin 4.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.95 mm |
| Length | 2.8955 mm |
| Maximum Height | 1 mm |
| Overall Width Across Leads | 2.7955 mm |
| Width | 1.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RT9080N-08GJ5` |
| JLCPCB | [`C2909826`](https://jlcpcb.com/partdetail/C2909826) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VIN | power_in |
| 2 | GND | power_in |
| 3 | EN | input |
| 4 | SNS | input |
| 5 | VOUT | power_out |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Richtek DS9080-07 May 2018. Page 1 ordering and features, p. 2 pin functions, p. 13 TSOT outline.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_linear_voltage_regulator_0_8_volt_tsot_23_5_richtek_rt9080n_08gj5)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `linear_voltage_regulator_0_8_volt` |
| 5 | `tsot_23_5` |
| 14 | `richtek` |
| 15 | `rt9080n_08gj5` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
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
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_linear_voltage_regulator_0_8_volt_tsot_23_5_richtek_rt9080n_08gj5.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **A4 engineering sheet** | <img src="data/drawings/a4_300.png" alt="A4 engineering sheet" width="160"> | [SVG](data/drawings/a4.svg) · [PDF](data/drawings/a4.pdf) · [PNG](data/drawings/a4.png) · [Preview](data/drawings/a4_300.png) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Package envelope dimensions** | <img src="data/drawings/dimensions_300.png" alt="Package envelope dimensions" width="160"> | [SVG](data/drawings/dimensions.svg) · [PNG](data/drawings/dimensions.png) · [Preview](data/drawings/dimensions_300.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **PCB pad numbers** | <img src="data/drawings/pad_map_300.png" alt="PCB pad numbers" width="160"> | [SVG](data/drawings/pad_map.svg) · [PNG](data/drawings/pad_map.png) · [Preview](data/drawings/pad_map_300.png) |
| **KiCad footprint coordinates in mm** | — | [CSV](data/drawings/pads.csv) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Front PCB placement** | <img src="data/drawings/placement_300.png" alt="Front PCB placement" width="160"> | [SVG](data/drawings/placement.svg) · [PNG](data/drawings/placement.png) · [Preview](data/drawings/placement_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Manifest** | — | [JSON](data/intake_render/manifest.json) |
| **Mat** | <img src="data/intake_render/mat.png" alt="Mat" width="160"> | [PNG](data/intake_render/mat.png) |
| **Mat manifest** | — | [JSON](data/intake_render/mat_manifest.json) |
| **Mat preview** | <img src="data/intake_render/mat_preview.webp" alt="Mat preview" width="160"> | [WEBP](data/intake_render/mat_preview.webp) |
| **Preview** | <img src="data/intake_render/preview.webp" alt="Preview" width="160"> | [WEBP](data/intake_render/preview.webp) |
| **Render** | <img src="data/intake_render/render.png" alt="Render" width="160"> | [PNG](data/intake_render/render.png) |
| **Scene** | — | [BLEND](data/intake_render/scene.blend) |
| **Tsot-23-5** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/TSOT-23-5.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_linear_voltage_regulator_0_8_volt_tsot_23_5_richtek_rt9080n_08gj5)



[Browse this category](../../navigation/electronic/ic/power_management/linear_voltage_regulator_0_8_volt/tsot_23_5/richtek/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).