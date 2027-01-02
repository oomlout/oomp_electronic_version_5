# STMicroelectronics STM32WB5MMGH6TR STM32WB wireless MCU module with antenna, SiP-LGA86

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/bluetooth_low_energy/802_15_4/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`99QBUA`** or the three words **unique reform prosper**.






## Drawing and model handoff

- **assembly** — Check module revision and firmware before powering. Never drive grounded GPIOs high. Preserve RF clearance, ground plane, stencil and routing per ST.
- **board evidence** — Rank 205 SparkFun MicroMod U1 matches all 86 centres. 58, 59 grounded and 85 isolated per ST. PC10 (22) grounded. 43 and 44 grounded too. These become PB1 and PB0 on revision X, NC on earlier parts.
- **dimensions** — 7.3 &#x00D7; 11 mm. 1.382 mm nominal including perimeter pre-solder. Perimeter pitch 0.45 mm, internal array 0.90 mm.
- **land pattern** — KiCad ST-SiP-LGA-86-11x7.3mm. Solder pin 85 to isolated pad. Connect 58 and 59 to ground. Review ST board design guidance separately.
- **marking** — ST Rev. 8 Fig. 13 shows 32WB5M over MGH6. Omit revision, date, matrix and certification marks. Earlier Rev. 2 example includes TR. Actual production varies.
- **model reference** — Nominal Rev. 8 shield, carrier and 86 pre-solder lands. Antenna treatment and index size illustrative. No variable marks.
- **orientation** — Antenna across top. Pin 1 PA2 at upper left below antenna. Dot below antenna on left edge of shield.
- **package reference** — DS13252 Rev. 8, SiP-LGA86, integrated antenna.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_module_bluetooth_low_energy_802_15_4_stmicroelectronics_stm32wb5mmgh6tr` |
| Type | Module |
| Package / style | bluetooth low energy |
| Outline | 7.3 &#x00D7; 11 mm |
| Documented pins | 86 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Flash | 1 MB |
| Interface | Bluetooth LE and IEEE 802.15.4 |
| Ram | 256 KB |
| Supply voltage | 1.8 to 3.6 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![STMicroelectronics STM32WB5MMGH6TR STM32WB wireless MCU module with antenna, SiP-LGA86 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.382 mm |
| Lead Pitch | 0.45 mm |
| Length | 7.3 mm |
| Width | 11 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `STM32WB5MMGH6TR` |
| JLCPCB | [`C5184586`](https://jlcpcb.com/partdetail/C5184586) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PA2 | bidirectional |
| 2 | PA1 | bidirectional |
| 3 | PA0 | bidirectional |
| 4 | VREF | input |
| 5 | VSS | power_in |
| 6 | VDDA | power_in |
| 7 | PC3 | bidirectional |
| 8 | PC2 | bidirectional |
| 9 | PC1 | bidirectional |
| 10 | NRST | input |
| 11 | PB9 | bidirectional |
| 12 | PC0 | bidirectional |
| 13 | PH3-BOOT0 | bidirectional |
| 14 | PB8 | bidirectional |
| 15 | VBAT | power_in |
| 16 | VSSSMPS | power_in |
| 17 | VDDSMPS | power_in |
| 18 | PB7 | bidirectional |
| 19 | PB5 | bidirectional |
| 20 | PB4 | bidirectional |
| 21 | PB3 | bidirectional |
| 22 | PC10 | bidirectional |
| 23 | PC11 | bidirectional |
| 24 | PC12 | bidirectional |
| 25 | PA13 | bidirectional |
| 26 | PA14 | bidirectional |
| 27 | PA15 | bidirectional |
| 28 | PA10 | bidirectional |
| 29 | PA12 | bidirectional |
| 30 | PA11 | bidirectional |
| 31 | VSS | passive |
| 32 | VDDUSB | power_in |
| 33 | PD0 | bidirectional |
| 34 | PD1 | bidirectional |
| 35 | PB13 | bidirectional |
| 36 | PC6 | bidirectional |
| 37 | PB14 | bidirectional |
| 38 | PB15 | bidirectional |
| 39 | PB6 | bidirectional |
| 40 | PC13 | bidirectional |
| 41 | PB12 | bidirectional |
| 42 | PE4 | bidirectional |
| 43 | PB1 | bidirectional |
| 44 | PB0 | bidirectional |
| 45 | PC5 | bidirectional |
| 46 | PB11 | bidirectional |
| 47 | PB10 | bidirectional |
| 48 | PB2 | bidirectional |
| 49 | PC4 | bidirectional |
| 50 | PA8 | bidirectional |
| 51 | PA9 | bidirectional |
| 52 | PA7 | bidirectional |
| 53 | PA6 | bidirectional |
| 54 | PA5 | bidirectional |
| 55 | PA4 | bidirectional |
| 56 | PA3 | bidirectional |
| 57 | VSS | passive |
| 58 | ANT_IN | passive |
| 59 | RF_OUT | passive |
| 60 | VSS | passive |
| 61 | PH0 | bidirectional |
| 62 | PH1 | bidirectional |
| 63 | PD14 | bidirectional |
| 64 | PE1 | bidirectional |
| 65 | PD13 | bidirectional |
| 66 | PD12 | bidirectional |
| 67 | PD7 | bidirectional |
| 68 | PD2 | bidirectional |
| 69 | PC9 | bidirectional |
| 70 | PD3 | bidirectional |
| 71 | PC7 | bidirectional |
| 72 | PE3 | bidirectional |
| 73 | PD4 | bidirectional |
| 74 | PD9 | bidirectional |
| 75 | PD8 | bidirectional |
| 76 | PD15 | bidirectional |
| 77 | PD10 | bidirectional |
| 78 | PE2 | bidirectional |
| 79 | PE0 | bidirectional |
| 80 | PD5 | bidirectional |
| 81 | PD6 | bidirectional |
| 82 | PD11 | bidirectional |
| 83 | PC8 | bidirectional |
| 84 | VSS | passive |
| 85 | ANT_NC | no_connect |
| 86 | VSS | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ST DS13252 Rev. 8, June 2025, pp. 7&#x2013;10 pins and recommendations, 21&#x2013;23 outline and marking, 24 ordering. STM32WB5MMGH6TR also listed as C5184586.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_bluetooth_low_energy_802_15_4_stmicroelectronics_stm32wb5mmgh6tr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `bluetooth_low_energy` |
| 4 | `802_15_4` |
| 14 | `stmicroelectronics` |
| 15 | `stm32wb5mmgh6tr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_bluetooth_low_energy_802_15_4_stmicroelectronics_stm32wb5mmgh6tr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_bluetooth_low_energy_802_15_4_stmicroelectronics_stm32wb5mmgh6tr.kicad_mod) |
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
| **St-sip-lga-86-11x7.3mm** | — | [STEP](data/kicad_models/RF_Module.3dshapes/ST-SiP-LGA-86-11x7.3mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_bluetooth_low_energy_802_15_4_stmicroelectronics_stm32wb5mmgh6tr)



[Browse this category](../../navigation/electronic/module/bluetooth_low_energy/802_15_4/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).