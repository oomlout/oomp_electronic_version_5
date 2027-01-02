# NXP MC33926PNBR2 5 A peak brushed DC motor H-bridge, 32-pin power QFN

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/dc_motor/pqfn_32/nxp_semiconductors/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5DGPEI`** or the three words **meadow story position**.






## Drawing and model handoff

- **assembly** — Check current path and fanout. Tie AGND to PGND with low impedance. Fit 30&#x2013;100 nF from CCP to VPWR. Limit open-drain status pull-up current to under 0.5 mA.
- **board evidence** — Rank 171. All three drivers map odd CTRL to IN2 and even CTRL to IN1. OUT1 pins 12&#x2013;15 drive even P_OUT and OUT2 pins 27&#x2013;30 drive odd P_OUT. Confirm motor direction before assembly.
- **dimensions** — 8 mm square, 2.0&#x2013;2.2 mm height. Nominal 5 mm exposed pad with 0.5 mm corner cut.
- **land pattern** — Recentred Eagle pattern including four square corner pads. Added nine 1.30 mm square paste apertures at 1.55 mm pitch. Project-derived, not a vendor land pattern. Review stencil, vias, copper and heat dissipation before manufacture.
- **marking** — MC33926 from C729076 product photo. Omit logo, country and lot data.
- **model reference** — Nominal package with simplified corner metallization and lead contours.
- **orientation** — Top left IN2. Read with the pin one index at lower left.
- **package reference** — CASE 1536-04. Pin 1 is a corner terminal, seven additional contacts per side. Connect exposed pad 33 to AGND.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | NXP Semiconductors |
| OOMP ID | `electronic_ic_driver_dc_motor_pqfn_32_nxp_semiconductors_mc33926pnbr2` |
| Type | IC |
| Package / style | pqfn 32 |
| Outline | 8 &#x00D7; 8 mm |
| Documented pins | 33 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current | 5 A peak, thermal limits apply |
| Logic | 3 and 5 V compatible, PWM up to 20 kHz |
| Motor voltage | 5 to 28 V continuous, 40 V transient only |
| Temperature | -40 to +125 &#x00B0;C ambient |





## Engineering drawings


[![NXP MC33926PNBR2 5 A peak brushed DC motor H-bridge, 32-pin power QFN A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.1 mm |
| Lead Pitch | 0.8 mm |
| Length | 8 mm |
| Width | 8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MC33926PNBR2` |
| JLCPCB | [`C729076`](https://jlcpcb.com/partdetail/C729076) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | IN2 | input |
| 2 | IN1 | input |
| 3 | SLEW | input |
| 4 | VPWR | power_in |
| 5 | AGND | power_in |
| 6 | VPWR | power_in |
| 7 | INV | input |
| 8 | FB | output |
| 9 | NC | no_connect |
| 10 | EN | input |
| 11 | VPWR | power_in |
| 12 | OUT1 | output |
| 13 | OUT1 | output |
| 14 | OUT1 | output |
| 15 | OUT1 | output |
| 16 | ~D2 | input |
| 17 | NC | no_connect |
| 18 | PGND | power_in |
| 19 | PGND | power_in |
| 20 | PGND | power_in |
| 21 | ~SF | open_collector |
| 22 | PGND | power_in |
| 23 | PGND | power_in |
| 24 | PGND | power_in |
| 25 | NC | no_connect |
| 26 | D1 | input |
| 27 | OUT2 | output |
| 28 | OUT2 | output |
| 29 | OUT2 | output |
| 30 | OUT2 | output |
| 31 | VPWR | power_in |
| 32 | CCP | power_out |
| 33 | AGND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



NXP MC33926 Rev. 16. Table 1 p. 2 reel suffix, Fig. 3 p. 3 pinout, Figs. 16 and 17 pp. 19&#x2013;20 package CASE 1536-04, Fig. 25 p. 29 thermal guidance.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_dc_motor_pqfn_32_nxp_semiconductors_mc33926pnbr2)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `dc_motor` |
| 5 | `pqfn_32` |
| 14 | `nxp_semiconductors` |
| 15 | `mc33926pnbr2` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_dc_motor_pqfn_32_nxp_semiconductors_mc33926pnbr2.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_dc_motor_pqfn_32_nxp_semiconductors_mc33926pnbr2.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_dc_motor_pqfn_32_nxp_semiconductors_mc33926pnbr2)



[Browse this category](../../navigation/electronic/ic/driver/dc_motor/pqfn_32/nxp_semiconductors/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).