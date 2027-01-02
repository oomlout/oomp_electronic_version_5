# Trimble Copernicus II GPS receiver module 63530-00

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/gps/trimble/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`80TQQM`** or the three words **snow virus oil**.






## Drawing and model handoff

- **assembly** — Hold assembly. Do not use reserved breakouts. Tie XSTANDBY high if unused and check RF layout and antenna detection. Verify stencil and ensure bare laminate under module by manually opening mask across the central keepout.
- **board evidence** — U1 on sparkfun_copernicus_ii_dip_module_copernicus_dip_breakout. COPERNICUS 28 pads on 1.27 pitch. RF input 3, LNA 5, VBAT 6, antenna open/short 7/8, reset 11, VCC 12, standby 16, PPS 19, RX B/A 20/21, TX A/B 23/24. Eagle deviceset description explicitly identifies Copernicus II GPS and SKU GPS-07951. Trimble ordering table p. 49 specifies 63530-00. Reserved pins 9,10,17,18,22,25,26 go to header nets R1&#x2013;7.
- **dimensions** — Fig. 7.1 shielded 19 &#x00D7; 19 &#x00D7; 2.54 module with 28 castellations on 1.27 pitch, nominal 1.14 &#x00D7; 0.76 underside contacts. Shield relief, castellations, finish and substrate thickness illustrative.
- **land pattern** — Fig. 7.4 and original SparkFun Eagle. 28 copper lands 1.651 &#x00D7; 0.762 on pitch 1.27 and 18.3642 row spacing. Central front copper keepout. Manually clear solder mask there per Fig. 7.4. Standard 1:1 apertures require stencil review. For 5 &#x00B1; 1 mil foil see Fig. 7.5 and original Eagle stepped outer toe 0.9652 wide with 0.1016 extension, not generated.
- **marking** — Fig. 7.1 pin 1 index only. No variable label text reproduced.
- **model reference** — Fig. 7.1 shielded 19 &#x00D7; 19 &#x00D7; 2.54 module with 28 castellations on 1.27 pitch, nominal 1.14 &#x00D7; 0.76 underside contacts. Shield relief, castellations, finish and substrate thickness illustrative.
- **orientation** — Fig. 7.1 top view, pin 1 upper left proceeding down, 15 lower right. SparkFun footprint rotated a quarter turn relative to diagram.
- **package reference** — GPS


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Trimble |
| OOMP ID | `electronic_module_gps_trimble_63530_00` |
| Type | Module |
| Package / style | gps |
| Outline | 19.0 &#x00D7; 19.0 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | 50 ohm single-ended RF on pin 3 flanked by RF grounds 2 and 4. LNA_XEN is an active-low external LNA control signal. Provide external OPEN and SHORT detection if used. |
| Interface | Two serial ports with TSIP, TAIP and NMEA 0183 v3.0. PPS at 1 Hz. |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Supply current | 44 mA typical at 3.0 V |
| Supply voltage | 2.7&#x2013;3.3 V VCC and VBAT. 50 mV peak-to-peak ripple maximum from 1 Hz to 1 MHz. |





## Engineering drawings


[![Trimble Copernicus II GPS receiver module 63530-00 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.54 mm |
| Lead Pitch | 1.27 mm |
| Length | 19.0 mm |
| Pad Length | 1.651 mm |
| Pad Width | 0.762 mm |
| Row Spacing | 18.3642 mm |
| Width | 19.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `63530-00` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | RF_GND | power_in |
| 3 | RF_IN | input |
| 4 | RF_GND | power_in |
| 5 | ~{LNA_XEN} | output |
| 6 | VBAT | power_in |
| 7 | OPEN | input |
| 8 | SHORT | bidirectional |
| 9 | RESERVED1 | no_connect |
| 10 | RESERVED2 | no_connect |
| 11 | ~{XRESET} | input |
| 12 | VCC | power_in |
| 13 | GND | power_in |
| 14 | GND | power_in |
| 15 | GND | power_in |
| 16 | ~{XSTANDBY} | input |
| 17 | RESERVED3 | no_connect |
| 18 | RESERVED4 | no_connect |
| 19 | PPS | output |
| 20 | RXD_B | input |
| 21 | RXD_A | input |
| 22 | RESERVED5 | no_connect |
| 23 | TXD_A | output |
| 24 | TXD_B | output |
| 25 | RESERVED6 | no_connect |
| 26 | RESERVED7 | no_connect |
| 27 | GND | power_in |
| 28 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/copernicus-ii-hookup-guide/all)



Trimble Copernicus II receiver manual 63530-10 Rev B, PDF pp. 45, 49, 52&#x2013;54, 88, 90&#x2013;91.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_gps_trimble_63530_00)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `gps` |
| 14 | `trimble` |
| 15 | `63530_00` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_gps_trimble_63530_00.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_gps_trimble_63530_00.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_gps_trimble_63530_00)



[Browse this category](../../navigation/electronic/module/gps/trimble/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).