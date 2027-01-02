# Analog Devices LT3754EUH#PBF 16-channel LED driver with boost controller, QFN-32

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/led_boost_16_channel/qfn_32_ep/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`56TQ7M`** or the three words **lunar among uphold**.






## Drawing and model handoff

- **assembly** — Verify CTRL open-state operation, FAULT pull-up, switching current, OVP and thermal derating. Check LED strings and EP grounding. Confirm E grade over the required temperature range.
- **board evidence** — Adafruit Qualia Driver U1 LT3754 QFN32_5MM. All 33 positions agree. Channels 7/8 and 15/16 at 20V follow p. 8 unused-channel instructions. SYNC grounded. CTRL 29 open in board netlist. EP33 grounded.
- **dimensions** — UH nominal 5 &#x00D7; 5 mm body, 0.75 &#x00B1;0.05 mm height. KiCad model is 0.77 mm. Exposed ground pad 3.45 &#x00B1;0.10 mm square.
- **land pattern** — UH p. 28 shows 0.73 &#x00D7; 0.25 mm lands at 0.50 mm pitch with a 3.45 mm square exposed pad. Source 0.80 &#x00D7; 0.25 mm on 5.00 mm centres and 3.50 mm square ground copper.
- **marking** — LT3754 order table p. 2 mark 3754. Leave secondary grade and production codes off. Illustrative lettering.
- **model reference** — KiCad QFN-32-1EP_5x5mm_P0.5mm_EP3.45x3.45mm. Nominal display shape with schematic mould details. Typography and placement illustrative.
- **orientation** — Pin 1 LED1 upper left. EP33 GND must be soldered. Pins 1&#x2013;8 and 17&#x2013;24 sink string currents. VOUT monitors the externally boosted node.
- **package reference** — Linear Technology LT3754 3754fc. Order, pinout and marking p. 2, operating conditions p. 3, pin functions pp. 8&#x2013;9, UH outline p. 28.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_driver_led_boost_16_channel_qfn_32_ep_analog_devices_lt3754euh_pbf` |
| Type | IC |
| Package / style | qfn 32 ep |
| Outline | 5 &#x00D7; 5 mm |
| Documented pins | 33 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Channel current | 10 to 50 mA per LED string |
| String voltage | Up to 45 V |
| Supply voltage | 6 to 40 V with separate INTVCC, 4.5 to 13 V with VIN and INTVCC shorted |
| Switching frequency | 100 kHz to 1 MHz |





## Engineering drawings


[![Analog Devices LT3754EUH#PBF 16-channel LED driver with boost controller, QFN-32 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.45 mm |
| Exposed Pad Width | 3.45 mm |
| Height | 0.77 mm |
| Lead Pitch | 0.5 mm |
| Length | 5 mm |
| Maximum Height | 0.8 mm |
| Width | 5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LT3754EUH#PBF` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | LED1 | open_collector |
| 2 | LED2 | open_collector |
| 3 | LED3 | open_collector |
| 4 | LED4 | open_collector |
| 5 | LED5 | open_collector |
| 6 | LED6 | open_collector |
| 7 | LED7 | open_collector |
| 8 | LED8 | open_collector |
| 9 | SENSE | input |
| 10 | GATE | output |
| 11 | INTVCC | power_out |
| 12 | VIN | power_in |
| 13 | SHDN/UVLO | input |
| 14 | nFAULT | open_collector |
| 15 | SYNC | input |
| 16 | VOUT | input |
| 17 | LED9 | open_collector |
| 18 | LED10 | open_collector |
| 19 | LED11 | open_collector |
| 20 | LED12 | open_collector |
| 21 | LED13 | open_collector |
| 22 | LED14 | open_collector |
| 23 | LED15 | open_collector |
| 24 | LED16 | open_collector |
| 25 | RT | passive |
| 26 | VC | output |
| 27 | PWM | input |
| 28 | OVPSET | input |
| 29 | CTRL | input |
| 30 | TSET | input |
| 31 | VREF | power_out |
| 32 | ISET | passive |
| 33 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.analog.com/en/products/lt3754.html)



Linear Technology LT3754 3754fc. Order, pinout and marking p. 2, operating conditions p. 3, pin functions pp. 8&#x2013;9, UH outline p. 28.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_led_boost_16_channel_qfn_32_ep_analog_devices_lt3754euh_pbf)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `led_boost_16_channel` |
| 5 | `qfn_32_ep` |
| 14 | `analog_devices` |
| 15 | `lt3754euh_pbf` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_led_boost_16_channel_qfn_32_ep_analog_devices_lt3754euh_pbf.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_led_boost_16_channel_qfn_32_ep_analog_devices_lt3754euh_pbf.kicad_mod) |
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
| **Qfn-32-1ep 5x5mm p0.5mm ep3.45x3.45mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-32-1EP_5x5mm_P0.5mm_EP3.45x3.45mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_led_boost_16_channel_qfn_32_ep_analog_devices_lt3754euh_pbf)



[Browse this category](../../navigation/electronic/ic/driver/led_boost_16_channel/qfn_32_ep/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).