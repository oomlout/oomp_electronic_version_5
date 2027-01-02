# TE Connectivity 10142048-20 HTU31D digital humidity and temperature sensor, DFN-6 with ground pad, R400

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/dfn_6_ep/te_connectivity/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9QNPKN`** or the three words **whale brisk athlete**.






## Drawing and model handoff

- **assembly** — Verify physical orientation, strap, 100 nF bypass and thermal coupling. Solder ground pad for low self-heating boards, reconsider paste on hot boards per p. 16. No board wash or coating without port protection. Use no-clean process.
- **board evidence** — Adafruit HTU31D X1 R180. 1 SDA, 2 GND, 3 ADDR, 4 RESET, 5 VDD, 6 SCL agree. Source 2.50 mm row spacing, 1.20 &#x00D7; 2.40 centre land on no net. Its unrotated port artwork above pin 1 disagrees with Table 6. Follow the numbered pins. R400 selected as a documented order, original reel unknown.
- **dimensions** — 2.50 &#x00B1;0.05 mm square and 0.90 &#x00B1;0.05 mm high DFN. Contacts 0.30 &#x00D7; 0.40 mm. EP 1.20 &#x00D7; 2.10 mm with pin 1 chamfer. Port reference 0.86 &#x00D7; 0.66 mm.
- **land pattern** — Figure 15 rotated to Table 6. Six 0.60 &#x00D7; 0.50 mm lands on 0.80 pitch, 2.46 mm row spacing. 1.55 &#x00D7; 2.45 mm centre copper. Initial 71 % paste using two 1.25 &#x00D7; 1.08 mm windows for designs permitting EP soldering.
- **marking** — Laser marking per PDF pp. 15&#x2013;16. Print fixed first line HTU31. Omit the entire second line including D since it carries the year and day code.
- **model reference** — TE nominal DFN with offset rounded sensing port and chamfered ground. Port depth, inner field, chamfer extent and colours illustrative.
- **orientation** — Use Table 6 top view with port above legend. Pins 1 to 3 go up right side, pins 4 to 6 down left. EP chamfer by 1. The source EAGLE footprint needs a half-turn to match the numbering.
- **package reference** — TE HTU31D Rev 4, May 2022, digital section. PDF pp. 3&#x2013;6 ratings, 7 pin map, 8 address, 15 package, 16 marking and thermal rules, 17 copper, 18 handling, 19 orders.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | TE Connectivity |
| OOMP ID | `electronic_ic_sensor_humidity_temperature_dfn_6_ep_te_connectivity_10142048_20` |
| Type | IC |
| Package / style | dfn 6 ep |
| Outline | 2.5 &#x00D7; 2.5 mm |
| Documented pins | 7 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Exposed pad | Internally connected to GND. Catalogue pad 7 corresponds to unnumbered centre pad. |
| Humidity accuracy | Typically &#x00B1;2 %RH at 25 &#x00B0;C within rated accuracy range |
| Humidity range | 0 to 100 %RH |
| Interface | I&#x00B2;C 0x40 or 0x41 according to IC_Add |
| Operating temperature | &#x2212;40 to +125 &#x00B0;C |
| Supply voltage | 3.0 to 5.5 V |





## Engineering drawings


[![TE Connectivity 10142048-20 HTU31D digital humidity and temperature sensor, DFN-6 with ground pad, R400 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.1 mm |
| Exposed Pad Width | 1.2 mm |
| Height | 0.9 mm |
| Lead Pitch | 0.8 mm |
| Length | 2.5 mm |
| Port Length | 0.86 mm |
| Port Width | 0.66 mm |
| Width | 2.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `10142048-20` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SDA | bidirectional |
| 2 | GND | power_in |
| 3 | IC_Add | input |
| 4 | RST | input |
| 5 | VDD | power_in |
| 6 | SCL | input |
| 7 | EP_GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.te.com/en/product-CAT-HSC0007.html?&type=products&q=HTU31D)



TE HTU31D Rev 4, May 2022, digital section. PDF pp. 3&#x2013;6 ratings, 7 pin map, 8 address, 15 package, 16 marking and thermal rules, 17 copper, 18 handling, 19 orders.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_humidity_temperature_dfn_6_ep_te_connectivity_10142048_20)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `humidity_temperature` |
| 5 | `dfn_6_ep` |
| 14 | `te_connectivity` |
| 15 | `10142048_20` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_humidity_temperature_dfn_6_ep_te_connectivity_10142048_20.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_humidity_temperature_dfn_6_ep_te_connectivity_10142048_20.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_humidity_temperature_dfn_6_ep_te_connectivity_10142048_20)



[Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/dfn_6_ep/te_connectivity/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).