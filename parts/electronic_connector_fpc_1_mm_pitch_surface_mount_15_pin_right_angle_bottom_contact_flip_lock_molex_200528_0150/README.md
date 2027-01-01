# Molex Easy-On FD19 200528-0150 15-circuit 1 mm bottom-contact FFC/FPC ZIF socket

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/fpc/1_mm_pitch/surface_mount/15_pin/right_angle/bottom_contact/flip_lock/molex/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7MSWQH`** or the three words **senior bitter runway**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm flat cable face, pin 1 and 3V3 against the camera, flex thickness, latch opening and enclosure. Replace original paste apertures with the recommended pattern and validate joint formation and CSI/DSI signal integrity. Do not assume electrical continuity between the two fitting nails.
- **board evidence** — Rank 1008. Adafruit CSI/DSI adapter JP2 R180 specifies 15-way bottom 1 mm. 1/4/7/10 GND, 2/3 CAM_D0&#x2212;/+, 5/6 CAM_D1&#x2212;/+, 8/9 CAM_CK&#x2212;/+, 11/12 CAM_IO0/1, 13/14 CAM_SCL/SDA and 15 CAM_3V3. Original shell anchors M1 and M2 isolated. Align on signal row, not origin. The larger host copper contains all 17 nominal lands but supplies 2.75&#x00D7; signal and 5.38&#x00D7; nail area. Check stencil separately. Place origin at EAGLE 12.70, 12.61 R180. Closed mouth 0.98 mm inboard. Check screw heads near rear of connector.
- **dimensions** — Housing 20.20 &#x00B1;0.20 with fitting nails extending 0.40 each side. Actuator 18.60 &#x00B1;0.20. Depth 5.30 including tails. Closed height 1.90 &#x00B1;0.20, open 4.06 reference.
- **land pattern** — P. 7. All 15 lands 0.40 &#x00D7; 1 on 1 mm pitch, X &#x2212;7 through +7, KiCad Y &#x2212;0.91. Both isolated MP lands 2 &#x00D7; 1.30 at X &#x00B1;9.80 and Y +1.79. No holes. Reference stencil 100 &#x00B5;m and 100% open over recommended rectangles only.
- **marking** — Drawing p. 5 shows no fixed lettering. Product sheet image is series only. Omit text and production codes.
- **model reference** — Closed front-flip actuator per product sheet and drawing p. 5. Colours, terminal bends, latch recesses and pivot details approximate. KiCad STEP unavailable locally.
- **orientation** — KiCad top view, mouth toward +Y. Pin 1 left, pin 15 right. Flex conductors face the PCB. Pin numbers follow KiCad and JP2, not labels on the drawing. R180 places pin 1 at EAGLE x 19.70 and cable toward +Y at the board edge.
- **package reference** — FD19 right-angle front flip ZIF. 2005281000-SD pp. 5&#x2013;7. FFC/FPC 16 +0.10/&#x2212;0.05 wide, 0.30 &#x00B1;0.05 thick, exposed length 3.50 &#x00B1;0.30 and stiffener &#x2265;5 mm. Insertion depth 4 mm reference.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Molex |
| OOMP ID | `electronic_connector_fpc_1_mm_pitch_surface_mount_15_pin_right_angle_bottom_contact_flip_lock_molex_200528_0150` |
| Type | Connector |
| Package / style | fpc |
| Outline | 20.20 &#x00B1;0.20 &#x00D7; 5.25 REF mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current | 1 A maximum per contact |
| Durability | 20 mating cycles maximum |
| Material | Glass-filled beige LCP housing and black polyamide actuator. Phosphor bronze terminals, selective gold over nickel. Tin over nickel fitting nails. |
| Temperature | &#x2212;40 to +105 &#x00B0;C |
| Voltage | 125 V maximum |





## Engineering drawings


[![Molex Easy-On FD19 200528-0150 15-circuit 1 mm bottom-contact FFC/FPC ZIF socket A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Proposed alternate for JP2. No original manufacturer identified. Confirm current product specification and sample fit before ordering for the adapter.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Actuator Width | 18.6 mm |
| Contact Pitch | 1.0 mm |
| Contact Span | 14 mm |
| Flex Thickness | 0.3 mm |
| Flex Width | 16 mm |
| Height | 1.9 mm |
| Housing Depth | 3.95 mm |
| Housing Width | 20.2 mm |
| Insert Depth | 4 mm |
| Length | 21.0 mm |
| Open Height | 4.06 mm |
| Width | 5.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `200528-0150` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Pin_1 | passive |
| 2 | Pin_2 | passive |
| 3 | Pin_3 | passive |
| 4 | Pin_4 | passive |
| 5 | Pin_5 | passive |
| 6 | Pin_6 | passive |
| 7 | Pin_7 | passive |
| 8 | Pin_8 | passive |
| 9 | Pin_9 | passive |
| 10 | Pin_10 | passive |
| 11 | Pin_11 | passive |
| 12 | Pin_12 | passive |
| 13 | Pin_13 | passive |
| 14 | Pin_14 | passive |
| 15 | Pin_15 | passive |
| MP | MountPin | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://uk.farnell.com/molex/200528-0150/conn-ffc-fpc-rcpt-15pos-1row-1mm/dp/3726780)



Molex via Farnell. Packaging 2005280000-SD Rev B pp. 1&#x2013;3. 2005281000-SD Rev C pp. 5&#x2013;7 lists exact order 2005280150 and layout. Product sheet 22 March 2021 p. 1 in queue/601_1100/evidence/1008/product_sheet.pdf confirms front flip, bottom contacts and ratings. Ignore BackFlip in KiCad description.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_fpc_1_mm_pitch_surface_mount_15_pin_right_angle_bottom_contact_flip_lock_molex_200528_0150)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `fpc` |
| 4 | `1_mm_pitch` |
| 5 | `surface_mount` |
| 6 | `15_pin` |
| 7 | `right_angle` |
| 8 | `bottom_contact` |
| 9 | `flip_lock` |
| 14 | `molex` |
| 15 | `200528_0150` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_fpc_1_mm_pitch_surface_mount_15_pin_right_angle_bottom_contact_flip_lock_molex_200528_0150.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_fpc_1_mm_pitch_surface_mount_15_pin_right_angle_bottom_contact_flip_lock_molex_200528_0150.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_fpc_1_mm_pitch_surface_mount_15_pin_right_angle_bottom_contact_flip_lock_molex_200528_0150)



[Browse this category](../../navigation/electronic/connector/fpc/1_mm_pitch/surface_mount/15_pin/right_angle/bottom_contact/flip_lock/molex/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).