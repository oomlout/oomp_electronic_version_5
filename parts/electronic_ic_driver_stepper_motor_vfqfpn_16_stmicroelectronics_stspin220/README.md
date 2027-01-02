# STMicroelectronics STSPIN220 low-voltage microstepping driver VFQFPN-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/stepper_motor/vfqfpn_16/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`EHE3RX`** or the three words **apart labor trust**.






## Drawing and model handoff

- **assembly** — Connect EPAD to GND with 7. Check exposed pad stencil and thermal vias, current sense and MODE pin sampling on reset release.
- **board evidence** — Adafruit 6353 X1. Pins 1 and 2 also configure microstepping. 4 and 9 to individual current shunts. 6 VMOTOR, 7 and THERMAL grounded. Pin 13 open drain fault and enable input.
- **dimensions** — 3 mm square. Height 0.8&#x2013;1.0 nominal 0.9. EP 1.60&#x2013;1.80 square.
- **land pattern** — ST Fig. 17 lands 0.63 &#x00D7; 0.30 at 2.77 centres with 1.75 square grounded land 17. Proposed 64 percent paste in four windows. Host 0.80 &#x00D7; 0.28 on 3 centres with 1.66 centre. KiCad stock extends span beyond ST 3.40.
- **marking** — LCSC C2150516 front image S220. Omit variable second line. Adafruit 6353-01 print indistinct. PDF p. 1 confirms order only.
- **model reference** — KiCad QFN with 1.8 mm EP at tolerance limit. Scale Z to 0.9 mm. Font and dimple illustrative.
- **orientation** — Pin 1 upper left in CAD and lower left with upright print. Pin 1 at bottom left on host.
- **package reference** — STSPIN220 tape and reel. ST VFQFPN 3x3x1.0 16L.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_driver_stepper_motor_vfqfpn_16_stmicroelectronics_stspin220` |
| Type | IC |
| Package / style | vfqfpn 16 |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Microstepping | Full through 1/256 step |
| Motor supply | 1.8&#x2013;10 V |
| Output current | Up to 1.3 A RMS, thermally limited |





## Engineering drawings


[![STMicroelectronics STSPIN220 low-voltage microstepping driver VFQFPN-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 1.7 mm |
| Height | 0.9 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.0 mm |
| Maximum Height | 1.0 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `STSPIN220` |
| JLCPCB | [`C2150516`](https://jlcpcb.com/partdetail/C2150516) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | DIR/MODE4 | input |
| 2 | STCK/MODE3 | input |
| 3 | OUTA1 | output |
| 4 | SENSEA | output |
| 5 | OUTA2 | output |
| 6 | VS | power_in |
| 7 | GND | power_in |
| 8 | OUTB2 | output |
| 9 | SENSEB | output |
| 10 | OUTB1 | output |
| 11 | REF | input |
| 12 | TOFF | input |
| 13 | EN/~FAULT | bidirectional |
| 14 | ~STBY/~RESET | input |
| 15 | MODE2 | input |
| 16 | MODE1 | input |
| 17 | EPAD | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ST DS11633 Rev 5 pp. 1, 7, 22&#x2013;24. Adafruit 6353-01 photo.jpg and LCSC C2150516 reference.jpg in queue/301_600/evidence/549/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_stepper_motor_vfqfpn_16_stmicroelectronics_stspin220)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `stepper_motor` |
| 5 | `vfqfpn_16` |
| 14 | `stmicroelectronics` |
| 15 | `stspin220` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_stepper_motor_vfqfpn_16_stmicroelectronics_stspin220.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_stepper_motor_vfqfpn_16_stmicroelectronics_stspin220.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_stepper_motor_vfqfpn_16_stmicroelectronics_stspin220)



[Browse this category](../../navigation/electronic/ic/driver/stepper_motor/vfqfpn_16/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).