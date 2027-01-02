# USB-C vertical 16-pin receptacle on Adafruit 5993 (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/usb_c/surface_mount/16_pin/vertical/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`1B6U4G`** or the three words **canoe seed certain**.






## Drawing and model handoff

- **assembly** — Hold assembly. Identify exact socket, confirm slot plating, pegs, shell and mating height. Verify VBUS limit. 5.1 k&#x03A9; Rd resistors are for sink operation.
- **board evidence** — Adafruit 5993 X1 USB_C_VERTICAL. Lands 0.55 &#x00D7; 1.60 at y &#x00B1;1.22, 1 mm pitch. NPTH &#x00D8;0.90 at &#x00B1;5.4. P$1&#x2013;4 pads &#x00B1;4.225, &#x00B1;2.02 with layer 46 slots about 1.7 &#x00D7; 0.80. Reject Shou Han 16PLT-H10.0, p.1 shows grouped 0.5 pitch and 7.5 peg span. 16PLC PDF unavailable.
- **dimensions** — Layer 51 base 12 &#x00D7; 4.84. Estimated above-board 9.5 from 11.1 assembled minus assumed 1.6 PCB. Shell, contact details and tails estimated from 5993-00.
- **land pattern** — Original lands via ranked_intake --batch 601_1100 973 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 973. Approximate display only.
- **orientation** — Top local A1 upper left, A12 upper right. B1 lower right. Mounted R180. Four shell posts grounded.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 973, X1. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_usb_c_surface_mount_16_pin_vertical_adafruit_5993` |
| Type | Connector |
| Package / style | usb c |
| Outline | 4.84 &#x00D7; 12 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | X1 duplicated VBUS, GND, D+/D&#x2212; to JP1 and JP2. CC1/CC2 separate via R1/R2 5.1 k&#x03A9; to GND. SBU1/SBU2 separate. No verified rating or SuperSpeed contacts. |





## Engineering drawings


[![USB-C vertical 16-pin receptacle on Adafruit 5993 (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No manufacturer order verified. Identify exact socket, confirm slot plating, pegs, shell and mating height. Verify VBUS limit. 5.1 k&#x03A9; Rd resistors are for sink operation.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Estimated Height Above Board | 9.5 mm |
| Estimated Tail | 1.35 mm |
| Length | 4.84 mm |
| Peg Drill | 0.9 mm |
| Peg Pitch | 10.8 mm |
| Pitch | 1 mm |
| Row Spacing | 2.44 mm |
| Shell Row Spacing | 4.04 mm |
| Shell Tab Span | 8.45 mm |
| Width | 12 mm |






## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A1 | GND | passive |
| A12 | GND | passive |
| A4 | VBUS | passive |
| A5 | CC1 | passive |
| A6 | D+ | passive |
| A7 | D- | passive |
| A8 | SBU1 | passive |
| A9 | VBUS | passive |
| B1 | GND | passive |
| B12 | GND | passive |
| B4 | VBUS | passive |
| B5 | CC2 | passive |
| B6 | D+ | passive |
| B7 | D- | passive |
| B8 | SBU2 | passive |
| B9 | VBUS | passive |
| SH | SHIELD | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_usb_c_surface_mount_16_pin_vertical_adafruit_5993)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `usb_c` |
| 4 | `surface_mount` |
| 5 | `16_pin` |
| 6 | `vertical` |
| 7 | `adafruit_5993` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_usb_c_surface_mount_16_pin_vertical_adafruit_5993.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **A4 engineering sheet** | <img src="data/drawings/a4_300.png" alt="A4 engineering sheet" width="160"> | [SVG](data/drawings/a4.svg) · [PDF](data/drawings/a4.pdf) · [PNG](data/drawings/a4.png) · [Preview](data/drawings/a4_300.png) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Package envelope dimensions** | <img src="data/drawings/dimensions_300.png" alt="Package envelope dimensions" width="160"> | [SVG](data/drawings/dimensions.svg) · [PNG](data/drawings/dimensions.png) · [Preview](data/drawings/dimensions_300.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_usb_c_surface_mount_16_pin_vertical_adafruit_5993)



[Browse this category](../../navigation/electronic/connector/usb_c/surface_mount/16_pin/vertical/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).