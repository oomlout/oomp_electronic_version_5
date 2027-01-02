# Nexperia 74HC4052D,653 dual four-channel analogue multiplexer and demultiplexer, SO16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/logic/dual_4_channel_analog_multiplexer_demultiplexer/soic_16/nexperia/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2U4QFV`** or the three words **emerge produce sword**.






## Drawing and model handoff

- **assembly** — Verify HC input levels, analogue swing, boot strapping and part suffix. Do not substitute 74HCT at 3.3 V.
- **board evidence** — Four IC-13103 sites explicitly specify 74HC4052D, VEE and enable tied to ground, 3.3 V supply. S1 pin 9 and S0 pin 10. No separate MPN field.
- **dimensions** — 3.8 to 4.0 x 9.8 to 10.0 body, span 5.8 to 6.2 and height max 1.75.
- **land pattern** — Source SO16 at 1.27 pitch, 0.60 x 1.20 on 5.60 row centres. Check toe and heel against longer KiCad pads.
- **marking** — Nexperia product page, active order 933714830653, Marking column 74HC4052D. Omit reel suffix and production codes. Text size and placement illustrative.
- **model reference** — KiCad SOIC-16 within p. 19 envelope. Generic lead bends and pin recess.
- **orientation** — Pin 1 upper left. Rotate counterclockwise to put pin 1 at lower left as on source boards.
- **package reference** — SO16 SOT109-1, 2500 reel. Distinct from 74HC4052PW,118 TSSOP and Texas Instruments CD74HC4052M96.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Nexperia |
| OOMP ID | `electronic_ic_logic_dual_4_channel_analog_multiplexer_demultiplexer_soic_16_nexperia_74hc4052d_653` |
| Type | IC |
| Package / style | soic 16 |
| Outline | 9.80&#x2013;10.00 &#x00D7; 5.80&#x2013;6.20 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Logic | HC, active-low enable, S1 and S0 select both channels |
| Operating temperature | -40 to +125 C |
| Signal range | VEE to VCC |
| Supply | VCC relative to both GND and VEE 2 to 10 V per Table 5 |





## Engineering drawings


[![Nexperia 74HC4052D,653 dual four-channel analogue multiplexer and demultiplexer, SO16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 3.9 mm |
| Height | 1.75 mm |
| Lead Pitch | 1.27 mm |
| Length | 6.0 mm |
| Width | 9.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `74HC4052D,653` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | 2Y0 | bidirectional |
| 2 | 2Y2 | bidirectional |
| 3 | 2Z | bidirectional |
| 4 | 2Y3 | bidirectional |
| 5 | 2Y1 | bidirectional |
| 6 | ~{E} | input |
| 7 | VEE | power_in |
| 8 | GND | power_in |
| 9 | S1 | input |
| 10 | S0 | input |
| 11 | 1Y3 | bidirectional |
| 12 | 1Y0 | bidirectional |
| 13 | 1Z | bidirectional |
| 14 | 1Y1 | bidirectional |
| 15 | 1Y2 | bidirectional |
| 16 | VCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.nexperia.com/product/74HC4052D)



Nexperia 74HC_HCT4052 Rev 15. SO16 p. 2, pin and function p. 5, operating conditions p. 6, SOT109-1 p. 19. Product page 933714830653 marking column.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_logic_dual_4_channel_analog_multiplexer_demultiplexer_soic_16_nexperia_74hc4052d_653)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `logic` |
| 4 | `dual_4_channel_analog_multiplexer_demultiplexer` |
| 5 | `soic_16` |
| 14 | `nexperia` |
| 15 | `74hc4052d_653` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_logic_dual_4_channel_analog_multiplexer_demultiplexer_soic_16_nexperia_74hc4052d_653.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_logic_dual_4_channel_analog_multiplexer_demultiplexer_soic_16_nexperia_74hc4052d_653.kicad_mod) |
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
| **Soic-16 3.9x9.9mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-16_3.9x9.9mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_logic_dual_4_channel_analog_multiplexer_demultiplexer_soic_16_nexperia_74hc4052d_653)



[Browse this category](../../navigation/electronic/ic/logic/dual_4_channel_analog_multiplexer_demultiplexer/soic_16/nexperia/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).