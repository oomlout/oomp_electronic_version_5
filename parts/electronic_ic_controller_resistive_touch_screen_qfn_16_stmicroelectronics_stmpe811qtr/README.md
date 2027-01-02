# STMicroelectronics STMPE811QTR resistive touch controller with 8 GPIO, QFN-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/controller/resistive_touch_screen/qfn_16/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`68BYRO`** or the three words **panic pig slight**.






## Drawing and model handoff

- **assembly** — Verify chip identification, pin 8 bias, EP, VIO and touch axis polarity. Do not substitute the 610 without reviewing firmware.
- **board evidence** — Rank 149. Both U2 values are STMPE811 but use STMPE610 devicesets. Legacy pin 8 called NC is IN0/GPIO0 on the 811. Pin 9 MODE high selects SPI. Both 1.50 mm centre lands float. Confirm fitted silicon and panel variant.
- **dimensions** — 3.00 &#x00D7; 3.00 &#x00D7; 0.90 mm typical. Paddle 1.80 mm nominal, 1.70&#x2013;1.90 mm range.
- **land pattern** — KiCad QFN16 with 1.80 mm centre land. Verify paddle connection before release. Pin table has no EP net.
- **marking** — JLCPCB C118017 photo 3 shows 811C below ST logo with dot upper left. Sample-specific suffix, check revisions. Omit logos and trace line. Page 59 for orientation.
- **model reference** — Nominal package from tables 25&#x2013;26. Moulding, lead ends, pin dot and finish simplified.
- **orientation** — Y-/GPIO7 at pin 1, upper left.
- **package reference** — STMPE811QTR 16-pin QFN on reel. Compare model with STMPE610 before choosing a board assignment.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_controller_resistive_touch_screen_qfn_16_stmicroelectronics_stmpe811qtr` |
| Type | IC |
| Package / style | qfn 16 |
| Outline | 3 &#x00D7; 3 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Adc | 8-input 12-bit |
| Interface | SPI or I&#x00B2;C |
| Supply voltage | 1.8 to 3.3 V |
| Touchscreen | 4-wire resistive |





## Engineering drawings


[![STMicroelectronics STMPE811QTR resistive touch controller with 8 GPIO, QFN-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 1.8 mm |
| Height | 0.9 mm |
| Lead Pitch | 0.5 mm |
| Length | 3 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `STMPE811QTR` |
| JLCPCB | [`C118017`](https://jlcpcb.com/partdetail/C118017) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Y-/GPIO7 | bidirectional |
| 2 | INT | open_collector |
| 3 | A0/MISO | bidirectional |
| 4 | SCLK | input |
| 5 | SDAT/CS | bidirectional |
| 6 | VCC | power_in |
| 7 | MOSI | input |
| 8 | IN0/GPIO0 | bidirectional |
| 9 | IN1/GPIO1/MODE | bidirectional |
| 10 | GND | power_in |
| 11 | IN2/GPIO2 | bidirectional |
| 12 | IN3/GPIO3 | bidirectional |
| 13 | X+/GPIO4 | bidirectional |
| 14 | VIO | power_in |
| 15 | Y+/GPIO5 | bidirectional |
| 16 | X-/GPIO6 | bidirectional |
| 17 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ST Doc ID 14489 Rev 6 September 2011. Order p. 1, pin assignments p. 7, outline and dimensions pp. 59&#x2013;60. JLCPCB C118017 photo 3.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_controller_resistive_touch_screen_qfn_16_stmicroelectronics_stmpe811qtr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `controller` |
| 4 | `resistive_touch_screen` |
| 5 | `qfn_16` |
| 14 | `stmicroelectronics` |
| 15 | `stmpe811qtr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_controller_resistive_touch_screen_qfn_16_stmicroelectronics_stmpe811qtr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_controller_resistive_touch_screen_qfn_16_stmicroelectronics_stmpe811qtr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_controller_resistive_touch_screen_qfn_16_stmicroelectronics_stmpe811qtr)



[Browse this category](../../navigation/electronic/ic/controller/resistive_touch_screen/qfn_16/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).