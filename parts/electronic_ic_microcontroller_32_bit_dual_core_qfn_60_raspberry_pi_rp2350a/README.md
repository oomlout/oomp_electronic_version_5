# Raspberry Pi RP2350A dual-core MCU, QFN-60

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_dual_core/qfn_60/raspberry_pi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2F931Q`** or the three words **dignity unknown drama**.






## Drawing and model handoff

- **assembly** — Ground paddle, check VREG loop and bypassing, external boot storage and QSPI routing.
- **board evidence** — SparkFun Thing Plus U1 IC-21276. EPAD to 61 and 47 to ground, 48 to L1.2, 50 to 1.1 V, 51/52 USB D-/D+, 35-37 and 43 to wireless. Source ADC_IOVDD and VREG_GND correspond to ADC_AVDD and VREG_PGND.
- **dimensions** — 7 mm square, 0.80 to 0.90 high, leads 0.40 x 0.18 mm nominal at 0.40 pitch, exposed pad 3.40 +/-0.05 square.
- **land pattern** — Figure 144 recommends 0.875 x 0.20 at 3.4375 offset. KiCad 0.8 x 0.2 at 3.45, same 3.4 square paddle. Source 0.875 x 0.20 at 3.4365 with 3.5 ground. Review mask and paste.
- **marking** — RP2350A0 including package revision 0 per section 14.4. Omit die stepping, lot, date and logos.
- **model reference** — Purpose-built QFN with 15 terminations per edge and an indexed ground paddle from figure 143. Edge rounding approximate.
- **orientation** — Rotate SparkFun photo clockwise for upper left pin 1 and horizontal type below centre.
- **package reference** — Flashless A variant in QFN-60, figure 143.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Raspberry Pi |
| OOMP ID | `electronic_ic_microcontroller_32_bit_dual_core_qfn_60_raspberry_pi_rp2350a` |
| Type | IC |
| Package / style | qfn 60 |
| Outline | 7.0 &#x00D7; 7.0 mm |
| Documented pins | 61 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Finish | Matte tin |
| Gpio | 30 |
| Memory | 520 kB SRAM, external flash |
| Supply | IOVDD 1.8 to 3.3 V nominal, USB_OTP_VDD 3.3 V nominal |





## Engineering drawings


[![Raspberry Pi RP2350A dual-core MCU, QFN-60 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.4 mm |
| Exposed Pad Width | 3.4 mm |
| Height | 0.85 mm |
| Lead Pitch | 0.4 mm |
| Length | 7.0 mm |
| Maximum Height | 0.9 mm |
| Width | 7.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RP2350A` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | IOVDD | power_in |
| 2 | GPIO0 | bidirectional |
| 3 | GPIO1 | bidirectional |
| 4 | GPIO2 | bidirectional |
| 5 | GPIO3 | bidirectional |
| 6 | DVDD | power_in |
| 7 | GPIO4 | bidirectional |
| 8 | GPIO5 | bidirectional |
| 9 | GPIO6 | bidirectional |
| 10 | GPIO7 | bidirectional |
| 11 | IOVDD | power_in |
| 12 | GPIO8 | bidirectional |
| 13 | GPIO9 | bidirectional |
| 14 | GPIO10 | bidirectional |
| 15 | GPIO11 | bidirectional |
| 16 | GPIO12 | bidirectional |
| 17 | GPIO13 | bidirectional |
| 18 | GPIO14 | bidirectional |
| 19 | GPIO15 | bidirectional |
| 20 | IOVDD | power_in |
| 21 | XIN | input |
| 22 | XOUT | output |
| 23 | DVDD | power_in |
| 24 | SWCLK | input |
| 25 | SWDIO | bidirectional |
| 26 | RUN | input |
| 27 | GPIO16 | bidirectional |
| 28 | GPIO17 | bidirectional |
| 29 | GPIO18 | bidirectional |
| 30 | IOVDD | power_in |
| 31 | GPIO19 | bidirectional |
| 32 | GPIO20 | bidirectional |
| 33 | GPIO21 | bidirectional |
| 34 | GPIO22 | bidirectional |
| 35 | GPIO23 | bidirectional |
| 36 | GPIO24 | bidirectional |
| 37 | GPIO25 | bidirectional |
| 38 | IOVDD | power_in |
| 39 | DVDD | power_in |
| 40 | GPIO26/ADC0 | bidirectional |
| 41 | GPIO27/ADC1 | bidirectional |
| 42 | GPIO28/ADC2 | bidirectional |
| 43 | GPIO29/ADC3 | bidirectional |
| 44 | ADC_AVDD | power_in |
| 45 | IOVDD | power_in |
| 46 | VREG_AVDD | power_in |
| 47 | VREG_PGND | power_in |
| 48 | VREG_LX | output |
| 49 | VREG_VIN | power_in |
| 50 | VREG_FB | input |
| 51 | USB_DM | bidirectional |
| 52 | USB_DP | bidirectional |
| 53 | USB_OTP_VDD | power_in |
| 54 | QSPI_IOVDD | power_in |
| 55 | QSPI_SD3 | bidirectional |
| 56 | QSPI_SCLK | output |
| 57 | QSPI_SD0 | bidirectional |
| 58 | QSPI_SD2 | bidirectional |
| 59 | QSPI_SD1 | bidirectional |
| 60 | ~{QSPI_SS} | output |
| 61 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.raspberrypi.com/products/rp2350/)



Raspberry Pi RP2350 datasheet sections 1.2.1.1, 14.1, 14.4 pp. 16-18, 1328-1329, 1332. SparkFun Thing Plus RP2350 photograph in queue/301_600/evidence/475/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_32_bit_dual_core_qfn_60_raspberry_pi_rp2350a)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `32_bit_dual_core` |
| 5 | `qfn_60` |
| 14 | `raspberry_pi` |
| 15 | `rp2350a` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_32_bit_dual_core_qfn_60_raspberry_pi_rp2350a.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_32_bit_dual_core_qfn_60_raspberry_pi_rp2350a.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_32_bit_dual_core_qfn_60_raspberry_pi_rp2350a)



[Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_dual_core/qfn_60/raspberry_pi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).