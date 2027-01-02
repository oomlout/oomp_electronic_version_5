# SkyTraq Venus638FLPx-L 65-channel L1 GPS receiver with internal regulator, 69 lands

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/gps/skytraq/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5IVHUF`** or the three words **mirror pole lion**.






## Drawing and model handoff

- **assembly** — Leave NC including 56 open. Supply REG_ENA from VCC33I. Strap BOOT_SEL through 10k only. Review RF ground, antenna bias, decoupling and VBAT.
- **board evidence** — SparkFun Venus GPS SMA U1 exact L designation. 2/36/58 at 3V3, 18 VBAT, 32 ANT, 56 NC, RF and digital returns separate net names. Pin 9 via 10k R2 to SJ1. Confirm jumper population, ground continuity and antenna matching.
- **dimensions** — 10 &#x00B1;0.05 square. P. 8 side drawing 1.05 mould plus 0.2 reference substrate, 1.29 maximum overall despite rounded 1.3 summary.
- **land pattern** — Source EAGLE VENUS638FLPX 1.00 &#x00D7; 0.36 edge lands at 4.90 on 0.80 pitch versus 0.62 &#x00D7; 0.36 package contacts. Inner 5 &#x00D7; 5 &#x00D8;0.60 at 1.50 pitch per p. 8 and SparkFun. Board-derived toe extension. Check stencil and RF launch.
- **marking** — SparkFun 11058 photo shows SKYTRAQ over Venus638FLPx. Reproduce common legend only. No production row. P. 8 shows index location.
- **model reference** — SkyTraq package drawing with 44 edge contacts, 25 circular lands and top dot. Approximate metal thickness, mould and lettering.
- **orientation** — Top view index at upper left by RSTN 1. Inner contacts column-major down from 45 upper left to 69 bottom right. RF input 32 on right.
- **package reference** — Flash L internal 1.2 V LDO. Exclude D external regulator variant and earlier 44-contact parts.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | SkyTraq |
| OOMP ID | `electronic_module_gps_skytraq_venus638flpx_l` |
| Type | Module |
| Package / style | gps |
| Outline | 10.0 &#x00D7; 10.0 mm |
| Documented pins | 69 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backup | VBAT 1.5&#x2013;6 V |
| Receiver | 65 channels, L1 GPS C/A and SBAS |
| Refresh | 1 to 20 Hz |
| Serial | 3.3 V UART, NMEA 0183 or SkyTraq Binary |
| Supply | 2.8&#x2013;3.6 V |





## Engineering drawings


[![SkyTraq Venus638FLPx-L 65-channel L1 GPS receiver with internal regulator, 69 lands A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Edge Pitch | 0.8 mm |
| Height | 1.25 mm |
| Inner Pitch | 1.5 mm |
| Length | 10.0 mm |
| Maximum Height | 1.29 mm |
| Width | 10.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `Venus638FLPx-L` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RSTN | input |
| 2 | VCC33I | power_in |
| 3 | NC | no_connect |
| 4 | PIO12 | bidirectional |
| 5 | GPIO2 | bidirectional |
| 6 | GPIO1 | bidirectional |
| 7 | LED/GPIO0 | bidirectional |
| 8 | GPIO24/PSE_SEL | bidirectional |
| 9 | BOOT_SEL | bidirectional |
| 10 | GND | power_in |
| 11 | GND | power_in |
| 12 | GPIO22 | bidirectional |
| 13 | GPIO23 | bidirectional |
| 14 | GPIO20 | bidirectional |
| 15 | GND | power_in |
| 16 | GPIO29 | bidirectional |
| 17 | V12O_RTC | output |
| 18 | VBAT | power_in |
| 19 | GND | power_in |
| 20 | NC | no_connect |
| 21 | GND_RF | power_in |
| 22 | GND_RF | power_in |
| 23 | NC | no_connect |
| 24 | GND_RF | power_in |
| 25 | GND_RF | power_in |
| 26 | NC | no_connect |
| 27 | GND_RF | power_in |
| 28 | GND_RF | power_in |
| 29 | GND_RF | power_in |
| 30 | NC | no_connect |
| 31 | GND_RF | power_in |
| 32 | RFIN | input |
| 33 | GND_RF | power_in |
| 34 | NC | no_connect |
| 35 | NC | no_connect |
| 36 | REG_ENA | input |
| 37 | PIO14 | bidirectional |
| 38 | MOSI/PIO9 | bidirectional |
| 39 | MISO/PIO8 | bidirectional |
| 40 | P1PPS | output |
| 41 | SPI_CLK/PIO7 | output |
| 42 | RXD0 | input |
| 43 | SPI_CSN/PIO6 | bidirectional |
| 44 | TXD0 | output |
| 45 | SDA | bidirectional |
| 46 | SCL | bidirectional |
| 47 | GPIO4 | bidirectional |
| 48 | GPIO3 | bidirectional |
| 49 | GND | power_in |
| 50 | PIO5 | output |
| 51 | PIO11 | bidirectional |
| 52 | RXD1 | input |
| 53 | GPIO25 | bidirectional |
| 54 | GPIO30 | bidirectional |
| 55 | PIO15 | bidirectional |
| 56 | NC | no_connect |
| 57 | TXD1 | output |
| 58 | VCC33I | power_in |
| 59 | GPIO28 | bidirectional |
| 60 | GND | power_in |
| 61 | GND_RF | power_in |
| 62 | GND_RF | power_in |
| 63 | GPIO6 | bidirectional |
| 64 | GND | power_in |
| 65 | GND_RF | power_in |
| 66 | NC | no_connect |
| 67 | NC | no_connect |
| 68 | NC | no_connect |
| 69 | GND_RF | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://github.com/sparkfun/Venus_GPS_SMA_Connector)



SkyTraq Venus638FLPx PDF pp. 2&#x2013;3, 5&#x2013;8, 10 and 22. SparkFun 11058 https://cdn.sparkfun.com//assets/parts/6/4/2/9/11058-01.jpg saved in queue/301_600/evidence/511/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_gps_skytraq_venus638flpx_l)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `gps` |
| 14 | `skytraq` |
| 15 | `venus638flpx_l` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_gps_skytraq_venus638flpx_l.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_gps_skytraq_venus638flpx_l.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_gps_skytraq_venus638flpx_l)



[Browse this category](../../navigation/electronic/module/gps/skytraq/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).