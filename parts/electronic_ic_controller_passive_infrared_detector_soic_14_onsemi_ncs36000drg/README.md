# onsemi NCS36000DRG passive infrared detector controller, SOIC-14

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/controller/passive_infrared_detector/soic_14/onsemi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`55ZN6G`** or the three words **love easily parent**.






## Drawing and model handoff

- **assembly** — Check availability, bypass at 14, mode and LED enable straps and RC deglitch time before reuse. Board photo cannot establish reel suffix.
- **board evidence** — SparkFun OpenPIR U1 IC-13432. VREF drives U2 drain with C6 100 nF. U2 source to 5. R2 560 k&#x03A9; and C2 10 nF first stage, R4 1 M&#x03A9; pot and C4 10 nF second. 1 A_OUT and 8 OUT to headers. 9 sinks via R8, 10 SJ1, 11 open, 12 S1, 13 R6/R7/C7.
- **dimensions** — 8.55&#x2013;8.75 &#x00D7; 3.80&#x2013;4.00 body, span 5.80&#x2013;6.20, pitch 1.27, height 1.35&#x2013;1.75 mm.
- **land pattern** — 1.27 pitch. KiCad 1.95 &#x00D7; 0.60 at &#x00B1;2.475, case 1.18 &#x00D7; 0.58 at &#x00B1;2.66, EAGLE 1.20 &#x00D7; 0.60 at &#x00B1;2.80 after rotating to KiCad axes. Check toe and stencil.
- **marking** — NCS36000G per p. 1, rotate clockwise from pin one lower left. Omit AWLYWW. SparkFun 13968-03 U1 shows NCS36000 with G on second line, an alternate historical layout.
- **model reference** — KiCad narrow SOIC14 at maximum height. Index and typeface approximate.
- **orientation** — Top p. 1 with 1 OP2_O upper left and 14 VDD upper right. 6 VREF supplies sensor, 7 VSS ground, 10 active low, 11 NC.
- **package reference** — SOIC-14 NB case 751A-03 issue L. DRG 3000 reel. DG tube obsolete.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | onsemi |
| OOMP ID | `electronic_ic_controller_passive_infrared_detector_soic_14_onsemi_ncs36000drg` |
| Type | IC |
| Package / style | soic 14 |
| Outline | 8.7 &#x00D7; 3.9 mm |
| Documented pins | 14 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Output | OUT and LED CMOS, 10 mA maximum each |
| Reference | 2.7 V typical, external capacitor required |
| Supply voltage | 3.0 to 5.75 V |





## Engineering drawings


[![onsemi NCS36000DRG passive infrared detector controller, SOIC-14 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.75 mm |
| Lead Pitch | 1.27 mm |
| Length | 8.7 mm |
| Overall Width Across Leads | 6.0 mm |
| Width | 3.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NCS36000DRG` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OP2_O | output |
| 2 | OP2_N | input |
| 3 | OP1_O | output |
| 4 | OP1_N | input |
| 5 | OP1_P | input |
| 6 | VREF | power_out |
| 7 | VSS | power_in |
| 8 | OUT | output |
| 9 | LED | output |
| 10 | ~{LED_EN} | input |
| 11 | NC | no_connect |
| 12 | MODE | input |
| 13 | OSC | passive |
| 14 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.onsemi.com/products/interfaces/infrared/photo-sensor/ncs36000)



onsemi NCS36000/D rev. 5 pp. 1&#x2013;5, 7, 9. Last Shipments reel candidate. OpenPIR specifies NCS36000, no carrier. Older board marking layout differs.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_controller_passive_infrared_detector_soic_14_onsemi_ncs36000drg)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `controller` |
| 4 | `passive_infrared_detector` |
| 5 | `soic_14` |
| 14 | `onsemi` |
| 15 | `ncs36000drg` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_controller_passive_infrared_detector_soic_14_onsemi_ncs36000drg.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_controller_passive_infrared_detector_soic_14_onsemi_ncs36000drg.kicad_mod) |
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
| **Soic-14 3.9x8.7mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-14_3.9x8.7mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_controller_passive_infrared_detector_soic_14_onsemi_ncs36000drg)



[Browse this category](../../navigation/electronic/ic/controller/passive_infrared_detector/soic_14/onsemi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).