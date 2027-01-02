# Microchip MCP23017-E/ML I&#x00B2;C port expander

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/gpio_expander/qfn_28/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3458WZ`** or the three words **exist region cost**.






## Drawing and model handoff

- **dimensions** — Body 6 &#x00D7; 6 mm. Height up to 1 mm. Pitch 0.65 mm. Exposed pad 3.7 &#x00D7; 3.7 mm.
- **land pattern** — 3.70 mm nominal physical paddle, optional 4.25 mm square copper. Peripheral pads 0.37 &#x00D7; 1.00 mm on 5.70 mm row centres.
- **marking** — "23017\nE/ML". Use QFN example. Omit lot code.
- **marking source** — datsheet.pdf p. 26
- **model reference** — Package_DFN_QFN:QFN-28-1EP_6x6mm_P0.65mm_EP4.25x4.25mm
- **open questions** — Check output-only pin types on any MCP23017 KiCad master before use.
- **orientation** — Pin 1 GPB4. EP 29 to VSS or open. Pins 4 and 24 outputs only.
- **package reference** — ML QFN, C04-105C and C04-2105A.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_interface_gpio_expander_qfn_28_microchip_mcp23017_e_ml` |
| Type | IC |
| Package / style | qfn 28 |
| Outline | 6 &#x00D7; 6 mm |
| Documented pins | 29 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C up to 1.7 MHz subject to supply |
| Operating temperature | &#x2212;40 to +125 &#x00B0;C |
| Port restriction | GPB7 and GPA7 are outputs only per revision D |
| Supply voltage | 1.8 to 5.5 V |





## Engineering drawings


[![Microchip MCP23017-E/ML I&#x00B2;C port expander A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.7 mm |
| Exposed Pad Width | 3.7 mm |
| Lead Pitch | 0.65 mm |
| Length | 6 mm |
| Maximum Height | 1 mm |
| Width | 6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MCP23017-E/ML` |
| JLCPCB | [`C639770`](https://jlcpcb.com/partdetail/C639770) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GPB4 | bidirectional |
| 2 | GPB5 | bidirectional |
| 3 | GPB6 | bidirectional |
| 4 | GPB7 | output |
| 5 | VDD | power_in |
| 6 | VSS | power_in |
| 7 | NC | no_connect |
| 8 | SCK | input |
| 9 | SDA | bidirectional |
| 10 | NC | no_connect |
| 11 | A0 | input |
| 12 | A1 | input |
| 13 | A2 | input |
| 14 | ~{RESET} | input |
| 15 | INTB | output |
| 16 | INTA | output |
| 17 | GPA0 | bidirectional |
| 18 | GPA1 | bidirectional |
| 19 | GPA2 | bidirectional |
| 20 | GPA3 | bidirectional |
| 21 | GPA4 | bidirectional |
| 22 | GPA5 | bidirectional |
| 23 | GPA6 | bidirectional |
| 24 | GPA7 | output |
| 25 | GPB0 | bidirectional |
| 26 | GPB1 | bidirectional |
| 27 | GPB2 | bidirectional |
| 28 | GPB3 | bidirectional |
| 29 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS20001952D pp. 1, 11, 26&#x2013;29 and 38. QFN ML. See Table 2-1 output restrictions.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_gpio_expander_qfn_28_microchip_mcp23017_e_ml)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `gpio_expander` |
| 5 | `qfn_28` |
| 14 | `microchip` |
| 15 | `mcp23017_e_ml` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_gpio_expander_qfn_28_microchip_mcp23017_e_ml.kicad_mod) |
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
| **Qfn-28-1ep 6x6mm p0.65mm ep4.25x4.25mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-28-1EP_6x6mm_P0.65mm_EP4.25x4.25mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_gpio_expander_qfn_28_microchip_mcp23017_e_ml)



[Browse this category](../../navigation/electronic/ic/interface/gpio_expander/qfn_28/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).