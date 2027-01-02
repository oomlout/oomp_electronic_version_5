# Microchip MCP4728-E/UN quad 12-bit DAC with EEPROM MSOP-10

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/converter/digital_to_analog_quad/msop_10/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`IWWBAC`** or the three words **aspect reunion then**.






## Drawing and model handoff

- **assembly** — Bypass VDD with 0.1 &#x00B5;F close to pin 1. Verify bus pull-ups, LDAC state, EEPROM address and analog output loading. Pull RDY/BSY up when used despite generic output type in KiCad.
- **board evidence** — Adafruit MCP4728 IC1 MSOP10. 1 VCC, 2 SCL, 3 SDA, 4 LDAC, 5 RDY, 6&#x2013;9 VOUTA&#x2013;D, 10 GND. Lands 0.25 &#x00D7; 1.00 on 4.2262 centres narrower and shorter than recommended. Check solder coverage.
- **dimensions** — Microchip C04-021B p. 60. MSOP-10, 3 &#x00D7; 3 body, 4.90 lead span, 1.10 maximum height, 0.50 pitch, 0.15&#x2013;0.33 wide leads.
- **land pattern** — Microchip p. 61 shows 0.30 &#x00D7; 1.40 contacts on 4.40 centres. KiCad 0.35 &#x00D7; 1.50 on 4.20 centres. Same pitch.
- **marking** — 4728UN confirmed by p. 59 and C108207. Top line with pin-one dot lower left. Exclude YWWNNN and logo.
- **model reference** — KiCad MSOP-10 STEP at maximum height. No exposed pad.
- **orientation** — Pin 1 VDD lower left on p. 60 and board, upper left in KiCad. Pin 10 VSS opposite pin 1.
- **package reference** — MCP4728-E/UN default address option per p. 65. T packing has same marking. Explicit A0 and other factory address variants use other codes. Board does not prove packing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_converter_digital_to_analog_quad_msop_10_microchip_mcp4728_e_un` |
| Type | IC |
| Package / style | msop 10 |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 10 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C with EEPROM address bits default 000 (7-bit address 0x60). RDY/BSY open-drain. |
| Outputs | Four buffered 12-bit outputs. Internal 2.048 V reference with gain 1 or 2 or VDD reference. Allow output headroom. |
| Supply | 2.7&#x2013;5.5 V |
| Temperature | &#x2212;40 to 125 &#x00B0;C |





## Engineering drawings


[![Microchip MCP4728-E/UN quad 12-bit DAC with EEPROM MSOP-10 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.1 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.0 mm |
| Overall Width Across Leads | 4.9 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MCP4728-E/UN` |
| JLCPCB | [`C108207`](https://jlcpcb.com/partdetail/C108207) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD | power_in |
| 2 | SCL | input |
| 3 | SDA | bidirectional |
| 4 | ~{LDAC} | input |
| 5 | RDY/~{BSY} | output |
| 6 | VOUTA | output |
| 7 | VOUTB | output |
| 8 | VOUTC | output |
| 9 | VOUTD | output |
| 10 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS22187E pp. 1, 21&#x2013;22, 59&#x2013;61 and 65. LCSC C108207 front in queue/301_600/evidence/580/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_converter_digital_to_analog_quad_msop_10_microchip_mcp4728_e_un)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `converter` |
| 4 | `digital_to_analog_quad` |
| 5 | `msop_10` |
| 14 | `microchip` |
| 15 | `mcp4728_e_un` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_converter_digital_to_analog_quad_msop_10_microchip_mcp4728_e_un.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_converter_digital_to_analog_quad_msop_10_microchip_mcp4728_e_un.kicad_mod) |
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
| **Msop-10 3x3mm p0.5mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/MSOP-10_3x3mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_converter_digital_to_analog_quad_msop_10_microchip_mcp4728_e_un)



[Browse this category](../../navigation/electronic/ic/converter/digital_to_analog_quad/msop_10/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).