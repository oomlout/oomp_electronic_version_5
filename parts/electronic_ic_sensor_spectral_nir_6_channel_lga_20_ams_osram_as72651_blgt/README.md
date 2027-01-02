# ams OSRAM AS72651-BLGT six-channel spectral sensor, AS7265x master

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/spectral_nir_6_channel/lga_20/ams_osram/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9GFJ7R`** or the three words **venture tackle sorry**.






## Drawing and model handoff

- **assembly** — Hold substitution. Verify hardware revision, firmware and routing against pp. 4&#x2013;6, not the legacy EAGLE symbol. Check LED currents and optical alignment. AS72651 needs supported programmed SPI flash.
- **board evidence** — SparkFun IC-14127 U1 R270, pins 14/17 at 3.3 V and SPI to AT25SF041. Legacy 1/20 carry SDA_S/SCL_S instead of resets. Pin 9 INT rather than SCL_M, 10 open rather than SDA_M, 13 RST-ADDR rather than INT.
- **dimensions** — Fig. 61. 4.70 &#x00D7; 4.50 &#x00D7; 2.50 &#x00B1;0.20 height, 0.75 &#x00B1;0.05 aperture at X +0.010 Y +0.388 mm with Y up.
- **land pattern** — Fig. 62 lands 0.55 radial &#x00D7; 0.40 at X &#x00B1;2.025 and Y &#x00B1;1.925 on 0.65 pitch. SparkFun uses 1.10 &#x00D7; 0.30 at X &#x00B1;2.20 and Y +2.20/-2.30. KiCad AMS LGA-20 also has longer lands.
- **marking** — Fig. 67 specifies AS7265. Print below aperture, pin one upper left per Fig. 61. Omit XXXXX. SEN-15050 shows placement, too small to verify all letters.
- **model reference** — Dark molded cap with recessed optical window and underside triangle. Lens depth, typeface and finishes approximate. Use the AS7265x package, not AS7262 terminal dimensions.
- **orientation** — Pin 1 upper left, counterclockwise. Pin-one triangle underneath. Top opening toward pins 16&#x2013;20. Signal directions per Figs. 4&#x2013;5.
- **package reference** — 20-pin LGA, BLGT tape and reel of 2000. Pin map for firmware 11 and later.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | ams OSRAM |
| OOMP ID | `electronic_ic_sensor_spectral_nir_6_channel_lga_20_ams_osram_as72651_blgt` |
| Type | IC |
| Package / style | lga 20 |
| Outline | 4.7 &#x00D7; 4.5 mm |
| Documented pins | 20 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Channels | R&#x2013;W, 610, 680, 730, 760, 810, 860 nm |
| Interface | I&#x00B2;C or UART host, SPI flash and I&#x00B2;C companions |
| Led current | Driver 12.5 to 100 mA, indicator 1 to 8 mA sinks |
| Supply voltage | VDD1 and VDD2 same source, 2.7 to 3.6 V I&#x00B2;C, 2.97 to 3.6 V UART |
| Temperature | -40 to +85 &#x00B0;C |





## Engineering drawings


[![ams OSRAM AS72651-BLGT six-channel spectral sensor, AS7265x master A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Aperture Diameter | 0.75 mm |
| Height | 2.5 mm |
| Lead Pitch | 0.65 mm |
| Length | 4.7 mm |
| Maximum Height | 2.7 mm |
| Width | 4.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AS72651-BLGT` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{SLV1_RESN} | bidirectional |
| 2 | ~{RESN} | input |
| 3 | SCK | output |
| 4 | MOSI | bidirectional |
| 5 | MISO | bidirectional |
| 6 | ~{CSN} | output |
| 7 | NC | no_connect |
| 8 | I2C_ENB | input |
| 9 | SCL_M | output |
| 10 | SDA_M | bidirectional |
| 11 | RX/SCL_S | bidirectional |
| 12 | TX/SDA_S | bidirectional |
| 13 | ~{INT} | output |
| 14 | VDD2 | power_in |
| 15 | LED_DRV | output |
| 16 | GND | power_in |
| 17 | VDD1 | power_in |
| 18 | LED_IND | output |
| 19 | NC | no_connect |
| 20 | ~{SLV2_RESN} | output |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-triad-spectroscopy-sensor-as7265x-qwiic.html)



ams AS7265x v1-04 (2018-07-09), pp. 4&#x2013;6, 8, 14&#x2013;18, 49&#x2013;50, 56. Figure 67 specifies AS72651-BLGT. SparkFun link is the SEN-15050 board and family sheet, not a bare sensor. LCSC other supplier listing C25468849, check availability.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_spectral_nir_6_channel_lga_20_ams_osram_as72651_blgt)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `spectral_nir_6_channel` |
| 5 | `lga_20` |
| 14 | `ams_osram` |
| 15 | `as72651_blgt` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_spectral_nir_6_channel_lga_20_ams_osram_as72651_blgt.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_spectral_nir_6_channel_lga_20_ams_osram_as72651_blgt.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_spectral_nir_6_channel_lga_20_ams_osram_as72651_blgt)



[Browse this category](../../navigation/electronic/ic/sensor/spectral_nir_6_channel/lga_20/ams_osram/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).