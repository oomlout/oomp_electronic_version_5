# Raspberry Pi RP2350B dual-core MCU

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_dual_core/qfn_80/raspberry_pi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4EPPUY`** or the three words **ill unique organ**.






## Drawing and model handoff

- **dimensions** — Body 10 &#x00D7; 10 mm. Height up to 0.9 mm. Pitch 0.4 mm. Exposed pad 3.4 &#x00D7; 3.4 mm.
- **land pattern** — Connect centre pad 81 to GND. Source MNT land is 3.4 mm square. Check regulator placement and decoupling.
- **marking** — "RP2350B0". Section 14.4. Omit variable stepping and date fields.
- **marking source** — datsheet.pdf p. 1332
- **model reference** — Package_DFN_QFN:QFN-80-1EP_10x10mm_P0.4mm_EP3.4x3.4mm
- **orientation** — Pin 1 GPIO4 by dot, pin 80 GPIO3. USB on 66 and 67.
- **package reference** — QFN-80 with ground paddle.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Raspberry Pi |
| OOMP ID | `electronic_ic_microcontroller_32_bit_dual_core_qfn_80_raspberry_pi_rp2350b` |
| Type | IC |
| Package / style | qfn 80 |
| Outline | 10 &#x00D7; 10 mm |
| Documented pins | 81 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Adc channels | 8 |
| Gpio count | 48 |
| Maximum frequency | 150 MHz |
| Processor | Arm Cortex-M33 or Hazard3 RISC-V |
| Sram | 520 KB |





## Engineering drawings


[![Raspberry Pi RP2350B dual-core MCU A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.4 mm |
| Exposed Pad Width | 3.4 mm |
| Lead Pitch | 0.4 mm |
| Length | 10 mm |
| Maximum Height | 0.9 mm |
| Width | 10 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RP2350B` |
| JLCPCB | [`C42415655`](https://jlcpcb.com/partdetail/C42415655) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GPIO4 | bidirectional |
| 2 | GPIO5 | bidirectional |
| 3 | GPIO6 | bidirectional |
| 4 | GPIO7 | bidirectional |
| 5 | IOVDD | power_in |
| 6 | GPIO8 | bidirectional |
| 7 | GPIO9 | bidirectional |
| 8 | GPIO10 | bidirectional |
| 9 | GPIO11 | bidirectional |
| 10 | DVDD | power_in |
| 11 | GPIO12 | bidirectional |
| 12 | GPIO13 | bidirectional |
| 13 | GPIO14 | bidirectional |
| 14 | GPIO15 | bidirectional |
| 15 | IOVDD | passive |
| 16 | GPIO16 | bidirectional |
| 17 | GPIO17 | bidirectional |
| 18 | GPIO18 | bidirectional |
| 19 | GPIO19 | bidirectional |
| 20 | GPIO20 | bidirectional |
| 21 | GPIO21 | bidirectional |
| 22 | GPIO22 | bidirectional |
| 23 | GPIO23 | bidirectional |
| 24 | IOVDD | passive |
| 25 | GPIO24 | bidirectional |
| 26 | GPIO25 | bidirectional |
| 27 | GPIO26 | bidirectional |
| 28 | GPIO27 | bidirectional |
| 29 | IOVDD | passive |
| 30 | XIN | input |
| 31 | XOUT | output |
| 32 | DVDD | passive |
| 33 | SWCLK | input |
| 34 | SWDIO | bidirectional |
| 35 | RUN | input |
| 36 | GPIO28 | bidirectional |
| 37 | GPIO29 | bidirectional |
| 38 | GPIO30 | bidirectional |
| 39 | GPIO31 | bidirectional |
| 40 | GPIO32 | bidirectional |
| 41 | IOVDD | passive |
| 42 | GPIO33 | bidirectional |
| 43 | GPIO34 | bidirectional |
| 44 | GPIO35 | bidirectional |
| 45 | GPIO36 | bidirectional |
| 46 | GPIO37 | bidirectional |
| 47 | GPIO38 | bidirectional |
| 48 | GPIO39 | bidirectional |
| 49 | GPIO40/ADC0 | bidirectional |
| 50 | IOVDD | passive |
| 51 | DVDD | passive |
| 52 | GPIO41/ADC1 | bidirectional |
| 53 | GPIO42/ADC2 | bidirectional |
| 54 | GPIO43/ADC3 | bidirectional |
| 55 | GPIO44/ADC4 | bidirectional |
| 56 | GPIO45/ADC5 | bidirectional |
| 57 | GPIO46/ADC6 | bidirectional |
| 58 | GPIO47/ADC7 | bidirectional |
| 59 | ADC_AVDD | power_in |
| 60 | IOVDD | passive |
| 61 | VREG_AVDD | power_in |
| 62 | VREG_PGND | power_in |
| 63 | VREG_LX | power_out |
| 64 | VREG_VIN | power_in |
| 65 | VREG_FB | passive |
| 66 | USB_DM | bidirectional |
| 67 | USB_DP | bidirectional |
| 68 | USB_OTP_VDD | power_in |
| 69 | QSPI_IOVDD | power_in |
| 70 | QSPI_SD3 | bidirectional |
| 71 | QSPI_SCLK | output |
| 72 | QSPI_SD0 | bidirectional |
| 73 | QSPI_SD2 | bidirectional |
| 74 | QSPI_SD1 | bidirectional |
| 75 | ~{QSPI_SS} | output |
| 76 | IOVDD | passive |
| 77 | GPIO0 | bidirectional |
| 78 | GPIO1 | bidirectional |
| 79 | GPIO2 | bidirectional |
| 80 | GPIO3 | bidirectional |
| 81 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Raspberry Pi RP2350 datasheet sections 1.2.1.2 and 14.2, figure 145 for package B.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_32_bit_dual_core_qfn_80_raspberry_pi_rp2350b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `32_bit_dual_core` |
| 5 | `qfn_80` |
| 14 | `raspberry_pi` |
| 15 | `rp2350b` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_32_bit_dual_core_qfn_80_raspberry_pi_rp2350b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_32_bit_dual_core_qfn_80_raspberry_pi_rp2350b.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_32_bit_dual_core_qfn_80_raspberry_pi_rp2350b)



[Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_dual_core/qfn_80/raspberry_pi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).