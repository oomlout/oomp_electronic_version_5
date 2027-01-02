# Allegro A3967SLBTR-T microstepping bipolar stepper motor driver wide SOIC-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/stepper_motor/soic_24_300mil/allegro_microsystems/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`565ZJE`** or the three words **loyal edit twist**.






## Drawing and model handoff

- **assembly** — Connect all four internally fused grounds to heat spreading copper. Check both current sense resistors, VREF and thermal load before full-current operation.
- **board evidence** — SparkFun EasyDriver IC1. V+ to 5 and 20, VCC to 14, 6/7/18/19 grounded, 8/17 sense. Motor 1 on 16/21 and 2 on 9/4. 15 ENABLE is active low.
- **dimensions** — 15.20&#x2013;15.40 &#x00D7; 7.40&#x2013;7.60, height 2.44&#x2013;2.64 and lead span 10.11&#x2013;10.51.
- **land pattern** — Allegro p. 15 2.20 &#x00D7; 0.65 on 9.60 centres. Host 2.20 &#x00D7; 0.60 on 9.20 centres. KiCad 2.05 &#x00D7; 0.60 on 9.30 centres. Check toe and copper around thermal pins.
- **marking** — SparkFun 12779-01 shows A3967SLBT on row one as per branding format p. 15. Omit logo, date and lot.
- **model reference** — KiCad SOIC-24W at maximum length, nominal Z. Index and lettering approximate.
- **orientation** — Pin 1 lower left with horizontal printed line. Notch at left in photo. Vertical KiCad footprint pin 1 upper left.
- **package reference** — LB 24-pin SOIC. Current selection guide specifies SLBTR-T reel for schematic A3967SLB.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Allegro MicroSystems |
| OOMP ID | `electronic_ic_driver_stepper_motor_soic_24_300mil_allegro_microsystems_a3967slbtr_t` |
| Type | IC |
| Package / style | soic 24 300mil |
| Outline | 15.3 &#x00D7; 7.5 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current | &#x00B1;750 mA continuous maximum, thermally limited |
| Logic supply | 3.0&#x2013;5.5 V |
| Microstepping | Full to 1/8 step |
| Motor supply | 4.75&#x2013;30 V |
| Temperature | &#x2212;20 to +85 &#x00B0;C |





## Engineering drawings


[![Allegro A3967SLBTR-T microstepping bipolar stepper motor driver wide SOIC-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.54 mm |
| Lead Pitch | 1.27 mm |
| Length | 15.3 mm |
| Maximum Height | 2.64 mm |
| Overall Width Across Leads | 10.31 mm |
| Width | 7.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `A3967SLBTR-T` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | REF | input |
| 2 | RC2 | passive |
| 3 | ~{SLEEP} | input |
| 4 | OUT2B | output |
| 5 | VBB2 | power_in |
| 6 | GND | power_in |
| 7 | GND | power_in |
| 8 | SENSE2 | passive |
| 9 | OUT2A | output |
| 10 | STEP | input |
| 11 | DIR | input |
| 12 | MS1 | input |
| 13 | MS2 | input |
| 14 | VCC | power_in |
| 15 | ~{ENABLE} | input |
| 16 | OUT1A | output |
| 17 | SENSE1 | passive |
| 18 | GND | power_in |
| 19 | GND | power_in |
| 20 | VBB1 | power_in |
| 21 | OUT1B | output |
| 22 | ~{RESET} | input |
| 23 | RC1 | passive |
| 24 | PFD | input |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.allegromicro.com/en/Products/Motor-Drivers/Brush-DC-Motor-Drivers/A3967)



Allegro A3967 pp. 1&#x2013;3, 14&#x2013;15. SparkFun ROB-12779 EasyDriver image 12779-01 in queue/301_600/evidence/551/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_stepper_motor_soic_24_300mil_allegro_microsystems_a3967slbtr_t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `stepper_motor` |
| 5 | `soic_24_300mil` |
| 14 | `allegro_microsystems` |
| 15 | `a3967slbtr_t` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_stepper_motor_soic_24_300mil_allegro_microsystems_a3967slbtr_t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_stepper_motor_soic_24_300mil_allegro_microsystems_a3967slbtr_t.kicad_mod) |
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
| **Soic-24w 7.5x15.4mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-24W_7.5x15.4mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_stepper_motor_soic_24_300mil_allegro_microsystems_a3967slbtr_t)



[Browse this category](../../navigation/electronic/ic/driver/stepper_motor/soic_24_300mil/allegro_microsystems/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).