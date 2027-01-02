# AzureWave AW-CU488 dual-band Wi-Fi and Bluetooth LE microcontroller module, LGA150

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi_bluetooth/azurewave/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1PPHLC`** or the three words **cloud inch earn**.






## Drawing and model handoff

- **assembly** — Isolate A7. Verify header routing before reuse. Keep metal and copper clear of antenna on all layers, review board edge placement and RF path. Footprint restricts outer layers only.
- **board evidence** — Reject automatic substitution on SparkFun Thing Plus U1 IC-16762. Pin A7 labelled PA28/RREF and routed to J7.5. P. 12 says NC floating with internal USB 12k pulldown. Other 149 terminals agree including 3V3 F1, VBAT_MEAS D2, CHIP_EN K11 and floating B3&#x2013;B9, H1&#x2013;2, J1&#x2013;13.
- **dimensions** — 36 x 18 &#x00B1;0.2, height 3.15 &#x00B1;0.25, board 1 &#x00B1;0.1. 10 x 15 contacts 0.75 diameter on 1.80 pitch. No I row.
- **land pattern** — P. 22 terminals centred on module. SparkFun U1 translate X +2.00 from source origin. 150 round 0.75 copper pads, 0.635 circular paste including polygon stroke. Outer copper keepout 8.314 x 18 at antenna per EAGLE restrict layers 41 and 42.
- **marking** — No lettering visible on shield in https://www.sparkfun.com/media/catalog/product/S/p/SparkFun_AzureWave_Thing_Plus_AW-CU488_01.jpg . Omit host silkscreen.
- **model reference** — P. 22 nominal envelope. Shield, antenna, RF socket, colour and plating illustrative, no functional RF geometry.
- **orientation** — A1 lower right in top view, antenna left. P. 22 bottom drawing mirrored in X. Photo 01 rotated counterclockwise.
- **package reference** — LGA150 with antenna and external coax connector. 500 units per reel.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | AzureWave |
| OOMP ID | `electronic_module_wifi_bluetooth_azurewave_aw_cu488` |
| Type | Module |
| Package / style | wifi bluetooth |
| Outline | 36.0 &#x00D7; 18.0 mm |
| Documented pins | 150 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Battery input | VBAT_MEAS ADC 5 V tolerant |
| Supply | 3.0&#x2013;3.6 V |
| Temperature | -20 to +85 C |
| Wireless | 802.11a/b/g/n 1T1R and BLE |





## Engineering drawings


[![AzureWave AW-CU488 dual-band Wi-Fi and Bluetooth LE microcontroller module, LGA150 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 3.15 mm |
| Length | 36.0 mm |
| Pitch | 1.8 mm |
| Width | 18.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AW-CU488` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A1 | GND | power_in |
| A10 | PA18 | bidirectional |
| A11 | PA16 | bidirectional |
| A12 | PA14 | bidirectional |
| A13 | PA12 | bidirectional |
| A14 | GND | power_in |
| A15 | GND | power_in |
| A2 | GND | power_in |
| A3 | PB1 | bidirectional |
| A4 | PB2 | bidirectional |
| A5 | PA25 | bidirectional |
| A6 | PA26 | bidirectional |
| A7 | NC | no_connect |
| A8 | PA30 | bidirectional |
| A9 | PA27 | bidirectional |
| B1 | PB3 | bidirectional |
| B10 | PA19 | bidirectional |
| B11 | PA17 | bidirectional |
| B12 | PA15 | bidirectional |
| B13 | PA13 | bidirectional |
| B14 | GND | power_in |
| B15 | GND | power_in |
| B2 | PB4 | bidirectional |
| B3 | NC | no_connect |
| B4 | NC | no_connect |
| B5 | NC | no_connect |
| B6 | NC | no_connect |
| B7 | NC | no_connect |
| B8 | NC | no_connect |
| B9 | NC | no_connect |
| C1 | PB5 | bidirectional |
| C10 | GND | power_in |
| C11 | GND | power_in |
| C12 | GND | power_in |
| C13 | GND | power_in |
| C14 | GND | power_in |
| C15 | GND | power_in |
| C2 | PB6 | bidirectional |
| C3 | GND | power_in |
| C4 | GND | power_in |
| C5 | GND | power_in |
| C6 | GND | power_in |
| C7 | GND | power_in |
| C8 | GND | power_in |
| C9 | GND | power_in |
| D1 | PB7 | bidirectional |
| D10 | GND | power_in |
| D11 | GND | power_in |
| D12 | GND | power_in |
| D13 | GND | power_in |
| D14 | GND | power_in |
| D15 | GND | power_in |
| D2 | VBAT_MEAS | input |
| D3 | GND | power_in |
| D4 | GND | power_in |
| D5 | GND | power_in |
| D6 | GND | power_in |
| D7 | GND | power_in |
| D8 | GND | power_in |
| D9 | GND | power_in |
| E1 | GND | power_in |
| E10 | GND | power_in |
| E11 | GND | power_in |
| E12 | GND | power_in |
| E13 | GND | power_in |
| E14 | GND | power_in |
| E15 | GND | power_in |
| E2 | GND | power_in |
| E3 | GND | power_in |
| E4 | GND | power_in |
| E5 | GND | power_in |
| E6 | GND | power_in |
| E7 | GND | power_in |
| E8 | GND | power_in |
| E9 | GND | power_in |
| F1 | 3V3 | power_in |
| F10 | GND | power_in |
| F11 | GND | power_in |
| F12 | GND | power_in |
| F13 | GND | power_in |
| F14 | GND | power_in |
| F15 | GND | power_in |
| F2 | GND | power_in |
| F3 | GND | power_in |
| F4 | GND | power_in |
| F5 | GND | power_in |
| F6 | GND | power_in |
| F7 | GND | power_in |
| F8 | GND | power_in |
| F9 | GND | power_in |
| G1 | GND | power_in |
| G10 | GND | power_in |
| G11 | GND | power_in |
| G12 | GND | power_in |
| G13 | GND | power_in |
| G14 | GND | power_in |
| G15 | GND | power_in |
| G2 | GND | power_in |
| G3 | GND | power_in |
| G4 | GND | power_in |
| G5 | GND | power_in |
| G6 | GND | power_in |
| G7 | GND | power_in |
| G8 | GND | power_in |
| G9 | GND | power_in |
| H1 | NC | no_connect |
| H10 | GND | power_in |
| H11 | GND | power_in |
| H12 | GND | power_in |
| H13 | GND | power_in |
| H14 | GND | power_in |
| H15 | GND | power_in |
| H2 | NC | no_connect |
| H3 | GND | power_in |
| H4 | GND | power_in |
| H5 | GND | power_in |
| H6 | GND | power_in |
| H7 | GND | power_in |
| H8 | GND | power_in |
| H9 | GND | power_in |
| J1 | NC | no_connect |
| J10 | NC | no_connect |
| J11 | NC | no_connect |
| J12 | NC | no_connect |
| J13 | NC | no_connect |
| J14 | GND | power_in |
| J15 | GND | power_in |
| J2 | NC | no_connect |
| J3 | NC | no_connect |
| J4 | NC | no_connect |
| J5 | NC | no_connect |
| J6 | NC | no_connect |
| J7 | NC | no_connect |
| J8 | NC | no_connect |
| J9 | NC | no_connect |
| K1 | PB22 | bidirectional |
| K10 | PA2 | bidirectional |
| K11 | CHIP_EN | input |
| K12 | PA7 | bidirectional |
| K13 | PA8 | bidirectional |
| K14 | GND | power_in |
| K15 | GND | power_in |
| K2 | PB23 | bidirectional |
| K3 | GND | power_in |
| K4 | GND | power_in |
| K5 | PB26 | bidirectional |
| K6 | PB29 | bidirectional |
| K7 | PB31 | bidirectional |
| K8 | PA0 | bidirectional |
| K9 | PA4 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-azurewave-thing-plus-aw-cu488.html)



AzureWave AW-CU488 Rev G DF standard pp. 1, 10&#x2013;18, 22&#x2013;23 via SparkFun. Cover and board AW-CU488 take precedence over inconsistent AW-CU448 overview.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_bluetooth_azurewave_aw_cu488)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi_bluetooth` |
| 14 | `azurewave` |
| 15 | `aw_cu488` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_bluetooth_azurewave_aw_cu488.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_bluetooth_azurewave_aw_cu488.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_bluetooth_azurewave_aw_cu488)



[Browse this category](../../navigation/electronic/module/wifi_bluetooth/azurewave/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).