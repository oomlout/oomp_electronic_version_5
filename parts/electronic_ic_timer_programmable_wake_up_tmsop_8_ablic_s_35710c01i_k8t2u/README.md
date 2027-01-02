# ABLIC S-35710C01I-K8T2U programmable I2C wake-up timer, open-drain interrupt, TMSOP-8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/timer/programmable_wake_up/tmsop_8/ablic/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5PL0AI`** or the three words **myself system prepare**.






## Drawing and model handoff

- **assembly** — C version only. Check crystal CL 6 pF, reset and interrupt pull-ups, and inversion switch wiring. Do not substitute B with CMOS output or integrated crystal M.
- **board evidence** — Adafruit 5959 IC1. Y1 across 2 and 3. /RST external pull-up through R3, INT to R4 and SW1. Adafruit states open-drain, selects C despite generic source name. Confirm Y1 load capacitance.
- **dimensions** — P. 29 FM008-A-P-SD. 2.90 &#x00B1;0.2 by 2.8 &#x00B1;0.2 body, span 4.0 &#x00B1;0.2, height 0.8 maximum. Scene length along pin row 2.95 within tolerance.
- **land pattern** — Lead width 0.2 &#x00B1;0.1 and pitch 0.65. KiCad 1.6 x 0.3 centres 3.4. Existing MSOP8 1.3 x 0.4 centres 4.4. Check heel overlap and solder process on both patterns.
- **marking** — No readable fixed legend on 5959-04 or -01. Drawing shows no marking key. Omit lettering pending evidence. Index is indicative.
- **model reference** — KiCad SSOP-8 2.95 x 2.8 at 4 mm lead span, scaled vertically to TMSOP height. Approximate mould and lead profiles.
- **orientation** — Rotate p. 29 top clockwise, RST upper left, then XOUT and XIN.
- **package reference** — K8T2 TMSOP-8, type C with open-drain interrupt and no reset pull-up.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | ABLIC |
| OOMP ID | `electronic_ic_timer_programmable_wake_up_tmsop_8_ablic_s_35710c01i_k8t2u` |
| Type | IC |
| Package / style | tmsop 8 |
| Outline | 4.0 &#x00D7; 2.95 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | External 32.768 kHz quartz, CL 6 pF |
| Current | 0.2 uA typical at 3 V and 25 C |
| Finish | Sn 100%, lead and halogen free |
| Supply | 1.8 to 5.5 V |
| Temperature | -40 to +85 C |
| Timer | 24-bit, 1 second steps |





## Engineering drawings


[![ABLIC S-35710C01I-K8T2U programmable I2C wake-up timer, open-drain interrupt, TMSOP-8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 2.8 mm |
| Height | 0.8 mm |
| Lead Pitch | 0.65 mm |
| Length | 4.0 mm |
| Width | 2.95 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `S-35710C01I-K8T2U` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{RST} | input |
| 2 | XOUT | output |
| 3 | XIN | input |
| 4 | VSS | power_in |
| 5 | INT | open_collector |
| 6 | SDA | bidirectional |
| 7 | SCL | input |
| 8 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ablic.com/en/semicon/datasheets/rtc/wakeup-timer/s-35710-i/)



ABLIC S-35710 Series Rev. 1.1_00 pp. 1, 3-6, 24, 29. Adafruit https://www.adafruit.com/product/5959 specifies open-drain output. See queue/301_600/evidence/485/reference.jpg and photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_timer_programmable_wake_up_tmsop_8_ablic_s_35710c01i_k8t2u)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `timer` |
| 4 | `programmable_wake_up` |
| 5 | `tmsop_8` |
| 14 | `ablic` |
| 15 | `s_35710c01i_k8t2u` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_timer_programmable_wake_up_tmsop_8_ablic_s_35710c01i_k8t2u.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_timer_programmable_wake_up_tmsop_8_ablic_s_35710c01i_k8t2u.kicad_mod) |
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
| **Ssop-8 2.95x2.8mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SSOP-8_2.95x2.8mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_timer_programmable_wake_up_tmsop_8_ablic_s_35710c01i_k8t2u)



[Browse this category](../../navigation/electronic/ic/timer/programmable_wake_up/tmsop_8/ablic/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).