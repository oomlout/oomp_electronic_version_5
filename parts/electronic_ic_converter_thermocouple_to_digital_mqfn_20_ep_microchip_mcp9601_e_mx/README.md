# Microchip MCP9601-E/MX thermocouple converter with fault detection MQFN-20 EP

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/converter/thermocouple_to_digital/mqfn_20_ep/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6D9V6L`** or the three words **permit sister praise**.






## Drawing and model handoff

- **assembly** — Verify VSENSE network, VIN rail and bus pull-ups. Check ADDR bias. Keep cold junction isothermal. Solder pad 21 to ground. Do not substitute MCP9600 without checking pins 6, 7 and 9.
- **board evidence** — Adafruit IC1 P$1&#x2013;20 match numbered pins. THRM grounded, 3.35 square. 0.40 &#x00D7; 0.75 lands on 4.70 centres. VSENSE routed at 6, SC/OC alerts 7/9 open, 8 VIN, 11/12/14/15 alerts, 16 ADDR and 19/20 SCL/SDA.
- **dimensions** — C04-186B pp. 51&#x2013;52. 5 &#x00D7; 5, height 0.90&#x2013;1.00 nominal 0.95, pitch 0.65, 0.30 &#x00D7; 0.40 nominal terminals and 3.15&#x2013;3.35 square EP.
- **land pattern** — P. 53 suggests 0.40 &#x00D7; 0.55 lands on 4.50 centres. KiCad 0.30 &#x00D7; 0.80 on 4.90 centres. Both use 3.35 square centre pad. Verify solder coverage and vias.
- **marking** — 9601 per p. 49 and C5229264 front with upper-left pin-one dot. Offset to left. Exclude logo, date and trace line.
- **model reference** — 2017 KiCad StepUp QFN-20 with 3.35 square EP at upper limit. Scale Z only from measured 0.77 to nominal 0.95 for display. Index at (&#x2212;1.90, +1.90).
- **orientation** — Top view p. 17. Pin 1 GND upper left on drawing, board and KiCad. Pin 2 VIN+, 4 VIN&#x2212;. Ground 10 and 18 even though they are not electrical returns. Ground EP 21. Explicit pins replace the grouped GND number in KiCad MCP96xx01x-x-MX.
- **package reference** — MX 20-lead MQFN per p. 58. Mechanical pages label this outline NU. Adafruit uses VQFN20_5MM. Select E/MX without assuming historical packing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_converter_thermocouple_to_digital_mqfn_20_ep_microchip_mcp9601_e_mx` |
| Type | IC |
| Package / style | mqfn 20 ep |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 21 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Input | One K, J, T, N, S, E, B or R thermocouple. Cold-junction compensation and open or short detection. |
| Interface | I&#x00B2;C with eight address levels and four programmable alerts |
| Supply | 2.7&#x2013;5.5 V |
| Temperature | &#x2212;40 to 125 &#x00B0;C device operating range |





## Engineering drawings


[![Microchip MCP9601-E/MX thermocouple converter with fault detection MQFN-20 EP A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.25 mm |
| Exposed Pad Width | 3.25 mm |
| Height | 0.95 mm |
| Lead Pitch | 0.65 mm |
| Length | 5.0 mm |
| Maximum Height | 1.0 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MCP9601-E/MX` |
| JLCPCB | [`C5229264`](https://jlcpcb.com/partdetail/C5229264) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | V_{IN}+ | input |
| 3 | GND | power_in |
| 4 | V_{IN}- | input |
| 5 | GND | power_in |
| 6 | V_{SENSE} | input |
| 7 | SC_Alert | output |
| 8 | V_{DD} | power_in |
| 9 | OC_Alert | output |
| 10 | GND | power_in |
| 11 | Alert_1 | output |
| 12 | Alert_2 | output |
| 13 | GND | power_in |
| 14 | Alert_3 | output |
| 15 | Alert_4 | output |
| 16 | ADDR | input |
| 17 | GND | power_in |
| 18 | GND | power_in |
| 19 | SCL | input |
| 20 | SDA | bidirectional |
| 21 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS20005426J pp. 1, 17&#x2013;18, 49, 51&#x2013;53 and 58. LCSC C5229264 front in queue/301_600/evidence/581/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_converter_thermocouple_to_digital_mqfn_20_ep_microchip_mcp9601_e_mx)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `converter` |
| 4 | `thermocouple_to_digital` |
| 5 | `mqfn_20_ep` |
| 14 | `microchip` |
| 15 | `mcp9601_e_mx` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_converter_thermocouple_to_digital_mqfn_20_ep_microchip_mcp9601_e_mx.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_converter_thermocouple_to_digital_mqfn_20_ep_microchip_mcp9601_e_mx.kicad_mod) |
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
| **Qfn-20-1ep 5x5mm p0.65mm ep3.35x3.35mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-20-1EP_5x5mm_P0.65mm_EP3.35x3.35mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_converter_thermocouple_to_digital_mqfn_20_ep_microchip_mcp9601_e_mx)



[Browse this category](../../navigation/electronic/ic/converter/thermocouple_to_digital/mqfn_20_ep/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).