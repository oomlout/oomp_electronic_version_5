# Espressif ESP32-P4NRW32X dual-core RISC-V MCU, 32 MB PSRAM, QFN-104

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/risc_v/qfn_104/espressif/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2BY7TU`** or the three words **design cabin leaf**.






## Drawing and model handoff

- **assembly** — Check revision compatibility, PSRAM voltage and straps against the actual assembly. Review MIPI, flash and regulator routing before reuse.
- **board evidence** — Rank 151. Both SparkFun U1 designs cite IC-27917 and a v1.3 document link. Their linked SparkFun resource PDF now describes v3.x. The 32 MB X part is a catalogue candidate only. Memory option and die revision on those boards are unresolved.
- **dimensions** — 10 &#x00D7; 10 mm, thickness 0.80&#x2013;0.90 mm and 7.40&#x2013;7.60 mm ground pad.
- **land pattern** — SparkFun RedBoard 0.60 &#x00D7; 0.20 mm lands on 9.8 mm span. Central 7.5 mm copper with 16 proposed stencil windows at 59.8% coverage. Verify process and ground vias.
- **marking** — https://documentation.espressif.com/projects/esp-packaging/en/latest/esp32p4/01-marking/index_chip.html shows product name below the logo with pin 1 upper left. Show only ESP32-P4 from Fig. 2-1. Specification string, logo and variable tracking lines omitted pending exact photo.
- **model reference** — Nominal package per Fig. 6-1. Simplified contacts, no corner detail.
- **orientation** — Pin 1 GPIO1 upper left. Centre ground is pin 105.
- **package reference** — Espressif Fig. 6-1 QFN104 with exposed pad 105.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Espressif Systems |
| OOMP ID | `electronic_ic_microcontroller_risc_v_qfn_104_espressif_esp32_p4nrw32x` |
| Type | IC |
| Package / style | qfn 104 |
| Outline | 10 &#x00D7; 10 mm |
| Documented pins | 105 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Processor | Dual-core RISC-V with LP core |
| Psram | 32 MB, 1.8 V |
| Temperature | -40 to +85 &#x00B0;C |





## Engineering drawings


[![Espressif ESP32-P4NRW32X dual-core RISC-V MCU, 32 MB PSRAM, QFN-104 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 7.5 mm |
| Height | 0.85 mm |
| Lead Pitch | 0.35 mm |
| Length | 10 mm |
| Width | 10 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ESP32-P4NRW32X` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GPIO1 | bidirectional |
| 2 | GPIO2 | bidirectional |
| 3 | GPIO3 | bidirectional |
| 4 | GPIO4 | bidirectional |
| 5 | GPIO5 | bidirectional |
| 6 | GPIO6 | bidirectional |
| 7 | GPIO7 | bidirectional |
| 8 | GPIO8 | bidirectional |
| 9 | VDD_LP | power_in |
| 10 | GPIO9 | bidirectional |
| 11 | GPIO10 | bidirectional |
| 12 | GPIO11 | bidirectional |
| 13 | GPIO12 | bidirectional |
| 14 | GPIO13 | bidirectional |
| 15 | GPIO14 | bidirectional |
| 16 | GPIO15 | bidirectional |
| 17 | GPIO16 | bidirectional |
| 18 | GPIO17 | bidirectional |
| 19 | GPIO18 | bidirectional |
| 20 | GPIO19 | bidirectional |
| 21 | VDD_IO_0 | power_in |
| 22 | GPIO20 | bidirectional |
| 23 | GPIO21 | bidirectional |
| 24 | GPIO22 | bidirectional |
| 25 | GPIO23 | bidirectional |
| 26 | VDD_HP_0 | power_in |
| 27 | FLASH_CS | output |
| 28 | FLASH_Q | bidirectional |
| 29 | FLASH_WP | bidirectional |
| 30 | VDD_FLASHIO | power_in |
| 31 | FLASH_HOLD | bidirectional |
| 32 | FLASH_CK | output |
| 33 | FLASH_D | bidirectional |
| 34 | DSI_REXT | passive |
| 35 | DSI_DATAP1 | output |
| 36 | DSI_DATAN1 | output |
| 37 | DSI_CLKN | output |
| 38 | DSI_CLKP | output |
| 39 | DSI_DATAP0 | output |
| 40 | DSI_DATAN0 | output |
| 41 | VDD_MIPI_DPHY | power_in |
| 42 | CSI_DATAN0 | input |
| 43 | CSI_DATAP0 | input |
| 44 | CSI_CLKP | input |
| 45 | CSI_CLKN | input |
| 46 | CSI_DATAN1 | input |
| 47 | CSI_DATAP1 | input |
| 48 | CSI_REXT | passive |
| 49 | USB_DM | bidirectional |
| 50 | USB_DP | bidirectional |
| 51 | VDD_USBPHY | power_in |
| 52 | GPIO24 | bidirectional |
| 53 | GPIO25 | bidirectional |
| 54 | VDD_HP_1 | power_in |
| 55 | GPIO26 | bidirectional |
| 56 | GPIO27 | bidirectional |
| 57 | GPIO28 | bidirectional |
| 58 | GPIO29 | bidirectional |
| 59 | VDD_PSRAM_0 | power_in |
| 60 | GPIO30 | bidirectional |
| 61 | GPIO31 | bidirectional |
| 62 | VDD_IO_4 | power_in |
| 63 | GPIO32 | bidirectional |
| 64 | GPIO33 | bidirectional |
| 65 | GPIO34 | bidirectional |
| 66 | GPIO35 | bidirectional |
| 67 | VDD_PSRAM_1 | power_in |
| 68 | GPIO36 | bidirectional |
| 69 | GPIO37 | bidirectional |
| 70 | GPIO38 | bidirectional |
| 71 | VDDO_FLASH | power_out |
| 72 | VDDO_PSRAM | power_out |
| 73 | VDDO_3 | power_out |
| 74 | VDDO_4 | power_out |
| 75 | VDD_LDO | power_in |
| 76 | VDD_HP_2 | power_in |
| 77 | VDD_DCDCC | power_in |
| 78 | FB_DCDC | input |
| 79 | EN_DCDC | output |
| 80 | GPIO39 | bidirectional |
| 81 | GPIO40 | bidirectional |
| 82 | GPIO41 | bidirectional |
| 83 | GPIO42 | bidirectional |
| 84 | GPIO43 | bidirectional |
| 85 | VDD_IO_5 | power_in |
| 86 | GPIO44 | bidirectional |
| 87 | GPIO45 | bidirectional |
| 88 | GPIO46 | bidirectional |
| 89 | GPIO47 | bidirectional |
| 90 | GPIO48 | bidirectional |
| 91 | VDD_HP_3 | power_in |
| 92 | GPIO49 | bidirectional |
| 93 | GPIO50 | bidirectional |
| 94 | GPIO51 | bidirectional |
| 95 | GPIO52 | bidirectional |
| 96 | VDD_IO_6 | power_in |
| 97 | GPIO53 | bidirectional |
| 98 | GPIO54 | bidirectional |
| 99 | XTAL_N | passive |
| 100 | XTAL_P | passive |
| 101 | VDD_ANA | power_in |
| 102 | VDD_BAT | power_in |
| 103 | CHIP_PU | input |
| 104 | GPIO0 | bidirectional |
| 105 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://docs.sparkfun.com/SparkFun_IoT_RedBoard-ESP32-P4/Resources)



ESP32-P4 Series pre-release v0.7 from SparkFun, order p. 11, pins pp. 13&#x2013;16, outline p. 93. Applies to revision v3.x. Check the order and silicon revision before assembly.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_risc_v_qfn_104_espressif_esp32_p4nrw32x)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `risc_v` |
| 5 | `qfn_104` |
| 14 | `espressif` |
| 15 | `esp32_p4nrw32x` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_risc_v_qfn_104_espressif_esp32_p4nrw32x.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_risc_v_qfn_104_espressif_esp32_p4nrw32x.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_risc_v_qfn_104_espressif_esp32_p4nrw32x)



[Browse this category](../../navigation/electronic/ic/microcontroller/risc_v/qfn_104/espressif/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).