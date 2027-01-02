# Microchip MCP23017-E/SS 16-bit I&#x00B2;C GPIO expander

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/gpio_expander/ssop_28/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4PEOFT`** or the three words **joy stamp weasel**.






## Drawing and model handoff

- **board evidence** — Both IC1 references have 26 matching signal names and no net on 11 or 14. They use 7.25 mm rows and 0.40 &#x00D7; 1.50 mm pads. Board assignment and assembly remain open.
- **dimensions** — Body 10.20 &#x00D7; 5.30 mm nominal, 7.80 mm lead span, 2.00 mm maximum height. Pitch 0.65 mm.
- **land pattern** — Page 36 gives 7.00 mm between rows, 0.45 &#x00D7; 1.85 mm maximum pads. KiCad uses 7.00 mm and 0.40 &#x00D7; 1.90 mm. Review the extra 0.05 mm length for assembly.
- **marking** — Page 26 shows MCP23017 over E/SS, with pin 1 at bottom left. Omit the optional finish symbol, logo and variable trace code.
- **marking source** — datsheet.pdf p. 26, 28-lead SSOP example.
- **model reference** — KiCad SSOP-28_5.3x10.2mm_P0.65mm. Scale 2.10 mm STEP height to the documented 2.00 mm maximum.
- **orientation** — Top view with pin 1 by the index dot. Number down the left row when the package long axis is vertical. Pins 11 and 14 are NC. Pin 12 is the I&#x00B2;C clock, labelled SCK in the KiCad symbol.
- **package reference** — DS20001952D SSOP, C04-073 Rev C, pp. 34&#x2013;35.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_interface_gpio_expander_ssop_28_microchip_mcp23017_e_ss` |
| Type | IC |
| Package / style | ssop 28 |
| Outline | 10.2 &#x00D7; 5.3 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C up to 1.7 MHz subject to supply |
| Operating temperature | &#x2212;40 to +125 &#x00B0;C |
| Port restriction | GPB7 and GPA7 are outputs only per revision D |
| Supply voltage | 1.8 to 5.5 V |





## Engineering drawings


[![Microchip MCP23017-E/SS 16-bit I&#x00B2;C GPIO expander A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

E temperature range, SS package. No distributor code assigned. Do not substitute the ML package or use its pin numbering.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.65 mm |
| Length | 10.2 mm |
| Maximum Height | 2.0 mm |
| Overall Width Across Leads | 7.8 mm |
| Width | 5.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MCP23017-E/SS` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GPB0 | bidirectional |
| 2 | GPB1 | bidirectional |
| 3 | GPB2 | bidirectional |
| 4 | GPB3 | bidirectional |
| 5 | GPB4 | bidirectional |
| 6 | GPB5 | bidirectional |
| 7 | GPB6 | bidirectional |
| 8 | GPB7 | output |
| 9 | VDD | power_in |
| 10 | VSS | power_in |
| 11 | NC | no_connect |
| 12 | SCL | input |
| 13 | SDA | bidirectional |
| 14 | NC | no_connect |
| 15 | A0 | input |
| 16 | A1 | input |
| 17 | A2 | input |
| 18 | RESET | input |
| 19 | INTB | output |
| 20 | INTA | output |
| 21 | GPA0 | bidirectional |
| 22 | GPA1 | bidirectional |
| 23 | GPA2 | bidirectional |
| 24 | GPA3 | bidirectional |
| 25 | GPA4 | bidirectional |
| 26 | GPA5 | bidirectional |
| 27 | GPA6 | bidirectional |
| 28 | GPA7 | output |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://jlc-prod-smt.oss-eu-central-1.aliyuncs.com/smtDataManualFile/8588940865410228224-C639770.pdf#page=38)



Microchip DS20001952D pp. 1 and 11 for SSOP pins and port restrictions, p. 26 for the mark, pp. 34&#x2013;36 for package and land pattern, p. 38 for the exact order. Family document reused from the QFN version.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_gpio_expander_ssop_28_microchip_mcp23017_e_ss)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `gpio_expander` |
| 5 | `ssop_28` |
| 14 | `microchip` |
| 15 | `mcp23017_e_ss` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout and scale reference** | <img src="data/display_render/pinout_preview.webp" alt="Pinout and scale reference" width="160"> | [BLEND](data/display_render/pinout.blend) · [PNG](data/display_render/pinout.png) · [Preview](data/display_render/pinout_preview.webp) |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_gpio_expander_ssop_28_microchip_mcp23017_e_ss.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_gpio_expander_ssop_28_microchip_mcp23017_e_ss.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Pinout sources and scene settings** | — | [JSON](data/display_render/pinout_manifest.json) |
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
| **Ssop-28 5.3x10.2mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SSOP-28_5.3x10.2mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_gpio_expander_ssop_28_microchip_mcp23017_e_ss)



[Browse this category](../../navigation/electronic/ic/interface/gpio_expander/ssop_28/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).