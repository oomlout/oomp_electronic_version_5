# Molex 105017-0001 right-angle Micro-B USB receptacle

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/micro_usb/surface_mount/5_pin/right_angle/molex/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`78SNOY`** or the three words **rifle expose canal**.






## Drawing and model handoff

- **assembly** — Confirm ID net isolation, shell grounding, 0.7 overhang and connector orientation on the assembled board. Check current limits before loading.
- **board evidence** — Rank 951 PicoDVI J1 board file only. 1 VBUS, 2 /USB_D-, 3 /USB_D+, 4 Net-(J1-Pad4), 5 GND. All eight pad 6 entries map to SH GND. Original USB_OTG value, exact footprint. No schematic supplied.
- **dimensions** — 7.5 &#x00B1;0.2 &#x00D7; 5 &#x00B1;0.2, 8 overall reference width and 0.4 front lip. Height 2.45 &#x00B1;0.15, stakes 0.6 &#x00B1;0.13 below and mouth about 2.9 overall.
- **land pattern** — KiCad matches PDF row 0.4 &#x00D7; 1.35 at 0.65, SH rear &#x00D8;0.85 at &#x00B1;2.5, front 0.60 &#x00D7; 1.30 plated slots &#x00B1;3.5 and support lands. Edge 1.45 forward of front stakes. Interface 0.70 beyond edge.
- **marking** — C136000 shell photo shows two variable numeric rows near rear. No fixed legend verified.
- **model reference** — KiCad references absent STEP. Parametric approximation of 0.3 shell, shoulders, formed latches, flare and contact tongue. Estimate stake curves, lip height and rear insulator.
- **orientation** — Top view interface at +Y, 1 VBUS on left, 5 GND right. Micro-B only. Expose ID separately.
- **package reference** — Molex Micro USB bottom mount receptacle B type. SD-105017-001 E p1.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Molex |
| OOMP ID | `electronic_connector_micro_usb_surface_mount_5_pin_right_angle_molex_105017_0001` |
| Type | Connector |
| Package / style | micro usb |
| Outline | 8 &#x00D7; 5.4 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Finish | Gold flash over PdNi contact, gold flash tail, nickel underplate. Matte tin over nickel stainless shell. |
| Insulator | Black LCP UL94V-0 |
| Interface | USB Micro-B, five contacts and common shield |





## Engineering drawings


[![Molex 105017-0001 right-angle Micro-B USB receptacle A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 2.45 mm |
| Contact Pitch | 0.65 mm |
| Height | 3.25 mm |
| Length | 8 mm |
| Shell Depth | 5 mm |
| Shell Width | 7.5 mm |
| Width | 5.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `1050170001` |
| JLCPCB | [`C136000`](https://jlcpcb.com/partdetail/C136000) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VBUS | power_out |
| 2 | D- | bidirectional |
| 3 | D+ | bidirectional |
| 4 | ID | passive |
| 5 | GND | power_out |
| SH | Shield | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



SD-105017-001 sheet 1 of 2, 105017-0001 (1050170001). Sheet 2 is a different order. See PS-105017-001 for electrical limits.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_micro_usb_surface_mount_5_pin_right_angle_molex_105017_0001)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `micro_usb` |
| 4 | `surface_mount` |
| 5 | `5_pin` |
| 6 | `right_angle` |
| 14 | `molex` |
| 15 | `105017_0001` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_molex_105017_0001.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_molex_105017_0001.kicad_mod) |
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
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_molex_105017_0001)



[Browse this category](../../navigation/electronic/connector/micro_usb/surface_mount/5_pin/right_angle/molex/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).