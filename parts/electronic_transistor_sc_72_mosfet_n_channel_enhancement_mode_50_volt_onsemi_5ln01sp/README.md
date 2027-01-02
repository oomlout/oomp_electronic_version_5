# onsemi 5LN01SP 50 V 100 mA enhancement-mode N-channel MOSFET, SPA SC-72

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/transistor/sc_72/mosfet/n_channel/enhancement_mode/50_volt/onsemi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`795GCX`** or the three words **rigid finger curve**.






## Drawing and model handoff

- **assembly** — Assembly hold for original PCB. Support the leads clear of the case and form the two outer leads from 1.30 to 2.54 mm pitch before insertion. Check standoff, hole fit and polarity on a physical sample. Handle as ESD sensitive and verify bias at minimum supply.
- **board evidence** — SparkFun Proto Pedal Gyrator EQ Q1 is explicitly 5LN01SP, TO-92-AMMO. Source 1 on N$2, drain 2 VCC, gate 3 N$1. Original &#x00D8;0.8128 drills on 2.54 pitch. S-D-G is correct but body is SPA SC-72, not TO-92.
- **dimensions** — Case 7524-007 SPA. Body nominal 4.00 &#x00D7; 2.20 &#x00D7; 3.00 mm. Three 15.0 mm leads at 1.30 mm pitch, nominal 0.40 mm square with 0.50 wide retaining steps.
- **land pattern** — New straight-lead layout on 1.30 mm pitch. 1.10 &#x00D7; 1.52 mm lands and 0.80 mm finished holes as engineering choices for 0.40 mm square leads. Verify annulus and fabrication tolerances. No direct footprint swap on the source board.
- **marking** — Page 1 shows YB on the front of the body. Only those two letters are included as physical front lettering. Omit lot code and keep the top unprinted.
- **model reference** — Case 7524-007 with straight full-length leads. Body taper and front lettering YB illustrative. No preforming assumed.
- **orientation** — Face the YB legend with leads down. Source 1 left, drain 2 centre, gate 3 right. Top view footprint with legend facing the lower edge.
- **package reference** — ON Semiconductor EN6559C, March 2014, PDF p. 1 SC-72 SPA case 7524-007, 500-piece bag order, YB front marking and S-D-G leadout. Page 2 electrical ratings. Obsolete per DigiKey.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | onsemi |
| OOMP ID | `electronic_transistor_sc_72_mosfet_n_channel_enhancement_mode_50_volt_onsemi_5ln01sp` |
| Type | Transistor |
| Package / style | sc 72 |
| Outline | 4.0 &#x00D7; 2.2 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Drain current | 100 mA DC or 400 mA pulsed at 25 &#x00B0;C, pulse &#x2264;10 &#x00B5;s and duty &#x2264;1% |
| Gate threshold | 0.4 to 1.3 V at 100 &#x00B5;A, 10 V drain bias |
| On resistance | 7.8 ohm maximum at VGS 4 V and ID 50 mA, 20 ohm maximum at VGS 1.5 V and ID 10 mA |
| Power | 250 mW at 25 &#x00B0;C |
| Vdss | 50 V |
| Vgss | &#x00B1;10 V |





## Engineering drawings


[![onsemi 5LN01SP 50 V 100 mA enhancement-mode N-channel MOSFET, SPA SC-72 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 3.0 mm |
| Height | 18.0 mm |
| Lead Length | 15.0 mm |
| Lead Pitch | 1.3 mm |
| Lead Thickness | 0.4 mm |
| Lead Width | 0.4 mm |
| Length | 4.0 mm |
| Width | 2.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `5LN01SP` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | S | passive |
| 2 | D | passive |
| 3 | G | input |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/onsemi/5LN01SP/4847518)



ON Semiconductor EN6559C, March 2014, PDF p. 1 SC-72 SPA case 7524-007, 500-piece bag order, YB front marking and S-D-G leadout. Page 2 electrical ratings. Obsolete per DigiKey.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_transistor_sc_72_mosfet_n_channel_enhancement_mode_50_volt_onsemi_5ln01sp)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `transistor` |
| 3 | `sc_72` |
| 4 | `mosfet` |
| 5 | `n_channel` |
| 6 | `enhancement_mode` |
| 7 | `50_volt` |
| 14 | `onsemi` |
| 15 | `5ln01sp` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_transistor_sc_72_mosfet_n_channel_enhancement_mode_50_volt_onsemi_5ln01sp.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_transistor_sc_72_mosfet_n_channel_enhancement_mode_50_volt_onsemi_5ln01sp.kicad_mod) |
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
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_transistor_sc_72_mosfet_n_channel_enhancement_mode_50_volt_onsemi_5ln01sp)



[Browse this category](../../navigation/electronic/transistor/sc_72/mosfet/n_channel/enhancement_mode/50_volt/onsemi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).