# HopeRF RFM22B-433-S2 433 MHz transceiver module, low-profile SMD

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/rf/hoperf/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4IVP9W`** or the three words **initial pony know**.






## Drawing and model handoff

- **assembly** — Verify band, allowed power, antenna clearance, controlled impedance feed and supply decoupling. Configure GPIO or external control so only the matching TX or RX select is high. Check shield shutdown control and solder fillets.
- **board evidence** — Both boards call the part RFM22-XXX-S2 with 3.3 V at 5. Breakout grounds SDN and separates GPIO and antenna switches. Shield U2 routes SDN2, GPIO0 to TX and GPIO1 to RX. Both SparkFun images show low crystal.
- **dimensions** — 16 &#x00D7; 16 &#x00D7; 1.9 mm including 1.0 substrate and 0.9 components. Eight &#x00D8;1 castellations on each edge at 2 pitch.
- **land pattern** — Use Shield U2 copper 2 &#x00D7; 1.3 on 16 rows, 2 pitch. Breakout uses 3 &#x00D7; 1.3 on 17 rows with same inner edges. Both match all 16 functions. Manufacturer gives module dimensions only.
- **marking** — RF22S on controller per SOS and SparkFun images, rotated 180&#x00B0; with respect to p.61. Add U1 and X2 by geometry. Omit lot, uncertain switch and variable crystal markings.
- **model reference** — Use p.65 board and crystal envelopes with populated layout guided by photos. Passives, traces, mask, solder, lettering and pin dot approximate.
- **orientation** — Top view ANT upper left followed by GND, RX_ANT and TX_ANT. Number down left then up right like SparkFun. SDN high shuts down. nSEL and nIRQ active low.
- **package reference** — HopeRF RFM22B low-profile S2 per pp.61 and 65. Do not use tall S1 or DIP drawings.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | HopeRF |
| OOMP ID | `electronic_module_rf_hoperf_rfm22b_433_s2` |
| Type | Module |
| Package / style | rf |
| Outline | 16.0 &#x00D7; 16.0 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna impedance ohm | 50 |
| Data rate | 0.123&#x2013;256 kbps |
| Interface | SPI |
| Maximum power dbm | 20 |
| Modulation | FSK, GFSK, OOK |
| Rf band mhz | 433 |
| Supply voltage | 1.8&#x2013;3.6 V, 3.3 V recommended |





## Engineering drawings


[![HopeRF RFM22B-433-S2 433 MHz transceiver module, low-profile SMD A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Castellation Diameter | 1.0 mm |
| Crystal Length | 5.0 mm |
| Crystal Width | 3.2 mm |
| Height | 1.9 mm |
| Lead Pitch | 2.0 mm |
| Length | 16.0 mm |
| Pcb Thickness | 1.0 mm |
| Width | 16.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RFM22B-433-S2` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ANT | passive |
| 2 | GND | power_in |
| 3 | RX_ANT | input |
| 4 | TX_ANT | input |
| 5 | VCC | power_in |
| 6 | GPIO0 | bidirectional |
| 7 | GPIO1 | bidirectional |
| 8 | GPIO2 | bidirectional |
| 9 | GND | power_in |
| 10 | SDO | output |
| 11 | SDI | input |
| 12 | SCLK | input |
| 13 | ~{NSEL} | input |
| 14 | ~{NIRQ} | output |
| 15 | SDN | input |
| 16 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.maritex.eu/en/product/hoperf-rfm22b-433-s2-rf-modules)



HopeRF RFM22B/23B v1.1 pp.1,61&#x2013;62,65,69. Maritex order, SOS photo, SparkFun WRL-10154 and RFM22 Shield board images. 433 band for nominal 434 MHz projects.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_rf_hoperf_rfm22b_433_s2)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `rf` |
| 14 | `hoperf` |
| 15 | `rfm22b_433_s2` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_rf_hoperf_rfm22b_433_s2.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_rf_hoperf_rfm22b_433_s2.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_rf_hoperf_rfm22b_433_s2)



[Browse this category](../../navigation/electronic/module/rf/hoperf/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).