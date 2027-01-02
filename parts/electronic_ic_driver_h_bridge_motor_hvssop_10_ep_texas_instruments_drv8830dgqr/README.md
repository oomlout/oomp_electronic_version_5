# Texas Instruments DRV8830DGQR I&#x00B2;C brushed DC motor driver, PowerPAD HVSSOP-10

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/h_bridge_motor/hvssop_10_ep/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3SQ21U`** or the three words **genuine quantum field**.






## Drawing and model handoff

- **assembly** — Verify motor stall current, ISENSE resistor and fault pull-up. Recheck address straps, thermal vias, EP soldering and peripheral lead overlap. Select DGQ with leads, not DRC. R3 at 0.22 ohm gives about 0.91 A typical trip, 0.73 to 1.09 A for 160 to 240 mV. This can exceed the 1 A recommended limit.
- **board evidence** — SparkFun MiniMoto U1 original MSOP-10-GNDPAD. 0.305 &#x00D7; 0.889 mm leads on 0.50 mm pitch and 4.219 mm centres. Original GND PowerPAD maps to 11 with 2.083 &#x00D7; 2.794 mm after rotation. OUT2/ISENSE/OUT1 1&#x2013;3, VCC 4, GND 5, FAULT 6, A0/A1 7/8 and SDA/SCL 9/10 agree.
- **dimensions** — DGQ0010E body 3 &#x00D7; 3 mm &#x00B1;0.10. Overall lead span 4.9 &#x00B1;0.15 mm, maximum height 1.1 mm. EP limits 1.63&#x2013;1.83 &#x00D7; 1.90&#x2013;2.10 mm.
- **land pattern** — KiCad MSOP-10 1.73 &#x00D7; 1.98 mm EP is within the package EP limits. TI example uses larger 2.20 &#x00D7; 3.10 mm copper with 1.83 &#x00D7; 2.10 mask opening and 1.45 &#x00D7; 0.30 leads at 4.40 mm centres. Compare stencil and thermal design independently.
- **marking** — TI p. 22 DRV8830DGQR marking 8830. Illustrative typography, omit trace codes.
- **model reference** — Drawing-based DGQ0010E display package including exposed ground and gull-wing leads. Approximate mould bevel, bends and ink placement.
- **orientation** — Top view pin 1 OUT2 upper left, GND 5 lower left, SCL 10 upper right. Number the exposed ground 11 and bond to GND.
- **package reference** — TI SLVSAB2G revised December 2015. Pin functions p. 3, operating limits pp. 4&#x2013;5, ordering and mark p. 22, DGQ0010E outline, lands and stencil pp. 27&#x2013;29.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_driver_h_bridge_motor_hvssop_10_ep_texas_instruments_drv8830dgqr` |
| Type | IC |
| Package / style | hvssop 10 ep |
| Outline | 4.9 &#x00D7; 3 mm |
| Documented pins | 11 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C with two ternary address inputs |
| Peak current | 1 A continuous or peak with adequate heatsinking |
| Supply voltage | 2.75 to 6.8 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Texas Instruments DRV8830DGQR I&#x00B2;C brushed DC motor driver, PowerPAD HVSSOP-10 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 3 mm |
| Body Width | 3 mm |
| Exposed Pad Length | 2 mm |
| Exposed Pad Width | 1.73 mm |
| Height | 1.05 mm |
| Lead Pitch | 0.5 mm |
| Length | 4.9 mm |
| Maximum Height | 1.1 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `DRV8830DGQR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OUT2 | output |
| 2 | ISENSE | bidirectional |
| 3 | OUT1 | output |
| 4 | VCC | power_in |
| 5 | GND | power_in |
| 6 | nFAULT | open_collector |
| 7 | A0 | input |
| 8 | A1 | input |
| 9 | SDA | bidirectional |
| 10 | SCL | input |
| 11 | EP_GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/DRV8830)



TI SLVSAB2G revised December 2015. Pin functions p. 3, operating limits pp. 4&#x2013;5, ordering and mark p. 22, DGQ0010E outline, lands and stencil pp. 27&#x2013;29.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_h_bridge_motor_hvssop_10_ep_texas_instruments_drv8830dgqr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `h_bridge_motor` |
| 5 | `hvssop_10_ep` |
| 14 | `texas_instruments` |
| 15 | `drv8830dgqr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_h_bridge_motor_hvssop_10_ep_texas_instruments_drv8830dgqr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_h_bridge_motor_hvssop_10_ep_texas_instruments_drv8830dgqr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_h_bridge_motor_hvssop_10_ep_texas_instruments_drv8830dgqr)



[Browse this category](../../navigation/electronic/ic/driver/h_bridge_motor/hvssop_10_ep/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).