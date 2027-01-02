# Maxim MAX3421EEHJ+ SPI USB peripheral and host controller, 32-lead TQFP

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/usb_host_peripheral/tqfp_32/maxim/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9RJI4K`** or the three words **where catalog amazing**.






## Drawing and model handoff

- **assembly** — Check pin 1 against footprint rotation, clock loading and SPI mode. Separate host VBUS switch required.
- **board evidence** — Rank 146. Both PQFP32 patterns have 32 peripheral lands, VL and VCC at 3.3 V and oscillator on 24/25. Ignore compact QFN board revision. Confirm USB series resistors and VBCOMP.
- **dimensions** — 5 mm square body, 0.50 mm pitch. Approximate 7 mm overall and 1.1 mm thickness.
- **land pattern** — KiCad 5 &#x00D7; 5 TQFP 0.5 pitch, no EP. Check Maxim 90-0149 before release.
- **marking** — https://cdn-shop.adafruit.com/970x728/5858-13.jpg shows Maxim branding and 3421E. Use family digits and E only. Omit trace, finish and logo. Orientation inferred from XI/XO by crystal. Page 1 lists no TQFP code.
- **model reference** — Illustrative 32-lead TQFP from KiCad pattern and body size. Exact lead bends, mould details and standoff pending outline 21-0110.
- **orientation** — Pin 1 GPIN7 at upper left on model. Numbering follows pad order counterclockwise.
- **package reference** — EEHJ+, H32+1. Do not use EETJ+ TQFN or its BTBG legend.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Maxim Integrated |
| OOMP ID | `electronic_ic_interface_usb_host_peripheral_tqfp_32_maxim_max3421eehj_plus` |
| Type | IC |
| Package / style | tqfp 32 |
| Outline | 7 &#x00D7; 7 mm |
| Documented pins | 32 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | 12 MHz |
| Interface | SPI, USB full speed or low speed host |
| Supply voltage | 3.3 V nominal VCC, 1.4 to 3.6 V VL |
| Temperature | -40 to +85 &#x00B0;C |





## Engineering drawings


[![Maxim MAX3421EEHJ+ SPI USB peripheral and host controller, 32-lead TQFP A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 5 mm |
| Height | 1.1 mm |
| Lead Pitch | 0.5 mm |
| Length | 7 mm |
| Width | 7 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MAX3421EEHJ+` |
| JLCPCB | [`C45862`](https://jlcpcb.com/partdetail/C45862) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GPIN7 | input |
| 2 | VL | power_in |
| 3 | GND | power_in |
| 4 | GPOUT0 | output |
| 5 | GPOUT1 | output |
| 6 | GPOUT2 | output |
| 7 | GPOUT3 | output |
| 8 | GPOUT4 | output |
| 9 | GPOUT5 | output |
| 10 | GPOUT6 | output |
| 11 | GPOUT7 | output |
| 12 | RES_N | input |
| 13 | SCK | input |
| 14 | SS_N | input |
| 15 | MISO | output |
| 16 | MOSI | input |
| 17 | GPX | output |
| 18 | INT | output |
| 19 | GND | power_in |
| 20 | D- | bidirectional |
| 21 | D+ | bidirectional |
| 22 | VBCOMP | input |
| 23 | VCC | power_in |
| 24 | XI | input |
| 25 | XO | output |
| 26 | GPIN0 | input |
| 27 | GPIN1 | input |
| 28 | GPIN2 | input |
| 29 | GPIN3 | input |
| 30 | GPIN4 | input |
| 31 | GPIN5 | input |
| 32 | GPIN6 | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Maxim 19-3953 Rev 4. TQFP order p. 1, pin functions pp. 5&#x2013;6, H32+1 package references p. 27. Adafruit 5858-13 photograph.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_usb_host_peripheral_tqfp_32_maxim_max3421eehj_plus)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `usb_host_peripheral` |
| 5 | `tqfp_32` |
| 14 | `maxim` |
| 15 | `max3421eehj_plus` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_usb_host_peripheral_tqfp_32_maxim_max3421eehj_plus.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_usb_host_peripheral_tqfp_32_maxim_max3421eehj_plus.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_usb_host_peripheral_tqfp_32_maxim_max3421eehj_plus)



[Browse this category](../../navigation/electronic/ic/interface/usb_host_peripheral/tqfp_32/maxim/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).