# u-blox ZOE-M8Q-0 miniature GNSS receiver, type ZOE-M8Q-0-10, 3 V

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/gnss/u_blox/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9LQJZF`** or the three words **wage betray stable**.






## Drawing and model handoff

- **assembly** — Verify strap configuration, D_SEL, converter, backup supply, RF matching and stencil. No G variant substitution.
- **board evidence** — Both IC-14251 source values explicitly identify type -0-10. RF 4=A4, external converter 26/27=H1/G1, backup 16=H9. SQI straps 29/31/46/47 grounded. Check flash configuration against integration manual.
- **dimensions** — Fig. 5. 4.5 mm square, 1.0 &#x00B1;0.1 high, 51 round 0.27 terminals on 0.5 pitch.
- **land pattern** — RF_GPS:ublox_ZOE_M8. Eagle numeric pins mapped by coordinate to A1&#x2013;J9. All 51 match after (&#x2212;0.004,+0.004) translation. Source diameter 0.25 vs KiCad 0.27.
- **marking** — Pp. 2, 29&#x2013;30. Type 010 and ZOEM8Q following M8G example in Fig. 7. New double ring at A1. Omit revision, lot, date and other production codes. Verify against stock.
- **model reference** — Fig. 5. Planar underside with 51 contacts, dark mould with substrate. Ring and line spacing approximate.
- **orientation** — A1 upper left viewed from top. Antenna A4. J1 and J2 VCC, H1 regulator output, G1 core. No row I.
- **package reference** — S-LGA51, 1000 per reel. Exclude M8G 1.8 V with supply input on H1.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | u-blox |
| OOMP ID | `electronic_module_gnss_u_blox_zoe_m8q_0` |
| Type | Module |
| Package / style | gnss |
| Outline | 4.5 &#x00D7; 4.5 mm |
| Documented pins | 51 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backup | 1.4 to 3.6 V |
| Core | 1.4 to 3.6 V |
| Function | Concurrent GNSS with TCXO, ROM, SAW and LNA. UART and DDC or SPI. External RF input. |
| Supply | 2.7 to 3.6 V |
| Temperature | -40 to +85 C |





## Engineering drawings


[![u-blox ZOE-M8Q-0 miniature GNSS receiver, type ZOE-M8Q-0-10, 3 V A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.0 mm |
| Land Diameter | 0.27 mm |
| Length | 4.5 mm |
| Pitch | 0.5 mm |
| Width | 4.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ZOE-M8Q-0` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A1 | GND | power_in |
| A2 | SDA/~{SPI_CS} | bidirectional |
| A3 | GND | passive |
| A4 | RF_IN | input |
| A5 | GND | passive |
| A6 | Reserved | no_connect |
| A7 | GND | passive |
| A8 | GND | passive |
| A9 | GND | passive |
| B1 | SCL/SPI_CLK | input |
| B9 | GND | passive |
| C1 | SQI_D1 | input |
| C3 | TIMEPULSE | output |
| C4 | ~{SAFEBOOT} | input |
| C5 | LNA_EN | output |
| C6 | PIO15 | bidirectional |
| C7 | GND | passive |
| C9 | GND | passive |
| D1 | SQI_D0 | bidirectional |
| D3 | ~{SQI_CS} | bidirectional |
| D4 | D_SEL | input |
| D6 | GND | passive |
| D9 | GND | passive |
| E1 | SQI_CLK | bidirectional |
| E3 | SQI_D2 | bidirectional |
| E7 | GND | passive |
| E9 | Reserved | no_connect |
| F1 | Reserved | no_connect |
| F3 | SQI_D3 | bidirectional |
| F4 | Reserved | no_connect |
| F6 | PIO14 | bidirectional |
| F7 | GND | passive |
| F9 | Reserved | no_connect |
| G1 | V_CORE | power_in |
| G3 | GND | passive |
| G4 | PIO13/EXTINT | input |
| G5 | Reserved | no_connect |
| G6 | GND | passive |
| G7 | GND | passive |
| G9 | Reserved | no_connect |
| H1 | V_DCDC_OUT | power_out |
| H9 | V_BCKP | power_in |
| J1 | VCC | power_in |
| J2 | VCC | passive |
| J3 | GND | passive |
| J4 | RXD/SPI_MOSI | input |
| J5 | TXD/SPI_MISO | output |
| J6 | ~{RESET} | input |
| J7 | RTC_I | input |
| J8 | RTC_O | output |
| J9 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.u-blox.com/en/product/zoe-m8-series)



u-blox UBX-16008094 R10 pp. 2, 17&#x2013;21, 24, 29&#x2013;30. ZOE-M8Q-0-10 type, ZOE-M8Q-0 ordering code. Check end of life.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_gnss_u_blox_zoe_m8q_0)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `gnss` |
| 14 | `u_blox` |
| 15 | `zoe_m8q_0` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_gnss_u_blox_zoe_m8q_0.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_gnss_u_blox_zoe_m8q_0.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_gnss_u_blox_zoe_m8q_0)



[Browse this category](../../navigation/electronic/module/gnss/u_blox/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).