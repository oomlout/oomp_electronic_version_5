# ROHM LAPIS ML8511-00FCZ05B analog UVA and UVB sensor, ceramic QFN-12

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/ultraviolet/c_tqfn_12/rohm/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`GR5HSL`** or the three words **armor hill either**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify available stock, stencil, moisture and reflow limits, cover UV transmission and output loading. Leave 1&#x2013;3, 6, 9, 11 and 12 open. Keep pressure off the resin face.
- **board evidence** — Rank 1027. SparkFun UV breakout U1 ML8511 R270 uses twelve perimeter lands 0.4 mm square on 1 mm pitch. EN 4, GND 5, VDD 7 at 3.3 V, OUT 8, TR 10 on N$3. Seven pads open. Schematic C1 1 nF from TR to ground and C2 0.1 &#x00B5;F from VDD to ground agree with p. 2. NC and TP left open. DigiKey confirms matching ML8511 order, actual fitted suffix unknown.
- **dimensions** — 4.00 &#x00B1;0.15 &#x00D7; 3.70 &#x00B1;0.15 &#x00D7; 0.73 &#x00B1;0.07 mm. Central window 3.40 &#x00D7; 2.84 mm. 0.40 mm square contacts on 1 mm pitch.
- **land pattern** — Copper per SparkFun U1, twelve 0.40 mm squares on 1.00 mm pitch. All coordinates agree with the p. 6 mirrored underside. Package drawing does not specify a production PCB pattern.
- **marking** — LAPIS p. 6 shows the unplated index on the top face by pin 1. Display illustrates this stripe only. No text or lot marks evidenced.
- **model reference** — LAPIS p. 6 outline, window and contact views. Resin colour, depth and contact thickness illustrative.
- **orientation** — Top view with pin 1 lower left at the unplated index stripe. Pin 4 upper left, pin 7 upper right, pin 10 lower right.
- **package reference** — LAPIS C-TQFN12-4.0X3.7-1.00 with ceramic base, resin seal and gold-plated terminals. TP 9 is I/O reserved for factory test, do not connect.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | ROHM |
| OOMP ID | `electronic_ic_sensor_ultraviolet_c_tqfn_12_rohm_ml8511_00fcz05b` |
| Type | IC |
| Package / style | c tqfn 12 |
| Outline | 4.0 &#x00D7; 3.7 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current | 300 &#x00B5;A typical active, 0.1 &#x00B5;A typical standby. |
| Interface | Analog voltage output, load >100 k&#x03A9;. EN high active. Setup within 1 ms. |
| Operating temperature | &#x2212;20 to +70 &#x00B0;C |
| Sensitivity | UVA and UVB, peak 365 nm. Typical 1.0 V shaded or 2.2 V at 10 mW/cm&#x00B2; and 365 nm at 25 &#x00B0;C. |
| Supply | 2.7&#x2013;3.6 V, nominal 3.3 V |





## Engineering drawings


[![ROHM LAPIS ML8511-00FCZ05B analog UVA and UVB sensor, ceramic QFN-12 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Obsolete. DigiKey lists ML8511-00FCZ05BTR-ND for tape and reel. Do not infer ML8511A substitution.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Aperture Length | 3.4 mm |
| Aperture Width | 2.84 mm |
| Contact Width | 0.4 mm |
| Height | 0.73 mm |
| Length | 4.0 mm |
| Pitch | 1.0 mm |
| Width | 3.7 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ML8511-00FCZ05B` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC | no_connect |
| 2 | NC | no_connect |
| 3 | NC | no_connect |
| 4 | EN | input |
| 5 | GND | power_in |
| 6 | NC | no_connect |
| 7 | VDD | power_in |
| 8 | OUT | output |
| 9 | TP | no_connect |
| 10 | TR | bidirectional |
| 11 | NC | no_connect |
| 12 | NC | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/rohm-semiconductor/ML8511-00FCZ05B/4259545)



LAPIS Semiconductor FEDL8511-05, 8 March 2013, directly linked from DigiKey ROHM ML8511-00FCZ05B. Pins and application pp. 1&#x2013;2, operating characteristics pp. 3&#x2013;5, ceramic package p. 6.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_ultraviolet_c_tqfn_12_rohm_ml8511_00fcz05b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `ultraviolet` |
| 5 | `c_tqfn_12` |
| 14 | `rohm` |
| 15 | `ml8511_00fcz05b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_ultraviolet_c_tqfn_12_rohm_ml8511_00fcz05b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_ultraviolet_c_tqfn_12_rohm_ml8511_00fcz05b.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_ultraviolet_c_tqfn_12_rohm_ml8511_00fcz05b)



[Browse this category](../../navigation/electronic/ic/sensor/ultraviolet/c_tqfn_12/rohm/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).