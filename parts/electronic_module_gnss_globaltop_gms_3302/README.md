# GlobalTop GMS-3302 Titan X1 GNSS module with integrated patch antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/gnss/globaltop/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`80F1IF`** or the three words **snap patrol loan**.






## Drawing and model handoff

- **assembly** — Verify populated generation and I2C firmware. Review L1 from 3.3 V to J1 U.FL and pin 2 against internal antenna bias before power. Check RF routing, battery charging, ground plane and antenna clearance. No numerical antenna keepout established.
- **board evidence** — SparkFun Qwiic GPS Titan X1 U1 GPS-13693. All 24 pads agree. Pin 7 filtered 3.3 V via FB1, pin 8 B1, 12 pulled low, 13/14 Qwiic, 16 INT, 19/20 via 470 &#x03A9;, 21 PPS, 22 pulled high. SPI pins 15/17/18/23 open.
- **dimensions** — 12.5 &#x00D7; 12.5 &#x00D7; 6.8 mm &#x00B1;0.2. 12 square antenna. Feed 6.7 from antenna right, 6 from top.
- **land pattern** — Fig. 2.2 top view. 24 lands 2 &#x00D7; 0.6 at &#x00B1;6.25. Side rows 1.2 pitch. Top and bottom rows skip centre. No centre pad. Keep copper clear of exposed underside feed pending review.
- **marking** — Cover artwork reads TITAN X1 near upper left. Illustrative placement only. Omit logo and matrix. Retail board image reads XA1110 and cannot establish Titan production marking.
- **model reference** — Fig. 2.1 stack. Shield detail, castellation shape, glaze, electrode and solder fillet illustrative.
- **orientation** — Patch up, pin 1 upper left on west edge, VCC 7 lower left on south edge, 24 top left on north edge. Chamfer on lower right per Fig. 2.1.
- **package reference** — GMS-3302 tape-reel per cover, MT3333 receiver per p. 16.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | GlobalTop |
| OOMP ID | `electronic_module_gnss_globaltop_gms_3302` |
| Type | Module |
| Package / style | gnss |
| Outline | 12.5 &#x00D7; 12.5 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | GPS and GLONASS L1. EX_ANT accepts external active antenna RF and supplies bias from VCC. Detect at 4 mA or above. |
| Backup voltage | 2.0 to 4.3 V or open |
| Interfaces | I2C, SPI and UART dependent on firmware, 1PPS output, active-low reset and chip select |
| Supply voltage | 3.0 to 4.3 V, 3.3 V typical, ripple below 50 mVpp |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![GlobalTop GMS-3302 Titan X1 GNSS module with integrated patch antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Antenna Height | 4.0 mm |
| Antenna Width | 12.0 mm |
| Height | 6.8 mm |
| Lead Pitch | 1.2 mm |
| Length | 12.5 mm |
| Pcb Thickness | 0.6 mm |
| Tolerance | 0.2 mm |
| Width | 12.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `GMS-3302` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | EX_ANT | passive |
| 3 | GND | power_in |
| 4 | GND | power_in |
| 5 | GND | power_in |
| 6 | GND | power_in |
| 7 | VCC | power_in |
| 8 | VBACKUP | power_in |
| 9 | GND | power_in |
| 10 | GND | power_in |
| 11 | GND | power_in |
| 12 | WAKE_UP | input |
| 13 | SDA | bidirectional |
| 14 | SCL | input |
| 15 | MISO | output |
| 16 | INT | output |
| 17 | MOSI | input |
| 18 | CLK | input |
| 19 | TX0 | output |
| 20 | RX0 | input |
| 21 | 1PPS | output |
| 22 | ~{RESET} | input |
| 23 | ~{CS} | input |
| 24 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-gps-breakout-xa1110-qwiic.html)



GlobalTop V0A pp. 1, 10&#x2013;17. SparkFun GPS-14414 links this Titan X1 sheet, though the retail board photograph shows XA1110. Select by source device and 24 lands.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_gnss_globaltop_gms_3302)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `gnss` |
| 14 | `globaltop` |
| 15 | `gms_3302` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_gnss_globaltop_gms_3302.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_gnss_globaltop_gms_3302.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_gnss_globaltop_gms_3302)



[Browse this category](../../navigation/electronic/module/gnss/globaltop/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).