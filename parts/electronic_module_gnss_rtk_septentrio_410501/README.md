# Septentrio mosaic-G5 P3 410501 single-antenna GNSS RTK receiver, LGA

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/gnss/rtk/septentrio/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8V58JO`** or the three words **tobacco pear sun**.






## Drawing and model handoff

- **assembly** — Top-side reflow per p. 30. Use ground plane, stitched 50 &#x03A9; coplanar ANT_1 and at least 22 &#x00B5;F on supply. Leave ANT_2 and reserved pads open. Follow p. 22 reference links without external clock. Check coplanarity, moisture history and antenna bias before fitting.
- **board evidence** — SparkFun GPS-29208 U3 IC-26406. ANT_1 to RF_IN, ANT_2 open. 44 and 45 on 3.3V. USB on 12&#x2013;14, UARTs on 9/10 and 25/26/28/29. Verified all 94 land locations against board, reserved pins open.
- **dimensions** — 22.8 &#x00B1;0.10 &#x00D7; 16.4 &#x00B1;0.10 PCB, 0.8 &#x00B1;0.08 substrate plus shield rising 1.6 &#x00B1;0.1. Forty inner ground contacts in addition to 54 numbered perimeter pads.
- **land pattern** — Perimeter 1.50 &#x00D7; 0.80 on 1.20 pitch, 0.05 NSMD clearance per p. 30. Ground squares 1.10 at 1.50 pitch. Numbers 55&#x2013;94 are SparkFun local designations for unnumbered G lands. Ground all of them.
- **marking** — Both photographs show mosaic-G5 then P3 on the shield sticker. Omit revision, serial number, Data Matrix and brand graphic. Retain round hole over pin 1.
- **model reference** — Nominal body and lands p. 9. Label and shield clearance, edge rounding and index size estimated from photographs. Landscape display is clockwise from footprint.
- **orientation** — Rotate p. 12 top view anticlockwise 90&#x00B0; for footprint. Pin 1 at upper left, 1&#x2013;15 down left. Shield hole upper right in landscape display orientation per p. 9. nRTS2 and nCTS2 active low.
- **package reference** — Septentrio mosaic-G5 P3 single antenna module, 410501. Exclude P3H 410502 and mosaic-go evaluation kits. Pin names from v1.1.1, not the draft manual.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Septentrio |
| OOMP ID | `electronic_module_gnss_rtk_septentrio_410501` |
| Type | Module |
| Package / style | gnss |
| Outline | 22.8 &#x00D7; 16.4 mm |
| Documented pins | 94 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna connection | ANT_1, 50 &#x03A9;, single antenna |
| Antenna supply | 3.0&#x2013;5.5 V, 150 mA maximum |
| Interfaces | Two UARTs, USB, PPS, event inputs, GPIO |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Supply voltage | 3.135&#x2013;3.465 V on both VDD_3V3 pads |
| Usb vbus | 3.0&#x2013;5.5 V sense |





## Engineering drawings


[![Septentrio mosaic-G5 P3 410501 single-antenna GNSS RTK receiver, LGA A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.4 mm |
| Inner Pitch | 1.5 mm |
| Length | 22.8 mm |
| Perimeter Pitch | 1.2 mm |
| Shield Height | 1.6 mm |
| Substrate Thickness | 0.8 mm |
| Width | 16.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `410501` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | ANT_1 | passive |
| 3 | GND | power_in |
| 4 | GND | power_in |
| 5 | ANT_2 | passive |
| 6 | GND | power_in |
| 7 | nRST_IN | input |
| 8 | Reserved | no_connect |
| 9 | RXD1 | input |
| 10 | TXD1 | output |
| 11 | GND | power_in |
| 12 | USB_DP | bidirectional |
| 13 | USB_DN | bidirectional |
| 14 | USB_VBUS | input |
| 15 | Reserved | no_connect |
| 16 | Reserved | no_connect |
| 17 | GND | power_in |
| 18 | Reserved | no_connect |
| 19 | Reserved | no_connect |
| 20 | Reserved | no_connect |
| 21 | GND | power_in |
| 22 | Reserved | no_connect |
| 23 | Reserved | no_connect |
| 24 | Reserved | no_connect |
| 25 | TXD2 | output |
| 26 | nRTS2 | output |
| 27 | GND | power_in |
| 28 | nCTS2 | input |
| 29 | RXD2 | input |
| 30 | Reserved | no_connect |
| 31 | Reserved | no_connect |
| 32 | Reserved | no_connect |
| 33 | Reserved | no_connect |
| 34 | GND | power_in |
| 35 | Reserved | no_connect |
| 36 | Reserved | no_connect |
| 37 | Reserved | no_connect |
| 38 | Reserved | no_connect |
| 39 | EVENTA | input |
| 40 | EVENTB | input |
| 41 | GND | power_in |
| 42 | PPS1 | output |
| 43 | PPS2 | output |
| 44 | VDD_3V3 | power_in |
| 45 | VDD_3V3 | power_in |
| 46 | GND | power_in |
| 47 | REF_O | output |
| 48 | REF_I | input |
| 49 | GND | power_in |
| 50 | VREF_I | power_in |
| 51 | VREF_O | power_out |
| 52 | GPIO1 | bidirectional |
| 53 | GPIO2 | bidirectional |
| 54 | VANT | power_in |
| 55 | GND | power_in |
| 56 | GND | power_in |
| 57 | GND | power_in |
| 58 | GND | power_in |
| 59 | GND | power_in |
| 60 | GND | power_in |
| 61 | GND | power_in |
| 62 | GND | power_in |
| 63 | GND | power_in |
| 64 | GND | power_in |
| 65 | GND | power_in |
| 66 | GND | power_in |
| 67 | GND | power_in |
| 68 | GND | power_in |
| 69 | GND | power_in |
| 70 | GND | power_in |
| 71 | GND | power_in |
| 72 | GND | power_in |
| 73 | GND | power_in |
| 74 | GND | power_in |
| 75 | GND | power_in |
| 76 | GND | power_in |
| 77 | GND | power_in |
| 78 | GND | power_in |
| 79 | GND | power_in |
| 80 | GND | power_in |
| 81 | GND | power_in |
| 82 | GND | power_in |
| 83 | GND | power_in |
| 84 | GND | power_in |
| 85 | GND | power_in |
| 86 | GND | power_in |
| 87 | GND | power_in |
| 88 | GND | power_in |
| 89 | GND | power_in |
| 90 | GND | power_in |
| 91 | GND | power_in |
| 92 | GND | power_in |
| 93 | GND | power_in |
| 94 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/septentrio-inc/410501/28527327)



Septentrio mosaic-G5 Hardware Manual v1.1.1 p. 8 identifies P3 as 410501. Mechanical drawing p. 9, pin map p. 12, integration pp. 22&#x2013;25 and NSMD p. 30. GPS-29208 board and exact order photos confirm P3.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_gnss_rtk_septentrio_410501)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `gnss` |
| 4 | `rtk` |
| 14 | `septentrio` |
| 15 | `410501` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_gnss_rtk_septentrio_410501.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_gnss_rtk_septentrio_410501.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_gnss_rtk_septentrio_410501)



[Browse this category](../../navigation/electronic/module/gnss/rtk/septentrio/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).