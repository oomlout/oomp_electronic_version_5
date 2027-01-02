# Texas Instruments DRV8411ARTER dual H-bridge driver with current regulation, WQFN-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/dual_h_bridge/wqfn_16/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`647UPT`** or the three words **orphan current isolate**.






## Drawing and model handoff

- **assembly** — Verify firmware direction and motor polarity. Check IPROPI resistors, VREF, fault pull-up, VM bulk and 100 nF bypass. Ground thermal pad and both power returns.
- **board evidence** — Rank 181. U7 and U8 use 0.90 &#x00D7; 0.29 mm pads and 1.60 mm ground EP mapped to 17. Pin 13 goes to nets named IN1 but is AIN2. Pin 14 goes to IN2 but is AIN1. Both B channels route BOUT2 to positive and BOUT1 to negative.
- **dimensions** — 3 mm square body, 0.8 mm maximum height. Pitch 0.50 mm.
- **land pattern** — TI pp. 47&#x2013;48. 0.60 &#x00D7; 0.24 mm lands and 1.68 mm exposed pad with single 1.55 mm paste aperture, 0.125 mm stencil. Review thermal vias separately.
- **marking** — TI p. 42 and C18816315 show 8411A. Keep dot above first line, omit TI logo and traceability text.
- **model reference** — TI outline at maximum height with nominal lands, side metal option 1. Edge radii illustrative.
- **orientation** — PGNDA on pin 1, index upper left when reading.
- **package reference** — RTE0016C exposed pad 1.68 mm square. Exclude other RTE versions and differently pinned PowerPAD packages.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_driver_dual_h_bridge_wqfn_16_texas_instruments_drv8411arter` |
| Type | IC |
| Package / style | wqfn 16 |
| Outline | 3 &#x00D7; 3 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current | 4 A peak, thermal limits apply |
| Logic | 1.8, 3.3 and 5 V PWM inputs |
| Motor voltage | 1.65 to 11 V |
| On resistance | 400 m&#x03A9; typical high plus low side at 25 &#x00B0;C |





## Engineering drawings


[![Texas Instruments DRV8411ARTER dual H-bridge driver with current regulation, WQFN-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.8 mm |
| Lead Pitch | 0.5 mm |
| Length | 3 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `DRV8411ARTER` |
| JLCPCB | [`C18816315`](https://jlcpcb.com/partdetail/C18816315) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PGNDA | power_in |
| 2 | AOUT2 | output |
| 3 | BOUT2 | output |
| 4 | PGNDB | power_in |
| 5 | BOUT1 | output |
| 6 | ~FAULT | open_collector |
| 7 | BIN1 | input |
| 8 | BIN2 | input |
| 9 | BIPROPI | output |
| 10 | VM | power_in |
| 11 | GND | power_in |
| 12 | AIPROPI | output |
| 13 | AIN2 | input |
| 14 | AIN1 | input |
| 15 | VREF | input |
| 16 | AOUT1 | output |
| 17 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI DRV8411A ZHCSOS2B. Fig. 5-2 and pin table pp. 3&#x2013;4. RTE order and marking p. 42. RTE0016C outline, PCB and stencil pp. 46&#x2013;48.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_dual_h_bridge_wqfn_16_texas_instruments_drv8411arter)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `dual_h_bridge` |
| 5 | `wqfn_16` |
| 14 | `texas_instruments` |
| 15 | `drv8411arter` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_dual_h_bridge_wqfn_16_texas_instruments_drv8411arter.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_dual_h_bridge_wqfn_16_texas_instruments_drv8411arter.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_dual_h_bridge_wqfn_16_texas_instruments_drv8411arter)



[Browse this category](../../navigation/electronic/ic/driver/dual_h_bridge/wqfn_16/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).