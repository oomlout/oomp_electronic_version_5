# NXP MMA8451QR1 three-axis 14-bit digital accelerometer QFN-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/accelerometer/qfn_16/nxp/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5A3ERM`** or the three words **mansion plastic trap**.






## Drawing and model handoff

- **assembly** — Check overlap and stencil before assembly. Pin 3 must float. Check BYP 0.1 &#x00B5;F, pullups and SA0. Reflow, no top traces under body. Review 5 mm stress exclusion around lands per AN4077.
- **board evidence** — Adafruit MMA8451 breakout U1, original ACCEL_MMA845X. VDD and VDDIO 3.3 V, BYP N$1, 3 open, 4/6 SCL/SDA 3.3 V, 7 SA0, 9/11 INT2/INT1, 5/10/12 ground. Original pads 0.65 &#x00D7; 0.25 at 1.2165 offset, smaller than AN4077.
- **dimensions** — QFN-16 case 2077-02, pp. 48&#x2013;50. 3 &#x00D7; 3 mm, height 0.9&#x2013;1.0, pitch 0.50. 5/3/5/3 terminal arrangement without centre pad.
- **land pattern** — AN4077 Rev. 2 p. 7 Figs. 5&#x2013;6. NSMD 0.80 &#x00D7; 0.30 at 1.275 offset, 0.175 toe. Stencil 0.77 &#x00D7; 0.27. Mask expansion 0.113 each side joins adjacent openings. Review web with fabricator.
- **marking** — LCSC C118083 front photo.jpg shows 8451 in the middle row with index below left when reading. Omit both trace rows. Outline p. 48 establishes pin 1 quadrant.
- **model reference** — Case 2077-02 model at 1 mm. Terminal length 0.467 mm, width 0.24, inset 0.10. Simplified terminal ends, painted dot per product photo. KiCad ST LGA has shorter contacts.
- **orientation** — Top view pin 1 VDDIO upper left, pin 5 lower left. Check axes in Fig. 2. Bottom view M-M on p. 48 is reflected.
- **package reference** — MMA8451QR1 tape and reel p. 1. NXP lists this order as no longer manufactured. Historical BOM specifies MMA8451 only.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | NXP |
| OOMP ID | `electronic_ic_sensor_accelerometer_qfn_16_nxp_mma8451qr1` |
| Type | IC |
| Package / style | qfn 16 |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C up to 400 kHz, SA0 selects the low address bit |
| Io supply | 1.62 to 3.6 V |
| Range | Selectable &#x00B1;2, &#x00B1;4 or &#x00B1;8 g. Low noise mode limits dynamic range to 4 g. |
| Supply voltage | 1.95 to 3.6 V |
| Temperature | &#x2212;40 to 85 &#x00B0;C |





## Engineering drawings


[![NXP MMA8451QR1 three-axis 14-bit digital accelerometer QFN-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.0 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.0 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MMA8451QR1` |
| JLCPCB | [`C118083`](https://jlcpcb.com/partdetail/C118083) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDDIO | power_in |
| 2 | BYP | passive |
| 3 | DNC | no_connect |
| 4 | SCL | bidirectional |
| 5 | GND | power_in |
| 6 | SDA | bidirectional |
| 7 | SA0 | input |
| 8 | NC | passive |
| 9 | INT2 | output |
| 10 | GND | power_in |
| 11 | INT1 | output |
| 12 | GND | power_in |
| 13 | NC | passive |
| 14 | VDD | power_in |
| 15 | NC | passive |
| 16 | NC | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Freescale MMA8451Q Rev. 8 via Adafruit pp. 1, 5, 17 and 48&#x2013;50. AN4077 Rev. 2 p. 7 and LCSC C118083 photo in queue/301_600/evidence/584/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_accelerometer_qfn_16_nxp_mma8451qr1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `accelerometer` |
| 5 | `qfn_16` |
| 14 | `nxp` |
| 15 | `mma8451qr1` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_accelerometer_qfn_16_nxp_mma8451qr1.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_accelerometer_qfn_16_nxp_mma8451qr1.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_accelerometer_qfn_16_nxp_mma8451qr1)



[Browse this category](../../navigation/electronic/ic/sensor/accelerometer/qfn_16/nxp/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).