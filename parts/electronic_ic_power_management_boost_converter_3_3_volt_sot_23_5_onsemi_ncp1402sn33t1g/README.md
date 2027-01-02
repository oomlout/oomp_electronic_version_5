# onsemi NCP1402SN33T1G 3.3 V PFM boost regulator, SOT-23-5

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/boost_converter_3_3_volt/sot_23_5/onsemi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`59C9ZE`** or the three words **man forest zoo**.






## Drawing and model handoff

- **assembly** — Check achievable load current against input voltage and efficiency curves. Use the external Schottky and inductor. Do not interpret the headline 200 mA at 2 V in and 3 V out as guaranteed here.
- **board evidence** — Rank 82. Select only for the SparkFun 3.3 V breakout U1. CE1 tied to OUT2, NC3 open, GND4 grounded, LX5 switched. Do not assign Mr. Roboto IC1. Its upstream Hardware/MrRoboto.sch uses generic NCP1402 with VCC and mentions both voltages.
- **dimensions** — 3.00 &#x00D7; 1.50 mm body, span 2.50&#x2013;3.00 mm and height 0.90&#x2013;1.10 mm.
- **land pattern** — KiCad 0.95 mm pitch, 1.325 &#x00D7; 0.60 on 2.275 mm rows. Page 18 shows 1.0 &#x00D7; 0.7 on 2.4 mm rows. Compare 1.2 &#x00D7; 0.55 on 2.60 mm rows originally.
- **marking** — DAG per p. 17. Read with three leads below per p. 1. Omit assembly, year, week and optional-position Pb-free dot. Illustrative centring.
- **model reference** — KiCad SOT-23-5 with length and height scaled to 3.0 and 1.0 mm. Lead bends, mould width and index illustrative.
- **orientation** — KiCad top view CE1 upper left, OUT2 middle left, NC3 lower left, GND4 lower right and LX5 upper right. OUT senses the boosted rail and powers the IC. Check board side and mirror transforms.
- **package reference** — SN TSOP-5 case 483-02, no exposed pad.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | onsemi |
| OOMP ID | `electronic_ic_power_management_boost_converter_3_3_volt_sot_23_5_onsemi_ncp1402sn33t1g` |
| Type | IC |
| Package / style | sot 23 5 |
| Outline | 3.0 &#x00D7; 2.75 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Ambient temperature | -40 to 85 &#x00B0;C |
| Enable | CE active high from 0.9 V, off at or below 0.3 V, enabled when floating |
| Lx peak sink current | 400 mA absolute maximum |
| Output voltage | 3.3 V fixed |
| Startup | 0.8 V per overview, check load conditions |





## Engineering drawings


[![onsemi NCP1402SN33T1G 3.3 V PFM boost regulator, SOT-23-5 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 1.5 mm |
| Height | 1.0 mm |
| Lead Pitch | 0.95 mm |
| Length | 3.0 mm |
| Width | 2.75 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NCP1402SN33T1G` |
| JLCPCB | [`C724870`](https://jlcpcb.com/partdetail/C724870) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CE | input |
| 2 | OUT | power_in |
| 3 | NC | no_connect |
| 4 | GND | power_in |
| 5 | LX | open_collector |




## Datasheet

[View the datasheet](data/datasheet.pdf)



onsemi NCP1402/D Rev. 10 July 2014. Pins and enable pp. 1&#x2013;2, limits p. 3, NCP1402SN33T1G selection and top code p. 17, case 483-02 p. 18.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_boost_converter_3_3_volt_sot_23_5_onsemi_ncp1402sn33t1g)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `boost_converter_3_3_volt` |
| 5 | `sot_23_5` |
| 14 | `onsemi` |
| 15 | `ncp1402sn33t1g` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_boost_converter_3_3_volt_sot_23_5_onsemi_ncp1402sn33t1g.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_boost_converter_3_3_volt_sot_23_5_onsemi_ncp1402sn33t1g.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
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
| **Sot-23-5** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-23-5.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_boost_converter_3_3_volt_sot_23_5_onsemi_ncp1402sn33t1g)



[Browse this category](../../navigation/electronic/ic/power_management/boost_converter_3_3_volt/sot_23_5/onsemi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).