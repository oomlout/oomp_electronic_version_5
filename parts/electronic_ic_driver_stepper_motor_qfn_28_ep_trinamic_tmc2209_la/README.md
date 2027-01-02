# Trinamic TMC2209-LA two-phase stepper motor driver, STEP/DIR and UART, QFN-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/stepper_motor/qfn_28_ep/trinamic/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`DCLEEE`** or the three words **another amount obtain**.






## Drawing and model handoff

- **assembly** — Connect EP29 to GND plane with thermal vias. Review bypass and current sense loops, coil current and duty cycle. KiCad NC25 may be left open.
- **board evidence** — Adafruit X1. Outputs 1/21/24/26, BRA/BRB 23/27, VMOTOR 22/28, VDD 15, pump 4&#x2013;6, interface and control agree. CLK low. Pin 25 grounded as permitted p. 10 despite KiCad NC. Assembly and tray unconfirmed.
- **dimensions** — 0.85 mm nominal height, 0.25 x 0.40 leads on 0.50 pitch, 3.70 square slug.
- **land pattern** — KiCad 0.80 x 0.25 lands at radius 2.45 and pad 29 = 3.70 square. Original 0.85 x 0.27 at radius 2.40 with THERMAL 3.35 square. Recheck copper, paste and vias.
- **marking** — Section 22.2 gives TMC2209-LA. Omit lot and logo.
- **model reference** — Drawing-based QFN with 28 contacts and ground slug. Index, radii and lead ends illustrative.
- **orientation** — Top view pin 1 upper left. Lettering upright illustrative.
- **package reference** — QFN28 5 x 5 with larger thermal slug than TMC2208.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Trinamic |
| OOMP ID | `electronic_ic_driver_stepper_motor_qfn_28_ep_trinamic_tmc2209_la` |
| Type | IC |
| Package / style | qfn 28 ep |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 29 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Coil current | 1.4 A RMS design guideline, 2.0 A RMS duty limited, 2.8 A peak |
| Io supply | 3.0&#x2013;5.25 V active |
| Junction temperature | -40 to +125 C |
| Supply | 5.5&#x2013;29 V with internal regulator or 4.7&#x2013;5.4 V bridged |





## Engineering drawings


[![Trinamic TMC2209-LA two-phase stepper motor driver, STEP/DIR and UART, QFN-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 3.7 mm |
| Height | 0.85 mm |
| Length | 5.0 mm |
| Pitch | 0.5 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TMC2209-LA` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OB2 | output |
| 2 | ENN | input |
| 3 | GND | power_in |
| 4 | CPO | output |
| 5 | CPI | passive |
| 6 | VCP | passive |
| 7 | SPREAD | input |
| 8 | 5VOUT | power_out |
| 9 | MS1_AD0 | input |
| 10 | MS2_AD1 | input |
| 11 | DIAG | output |
| 12 | INDEX | output |
| 13 | CLK | input |
| 14 | PDN_UART | bidirectional |
| 15 | VCC_IO | power_in |
| 16 | STEP | input |
| 17 | VREF | input |
| 18 | GND | power_in |
| 19 | DIR | input |
| 20 | STDBY | input |
| 21 | OA2 | output |
| 22 | VS | power_in |
| 23 | BRA | passive |
| 24 | OA1 | output |
| 25 | UNUSED | passive |
| 26 | OB1 | output |
| 27 | BRB | passive |
| 28 | VS | power_in |
| 29 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.analog.com/en/products/TMC2209.html)



Trinamic TMC2209 rev. 1.08 pp. 2, 9&#x2013;10, 75 and 83&#x2013;84. Tray order. Use operational limits in section 20.1.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_stepper_motor_qfn_28_ep_trinamic_tmc2209_la)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `stepper_motor` |
| 5 | `qfn_28_ep` |
| 14 | `trinamic` |
| 15 | `tmc2209_la` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_stepper_motor_qfn_28_ep_trinamic_tmc2209_la.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_stepper_motor_qfn_28_ep_trinamic_tmc2209_la.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_stepper_motor_qfn_28_ep_trinamic_tmc2209_la)



[Browse this category](../../navigation/electronic/ic/driver/stepper_motor/qfn_28_ep/trinamic/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).