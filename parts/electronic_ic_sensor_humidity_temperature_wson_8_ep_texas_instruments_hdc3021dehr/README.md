# Texas Instruments HDC3021DEHR humidity and temperature sensor with removable tape, WSON-8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/wson_8_ep/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6V679V`** or the three words **quiz rice drip**.






## Drawing and model handoff

- **assembly** — Strap both address inputs. X1.6 goes only to JP1.5. Connect unused nRESET to VDD per TI p. 4. Treat ALERT as push-pull. TI p. 4 permits an unsoldered EP, a floating land (preferred) or ground. Compare isolated paste and thermal path. Keep sensing surface free of flux and contaminants. Remove temporary tape after assembly before use.
- **board evidence** — Adafruit HDC3021 X1 WSON8 has HDC302X value. SDA, ADDR, ALERT, SCL, VCC, RESET, ADDR1, GND in manufacturer order. Original centre PAD isolated 1.0 &#x00D7; 1.9 mm, narrower than TI. Title selects peelable HDC3021 option.
- **dimensions** — DEH 2.5 &#x00B1;0.1 mm square, 0.7&#x2013;0.8 mm high after removing cover. Allow 1.04 mm maximum height with tape and room for removal tab.
- **land pattern** — DEH example pp. 45&#x2013;46 outer 0.60 &#x00D7; 0.25 mm lands at 2.30 mm row spacing. Exposed copper 1.20 &#x00D7; 1.90 with centred 1.13 &#x00D7; 1.71 paste window, nominal 85%. Stencil caption says pad 7 but both drawings identify centre as 9.
- **marking** — TI p. 50 fixed P H for HDC3021DEHR. Illustrative spacing on clear area outside opening. Production and date codes excluded.
- **model reference** — Post-assembly illustration with peelable cover removed. Cavity based on family section p. 41. Aperture finish and ink position illustrative.
- **orientation** — Top view pin 1 SDA upper left, 4 SCL lower left, 5 VDD lower right. Pad 9 is optional thermal contact, separate from pin 7 ADDR1 per outline and stencil figures.
- **package reference** — TI SNAS778D revised July 2024. Pin functions p. 4, layout pp. 35&#x2013;37, DEH0008A-C01 pp. 44&#x2013;46, unprotected family cavity p. 41, order and mark p. 50.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_sensor_humidity_temperature_wson_8_ep_texas_instruments_hdc3021dehr` |
| Type | IC |
| Package / style | wson 8 ep |
| Outline | 2.5 &#x00D7; 2.5 mm |
| Documented pins | 9 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C addresses 0x44 to 0x47, push-pull ALERT |
| Relative humidity | 0 to 100% RH, &#x00B1;0.5% RH typical |
| Supply voltage | 1.62 to 5.5 V |
| Temperature | &#x2212;40 to +125 &#x00B0;C, &#x00B1;0.1 &#x00B0;C typical |





## Engineering drawings


[![Texas Instruments HDC3021DEHR humidity and temperature sensor with removable tape, WSON-8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 1.9 mm |
| Exposed Pad Width | 1.2 mm |
| Height | 0.75 mm |
| Lead Pitch | 0.5 mm |
| Length | 2.5 mm |
| Maximum Covered Height | 1.04 mm |
| Maximum Uncovered Height | 0.8 mm |
| Width | 2.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `HDC3021DEHR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SDA | bidirectional |
| 2 | ADDR | input |
| 3 | ALERT | output |
| 4 | SCL | input |
| 5 | VDD | power_in |
| 6 | nRESET | input |
| 7 | ADDR1 | input |
| 8 | GND | power_in |
| 9 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/HDC3021)



TI SNAS778D revised July 2024. Pin functions p. 4, layout pp. 35&#x2013;37, DEH0008A-C01 pp. 44&#x2013;46, unprotected family cavity p. 41, order and mark p. 50.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_humidity_temperature_wson_8_ep_texas_instruments_hdc3021dehr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `humidity_temperature` |
| 5 | `wson_8_ep` |
| 14 | `texas_instruments` |
| 15 | `hdc3021dehr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_humidity_temperature_wson_8_ep_texas_instruments_hdc3021dehr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_humidity_temperature_wson_8_ep_texas_instruments_hdc3021dehr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_humidity_temperature_wson_8_ep_texas_instruments_hdc3021dehr)



[Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/wson_8_ep/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).