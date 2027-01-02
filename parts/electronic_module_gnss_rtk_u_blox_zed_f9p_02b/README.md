# u-blox ZED-F9P-02B multi-band RTK GNSS receiver module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/gnss/rtk/u_blox/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8ARKWG`** or the three words **start much danger**.






## Drawing and model handoff

- **assembly** — Keep receiver clear of noise and heat sources. Surround RF_IN and shield the entire 50 &#x03A9; coplanar route with ground vias. Provide ground return vias under the module. Review p. 99 for supply vias. Keep reserved pins open, ground V_USB when USB is unused. No automatic RF keepout.
- **board evidence** — Rank 32. Nine SparkFun layouts. After rotation outer pad centres match nominal. Legacy lands 1.52 &#x00D7; 0.85, inner pads numbered 55&#x2013;102 all grounded, centres differ up to 0.10 mm. All route SAFEBOOT_N. Check that it remains open in normal use. Facet and RTK EVK link 02B documentation but IC-14209 does not establish the fitted revision.
- **dimensions** — 22 &#x00D7; 17 &#x00D7; 2.4 mm nominal. 22.35 &#x00D7; 17.20 &#x00D7; 2.60 mm maximum. Mechanical drawing p. 19.
- **land pattern** — RF_GPS:ublox_ZED. Compared KiCad 04B symbol pin by pin with 02B table 10. Outer pads 1.5 &#x00D7; 0.8 mm on 1.1 mm pitch. KiCad row at 7.50 from centre versus nominal 7.45. Review paste against manual p. 98 which suggests 1.55 &#x00D7; 0.75 and 1.05 square openings.
- **marking** — Type ZED-F9P-02B-00 confirmed on p. 2 and in table 21 p. 21. Layout illustrative. SparkFun photo https://www.sparkfun.com/media/catalog/product/1/5/15136-SparkFun_GPS-RTK2_Board_-_ZED-F9P__Qwiic_-01.jpg is 00B-01 and supports the family label style only. No barcode, lot, date, logo or unit identity.
- **model reference** — Drawing-based visible shield and 102 lands from p. 19. Face label, shield cutouts, colours and layer split illustrative. No KiCad STEP installed for this footprint.
- **orientation** — KiCad pad 1 upper left, pin 2 RF_IN immediately below. Display rotated 90&#x00B0; counterclockwise, label dot at lower left.
- **package reference** — 54 outer LGA pads and 48 inner ground pads. KiCad consolidates all inner grounds at 55.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | u-blox |
| OOMP ID | `electronic_module_gnss_rtk_u_blox_zed_f9p_02b` |
| Type | Module |
| Package / style | gnss |
| Outline | 22.0 &#x00D7; 17.0 mm |
| Documented pins | 55 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | 50 &#x03A9; RF input on pin 2. VCC_RF output on pin 7, VCC minus 0.1 V, 50 mA. |
| Current | Indicative GPS + GLONASS + Galileo + BeiDou acquisition peak 130 mA, tracking 85 mA at 25 &#x00B0;C. Budget for external loads separately. |
| Firmware | HPG 1.13 on type ZED-F9P-02B-00 |
| Interfaces | UART1 and I&#x00B2;C with D_SEL high or open. SPI with D_SEL low. UART2 for corrections, USB, time pulse. |
| Supply | 2.7&#x2013;3.6 V VCC, backup 1.65&#x2013;3.6 V |





## Engineering drawings


[![u-blox ZED-F9P-02B multi-band RTK GNSS receiver module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Ground Pitch | 2.1 mm |
| Height | 2.4 mm |
| Length | 22.0 mm |
| Pitch | 1.1 mm |
| Width | 17.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ZED-F9P-02B` |
| JLCPCB | [`C5240944`](https://jlcpcb.com/partdetail/C5240944) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | passive |
| 2 | RF_IN | input |
| 3 | GND | passive |
| 4 | ANT_DETECT | input |
| 5 | ANT_OFF | output |
| 6 | ~{ANT_SHORT} | input |
| 7 | VCC_RF | power_out |
| 8 | Reserved | no_connect |
| 9 | Reserved | no_connect |
| 10 | Reserved | no_connect |
| 11 | Reserved | no_connect |
| 12 | GND | passive |
| 13 | Reserved | no_connect |
| 14 | GND | passive |
| 15 | Reserved | no_connect |
| 16 | Reserved | no_connect |
| 17 | Reserved | no_connect |
| 18 | Reserved | no_connect |
| 19 | GEOFENCE_STAT | output |
| 20 | RTK_STAT | output |
| 21 | Reserved | no_connect |
| 22 | Reserved | no_connect |
| 23 | Reserved | no_connect |
| 24 | Reserved | no_connect |
| 25 | Reserved | no_connect |
| 26 | RXD2 | input |
| 27 | TXD2 | output |
| 28 | Reserved | no_connect |
| 29 | Reserved | no_connect |
| 30 | Reserved | no_connect |
| 31 | Reserved | no_connect |
| 32 | GND | passive |
| 33 | VCC | passive |
| 34 | VCC | power_in |
| 35 | Reserved | no_connect |
| 36 | V_BCKP | power_in |
| 37 | GND | passive |
| 38 | V_USB | power_in |
| 39 | USB_DM | bidirectional |
| 40 | USB_DP | bidirectional |
| 41 | GND | passive |
| 42 | TXD/SPI_MISO | output |
| 43 | RXD/SPI_MOSI | input |
| 44 | SDA/~{SPI_CS} | bidirectional |
| 45 | SCL/SPI_CLK | bidirectional |
| 46 | TX_READY | output |
| 47 | D_SEL | input |
| 48 | GND | power_in |
| 49 | ~{RESET} | input |
| 50 | ~{SAFEBOOT} | input |
| 51 | EXTINT | input |
| 52 | Reserved | no_connect |
| 53 | TIMEPULSE | output |
| 54 | Reserved | no_connect |
| 55 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



u-blox ZED-F9P-02B UBX-21023276 R03. Type p. 2, pad assignment pp. 10&#x2013;12, operating limits pp. 13&#x2013;14, geometry p. 19 and marking fields p. 21. UBX-18010802 R13 applies to 02B-00 at p. 2. Layout pp. 96&#x2013;100. https://docs.sparkfun.com/SparkFun_RTK_EVK/assets/component_documentation/ZED-F9P_IntegrationManual_UBX-18010802.pdf





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_gnss_rtk_u_blox_zed_f9p_02b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `gnss` |
| 4 | `rtk` |
| 14 | `u_blox` |
| 15 | `zed_f9p_02b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_gnss_rtk_u_blox_zed_f9p_02b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_gnss_rtk_u_blox_zed_f9p_02b.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_gnss_rtk_u_blox_zed_f9p_02b)



[Browse this category](../../navigation/electronic/module/gnss/rtk/u_blox/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).