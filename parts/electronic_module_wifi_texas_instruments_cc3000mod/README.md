# Texas Instruments CC3000MOD SimpleLink Wi-Fi module, SPI, 46 lands

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`48UOYG`** or the three words **holiday mention near**.






## Drawing and model handoff

- **assembly** — Link WL_EN1 to WL_EN2. Ground 21. Link 27&#x2013;28 and 29&#x2013;30 via 0 ohm. Confirm VIO_HOST, RF keepouts, boot sequence and firmware. Legacy use only.
- **board evidence** — Rank 145. Both legacy footprints place the outer central ground rows at &#x00B1;2.65 mm, 0.95 mm inboard of Fig. 2. Review copper and paste before use. Pins 5 and 7 have different nets. Verify link and 1.8 V test levels.
- **dimensions** — 16.30 &#x00D7; 13.50 &#x00D7; 2.00 mm. Long side vertical for PCB and horizontal for label.
- **land pattern** — Fig. 2. Signal pitch 1.20 mm, six inner grounds centred at x &#x00B1;2.15, y 0 and &#x00B1;3.60. Check shield clearance and stencil.
- **marking** — TI Fig. 8 CC3000MOD on the shield. Omit logo and YYWWSSF. Adafruit 1469-02 shows an alternate regulatory legend. No certification claims.
- **model reference** — Fig. 7 envelope and Fig. 2 lands. Illustrative shield radius, substrate thickness and index. Display rotated counterclockwise from the footprint.
- **orientation** — Figure 2 pin 1 below corner 43. Figure 8 rotated for readable text with dot at lower left.
- **package reference** — CC3000MOD 46-land module. Not the 126-ball IC.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_module_wifi_texas_instruments_cc3000mod` |
| Type | Module |
| Package / style | wifi |
| Outline | 16.3 &#x00D7; 13.5 mm |
| Documented pins | 46 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | 50 ohm, single ended |
| Interface | SPI |
| Supply voltage | VBAT_IN 2.7 to 4.8 V |
| Temperature | -20 to +70 &#x00B0;C |





## Engineering drawings


[![Texas Instruments CC3000MOD SimpleLink Wi-Fi module, SPI, 46 lands A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2 mm |
| Lead Pitch | 1.2 mm |
| Length | 16.3 mm |
| Width | 13.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CC3000MOD` |
| JLCPCB | [`C5611772`](https://jlcpcb.com/partdetail/C5611772) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | Reserved_1 | passive |
| 3 | NC | no_connect |
| 4 | Reserved_2 | passive |
| 5 | WL_EN2 | input |
| 6 | WL_RS232_TX | output |
| 7 | WL_EN1 | input |
| 8 | WL_RS232_RX | input |
| 9 | GND | power_in |
| 10 | GND | power_in |
| 11 | GND | power_in |
| 12 | SPI_CS | input |
| 13 | SPI_DOUT | output |
| 14 | SPI_IRQ | output |
| 15 | SPI_DIN | input |
| 16 | GND | power_in |
| 17 | SPI_CLK | input |
| 18 | GND | power_in |
| 19 | VBAT_IN | power_in |
| 20 | GND | power_in |
| 21 | EXT_32K | passive |
| 22 | GND | power_in |
| 23 | VIO_HOST | power_in |
| 24 | Reserved_3 | passive |
| 25 | GND | power_in |
| 26 | VBAT_SW_EN | input |
| 27 | SDA_EEPROM | bidirectional |
| 28 | SDA_CC3000 | bidirectional |
| 29 | SCL_EEPROM | bidirectional |
| 30 | SCL_CC3000 | bidirectional |
| 31 | GND | power_in |
| 32 | GND | power_in |
| 33 | GND | power_in |
| 34 | GND | power_in |
| 35 | RF_ANT | passive |
| 36 | GND | power_in |
| 37 | GND | power_in |
| 38 | GND | power_in |
| 39 | GND | power_in |
| 40 | GND | power_in |
| 41 | GND | power_in |
| 42 | GND | power_in |
| 43 | GND | power_in |
| 44 | GND | power_in |
| 45 | GND | power_in |
| 46 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI SWRS126 Nov 2012. Fig. 2 and table 1 pp. 3&#x2013;4, mechanical outline p. 10, marking and tray order p. 11. Package addendum 2015 NRND.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_texas_instruments_cc3000mod)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 14 | `texas_instruments` |
| 15 | `cc3000mod` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_texas_instruments_cc3000mod.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_texas_instruments_cc3000mod.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_texas_instruments_cc3000mod)



[Browse this category](../../navigation/electronic/module/wifi/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).