# Toshiba TC78H670FTG,EL bipolar stepping motor driver, VQFN-16 with exposed pad

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/stepper_motor/vqfn_16_ep/toshiba/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5FGSFC`** or the three words **menu digital soccer**.






## Drawing and model handoff

- **assembly** — Assembly hold. Toshiba p. 2 requests grounded corner pads but neither Fig. 22 nor rear photo identifies extra lands. Confirm with Toshiba. Never ground numbered signal corners. Verify thermal copper, stencil and VREF. Nominal divider at maximum is 1.813 V unloaded, just over 1.8 V.
- **board evidence** — ProDriver U1 IC-15170. Rotate local board pattern counterclockwise 90&#x00B0; to compare. Pins 2,4,9,17 ground. VM at 3 with C2/C3. J7/J8 4&#x2013;1 map to 5&#x2013;8. R12 holds standby low. VR1 10 k&#x03A9; wiper sets VREF via R6 8.2 k&#x03A9; from 3.3 V. OSCMBP selects R2 47 k&#x03A9;, R3 DNP.
- **dimensions** — 3 &#x00D7; 3, 0.90 maximum height, 0.50 pitch, 0.40 &#x00D7; 0.25 terminals and 1.70 typical square exposed pad.
- **land pattern** — Select 1.70 square EP instead of symbol default 1.80. KiCad pad 1 at &#x2212;1.4625,&#x2212;0.75, 0.825 &#x00D7; 0.25. SparkFun lands 0.85 &#x00D7; 0.255 near &#x00B1;1.50, EP 1.30 square. Source package description refers to unrelated MLX90393.
- **marking** — H670 and pin dot per exact C6331347 front photo. Omit variable lower line. Rotate clockwise from photo with dot at lower left.
- **model reference** — Use KiCad QFN with 1.70 exposed pad and 0.785 model height. Rear chamfer, lettering and edge terminals illustrative.
- **orientation** — Pin 1 upper left on left edge. 5&#x2013;8 along bottom A+, A&#x2212;, B&#x2212;, B+. 17 is the grounded thermal pad. Preserve mode aliases on pins 1 and 14&#x2013;16.
- **package reference** — P-VQFN16-0303-0.50-001. Use top view p. 2 and underside drawing p. 38. Rev.1.1.A Fig. 22 agrees.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Toshiba |
| OOMP ID | `electronic_ic_driver_stepper_motor_vqfn_16_ep_toshiba_tc78h670ftg_el` |
| Type | IC |
| Package / style | vqfn 16 ep |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Logic | High 1.5 to 5.5 V, low 0 to 0.7 V. STBY low selects standby. EN and error flag share pin 13. |
| Motor current | 1.1 A typical, 2.0 A maximum in operating table subject to thermal limits |
| Reference | VREF 0 to 1.8 V. Peak setting 1.1 A/V per rev 1.1.A section 12. Account for mode and torque scaling. |
| Supply voltage | VM 2.5 to 16 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Toshiba TC78H670FTG,EL bipolar stepping motor driver, VQFN-16 with exposed pad A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 1.7 mm |
| Exposed Pad Width | 1.7 mm |
| Height | 0.785 mm |
| Lead Length | 0.4 mm |
| Lead Pitch | 0.5 mm |
| Lead Width | 0.25 mm |
| Length | 3.0 mm |
| Maximum Height | 0.9 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TC78H670FTG,EL` |
| JLCPCB | [`C6331347`](https://jlcpcb.com/partdetail/C6331347) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | MODE3/CW-CCW | input |
| 2 | AGND | power_in |
| 3 | VM | power_in |
| 4 | PGND_A | power_in |
| 5 | OUT_A+ | output |
| 6 | OUT_A- | output |
| 7 | OUT_B- | output |
| 8 | OUT_B+ | output |
| 9 | PGND_B | power_in |
| 10 | VREF | input |
| 11 | OSCM | input |
| 12 | ~{STBY} | input |
| 13 | EN/~{ERR} | bidirectional |
| 14 | MODE0/UP-DW/S_DATA | input |
| 15 | MODE1/SET_EN/LATCH | input |
| 16 | MODE2/CLK/S_CLK | input |
| 17 | GND_PAD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Toshiba 2021-02-09 pp. 2&#x2013;3, 31 and 38. Also checked Rev.1.1.A 2026-04-07 pp. 2&#x2013;3, 31, 33 and 40 in queue evidence. C6331347 confirms ,EL order and H670.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_stepper_motor_vqfn_16_ep_toshiba_tc78h670ftg_el)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `stepper_motor` |
| 5 | `vqfn_16_ep` |
| 14 | `toshiba` |
| 15 | `tc78h670ftg_el` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_stepper_motor_vqfn_16_ep_toshiba_tc78h670ftg_el.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_stepper_motor_vqfn_16_ep_toshiba_tc78h670ftg_el.kicad_mod) |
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
| **Qfn-16-1ep 3x3mm p0.5mm ep1.7x1.7mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-16-1EP_3x3mm_P0.5mm_EP1.7x1.7mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_stepper_motor_vqfn_16_ep_toshiba_tc78h670ftg_el)



[Browse this category](../../navigation/electronic/ic/driver/stepper_motor/vqfn_16_ep/toshiba/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).