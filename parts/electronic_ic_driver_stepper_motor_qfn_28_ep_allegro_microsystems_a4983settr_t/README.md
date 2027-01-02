# Allegro A4983SETTR-T bipolar stepper motor microstepping driver ET QFN-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/stepper_motor/qfn_28_ep/allegro_microsystems/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8NB41B`** or the three words **tank abandon guilt**.






## Drawing and model handoff

- **assembly** — Tie pins 3 and 18 externally to paddle ground. Check stencil, thermal vias, current sense, REF and ROSC before use. Keep NCs isolated.
- **board evidence** — EiBotBoard IC1 outputs 1/26 and 21/24, V+ 22/28, 3.3 V 15, GND 3/18/29, 7/20/25 isolated PAD features U$9/U$11/U$10. STEP_1 16 DIR_1 19. Confirm assembly.
- **dimensions** — 5 &#x00D7; 5 &#x00D7; 0.9 &#x00B1;0.1 mm high with 3.15 square exposed paddle and 0.55 long terminations.
- **land pattern** — p. 16 matches A4988 ET land geometry. 1.15 &#x00D7; 0.30 at 4.8 centres. Grounded 29 with four proposed 1.26 square windows. Host lands shorter at 0.94 with 3.175 paddle.
- **marking** — p. 16 standard branding shows four part-number positions. Use 4983 only. Photo supports first line placement but suffix unclear. Omit logo, date and lot.
- **model reference** — ET p. 16 nominal outline. Rounded contacts, dimple and paddle edges illustrative.
- **orientation** — OUT2B upper left in top view with lettering upright per SparkFun 10025-01 and Allegro p. 16.
- **package reference** — ET QFN. ALT1 is the EAGLE device variant, not the manufacturer suffix. Separate from A4988.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Allegro MicroSystems |
| OOMP ID | `electronic_ic_driver_stepper_motor_qfn_28_ep_allegro_microsystems_a4983settr_t` |
| Type | IC |
| Package / style | qfn 28 ep |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 29 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Logic supply | 3&#x2013;5.5 V |
| Microstepping | Full to 1/16 step |
| Motor supply | 8&#x2013;35 V operating |
| Output current | Up to &#x00B1;2 A with thermal and current limiting design |





## Engineering drawings


[![Allegro A4983SETTR-T bipolar stepper motor microstepping driver ET QFN-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 3.15 mm |
| Height | 0.9 mm |
| Lead Pitch | 0.5 mm |
| Length | 5.0 mm |
| Maximum Height | 1.0 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `A4983SETTR-T` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OUT2B | output |
| 2 | ~{ENABLE} | input |
| 3 | GND | power_in |
| 4 | CP1 | passive |
| 5 | CP2 | passive |
| 6 | VCP | passive |
| 7 | NC | no_connect |
| 8 | VREG | power_out |
| 9 | MS1 | input |
| 10 | MS2 | input |
| 11 | MS3 | input |
| 12 | ~{RESET} | input |
| 13 | ROSC | input |
| 14 | ~{SLEEP} | input |
| 15 | VDD | power_in |
| 16 | STEP | input |
| 17 | REF | input |
| 18 | GND | power_in |
| 19 | DIR | input |
| 20 | NC | no_connect |
| 21 | OUT1B | output |
| 22 | VBB1 | power_in |
| 23 | SENSE1 | passive |
| 24 | OUT1A | output |
| 25 | NC | no_connect |
| 26 | OUT2A | output |
| 27 | SENSE2 | passive |
| 28 | VBB2 | power_in |
| 29 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.allegromicro.com/en/Products/Motor-Drivers/Brush-DC-Motor-Drivers/A4983)



Allegro A4983 pp. 1&#x2013;2, 4, 15&#x2013;16. SparkFun EiBotBoard 10025-01 archived as queue/301_600/evidence/541/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_stepper_motor_qfn_28_ep_allegro_microsystems_a4983settr_t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `stepper_motor` |
| 5 | `qfn_28_ep` |
| 14 | `allegro_microsystems` |
| 15 | `a4983settr_t` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_stepper_motor_qfn_28_ep_allegro_microsystems_a4983settr_t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_stepper_motor_qfn_28_ep_allegro_microsystems_a4983settr_t.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_stepper_motor_qfn_28_ep_allegro_microsystems_a4983settr_t)



[Browse this category](../../navigation/electronic/ic/driver/stepper_motor/qfn_28_ep/allegro_microsystems/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).