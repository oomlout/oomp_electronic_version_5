# Microchip PIC16F1455-I/ML 8-bit USB microcontroller, QFN-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_pic/qfn_16/microchip_technology/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8HE2GX`** or the three words **sunny envelope amateur**.






## Drawing and model handoff

- **assembly** — Hold board sign-off until exposed pad, VUSB3V3 capacitor and programming configuration are verified. Do not infer a net for the thermal metal. Leave NC pins 14 and 15 open.
- **board evidence** — Rank 229 QFN-16-1EP. Export shows sixteen 0.80 &#x00D7; 0.35 mm lands at &#x00B1;2 mm. USB on 11/12, ICSP on 8/9, 3.3 V on 16. No separately numbered EP in supplied pads.
- **dimensions** — 4 &#x00D7; 4 &#x00D7; 0.90 mm. Terminal pitch 0.65 mm, exposed square 2.65 mm nominal, 2.50&#x2013;2.80 mm limits.
- **land pattern** — KiCad 0.825 &#x00D7; 0.30 mm at &#x00B1;1.9625 mm with 2.70 mm EP. Check centre pad treatment separately.
- **marking** — C144343 shows PIC16 over F1455 over I/ML, industrial variant of the p. 377 E/ML example. Omit compliance symbol, date and trace lines.
- **model reference** — C04-127B nominal QFN. Contact fillets and indicator simplified.
- **orientation** — Pin 1 RA5 upper left. Marking upright in C144343 view 3.
- **package reference** — ML 16-lead QFN with pad 17 as CAD identifier. Custom symbol retains pins 14 and 15 and exposed metal absent from the library pin list.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip Technology |
| OOMP ID | `electronic_ic_microcontroller_8_bit_pic_qfn_16_microchip_technology_pic16f1455_i_ml` |
| Type | IC |
| Package / style | qfn 16 |
| Outline | 4 &#x00D7; 4 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | USB device, EUSART, MSSP, ICSP |
| Supply voltage | 2.3 to 5.5 V, check USB-specific limits |
| Temperature | -40 to +85 &#x00B0;C |





## Engineering drawings


[![Microchip PIC16F1455-I/ML 8-bit USB microcontroller, QFN-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 2.65 mm |
| Height | 0.9 mm |
| Lead Pitch | 0.65 mm |
| Length | 4 mm |
| Width | 4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PIC16F1455-I/ML` |
| JLCPCB | [`C144343`](https://jlcpcb.com/partdetail/C144343) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RA5/CLKIN | bidirectional |
| 2 | RA4/CLKOUT | bidirectional |
| 3 | RA3/MCLR/VPP | input |
| 4 | RC5/RX | bidirectional |
| 5 | RC4/TX | bidirectional |
| 6 | RC3 | bidirectional |
| 7 | RC2 | bidirectional |
| 8 | RC1/ICSPCLK | bidirectional |
| 9 | RC0/ICSPDAT | bidirectional |
| 10 | VUSB3V3 | power_out |
| 11 | RA1/D- | bidirectional |
| 12 | RA0/D+ | bidirectional |
| 13 | VSS | power_in |
| 14 | NC | no_connect |
| 15 | NC | no_connect |
| 16 | VDD | power_in |
| 17 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS40001639B, Fig. 2 p. 3, Table 2 p. 6, marking p. 377 and C04-127B p. 385. C144343 view 3.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_8_bit_pic_qfn_16_microchip_technology_pic16f1455_i_ml)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `8_bit_pic` |
| 5 | `qfn_16` |
| 14 | `microchip_technology` |
| 15 | `pic16f1455_i_ml` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_8_bit_pic_qfn_16_microchip_technology_pic16f1455_i_ml.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_8_bit_pic_qfn_16_microchip_technology_pic16f1455_i_ml.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_8_bit_pic_qfn_16_microchip_technology_pic16f1455_i_ml)



[Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_pic/qfn_16/microchip_technology/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).