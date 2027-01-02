# Particle P1REEL P1 Wi-Fi module with STM32F205, PCB antenna and U.FL

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/particle/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8M764S`** or the three words **system purpose bridge**.






## Drawing and model handoff

- **assembly** — Hold for legacy availability, Device OS and firmware compatibility, antenna keepout on all layers, power decoupling and paste. Check PA8 clock, spare numbering and reset before reuse.
- **board evidence** — SparkFun Photon RedBoard U1 IC-12589, WM-N-BM-14 rotated from selected footprint. Original 1.40 long perimeter lands, 1.20 grounds. 2/3/5/26/27 to 3.3V, 38 VBAT, 61/62 USB, 65&#x2013;73 GND. SPARE1&#x2013;6 map to P1S0&#x2013;5.
- **dimensions** — 20 &#x00D7; 28 &#x00D7; 2 nominal. 1.0 pitch, nine grounds 1.0 square on 3.5 &#x00D7; 3.0 grid. Two isolated 1.0 pads.
- **land pattern** — Particle p. 19 nominal 0.60 &#x00D7; 1.20 perimeter, 1.20 square grounds and isolated pads. &#x00B1;0.02 drawing closure rounded. Outer keepout covers central antenna area only. Extend across full 11 mm antenna end on ALL layers except required isolated pads.
- **marking** — WM-N-BM-14-S upright near lower left of shield per Particle p. 18 and SparkFun angled photo. Omit certification marks, matrix and tracking codes.
- **model reference** — Particle p. 18 outline and pad sizes. Shield step, antenna trace, U.FL, laminate thickness and exposed pads simplified for display only.
- **orientation** — Rotate p. 19 clockwise 90 degrees to put antenna at top, pin 1 left of can, U.FL upper left. Pin 34 reset, 7 debug, 74/75 NC.
- **package reference** — Particle P1 with antenna above shield. Use drawing metric dimensions, prose inch conversion swaps axes.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Particle |
| OOMP ID | `electronic_module_wifi_particle_p1reel` |
| Type | Module |
| Package / style | wifi |
| Outline | 20.0 &#x00D7; 28.0 mm |
| Documented pins | 75 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backup | VBAT_MICRO 1.65&#x2013;3.6 V |
| Interfaces | USB FS, UART, SPI, I&#x00B2;C, ADC, DAC, 2.4 GHz Wi-Fi |
| Processor | STM32F205RGY6 Cortex-M3 and BCM43362 |
| Supply | 3.0 to 3.6 V, regulated source capable of 600 mA continuous |





## Engineering drawings


[![Particle P1REEL P1 Wi-Fi module with STM32F205, PCB antenna and U.FL A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Ground Pitch X | 3.5 mm |
| Ground Pitch Y | 3.0 mm |
| Height | 2.0 mm |
| Length | 20.0 mm |
| Pitch | 1.0 mm |
| Width | 28.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `P1REEL` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | VBAT_WL | power_in |
| 3 | VBAT_WL | power_in |
| 4 | GND | power_in |
| 5 | VDDIO_3V3_WL | power_in |
| 6 | GND | power_in |
| 7 | WL_REG_ON | input |
| 8 | NC | no_connect |
| 9 | NC | no_connect |
| 10 | NC | no_connect |
| 11 | NC | no_connect |
| 12 | NC | no_connect |
| 13 | GND | power_in |
| 14 | NC | no_connect |
| 15 | GND | power_in |
| 16 | WL_JTAG_TDI | input |
| 17 | WL_JTAG_TCK | input |
| 18 | WL_JTAG_TRSTN | input |
| 19 | WL_JTAG_TMS | input |
| 20 | WL_JTAG_TDO | output |
| 21 | PA6/MISO | bidirectional |
| 22 | PA5/SCK | bidirectional |
| 23 | PA7/MOSI | bidirectional |
| 24 | PA4/SS | bidirectional |
| 25 | GND | power_in |
| 26 | VDD_3V3 | power_in |
| 27 | VDD_3V3 | power_in |
| 28 | GND | power_in |
| 29 | PA1/RTS2 | bidirectional |
| 30 | PA0/CTS2 | bidirectional |
| 31 | PA3/RX2 | bidirectional |
| 32 | PA2/TX2 | bidirectional |
| 33 | PA8/TESTMODE | bidirectional |
| 34 | MICRO_RST_N | input |
| 35 | PB6/SCL | bidirectional |
| 36 | PB7/SDA | bidirectional |
| 37 | GND | power_in |
| 38 | VBAT_MICRO | power_in |
| 39 | GND | power_in |
| 40 | PB0/P1S0 | bidirectional |
| 41 | PB1/P1S1 | bidirectional |
| 42 | PC0/P1S2 | bidirectional |
| 43 | PC3/A1 | bidirectional |
| 44 | PC4/P1S3 | bidirectional |
| 45 | PB5/D2 | bidirectional |
| 46 | PC7/SETUP | bidirectional |
| 47 | PC13/P1S4 | bidirectional |
| 48 | PC1/P1S5 | bidirectional |
| 49 | PC2/A2 | bidirectional |
| 50 | PC5/A0 | bidirectional |
| 51 | PB4/D3 | bidirectional |
| 52 | PB3/D4 | bidirectional |
| 53 | PA15/D5 | bidirectional |
| 54 | PA13/D7 | bidirectional |
| 55 | PA14/D6 | bidirectional |
| 56 | BTCX_STATUS | input |
| 57 | BTCX_RF_ACTIVE | input |
| 58 | BTCX_TXCONF | output |
| 59 | GND | power_in |
| 60 | WL_SLEEP_CLK | passive |
| 61 | PA12/USB_DP | bidirectional |
| 62 | PA11/USB_DM | bidirectional |
| 63 | PA10/RX | bidirectional |
| 64 | PA9/TX | bidirectional |
| 65 | GND | power_in |
| 66 | GND | power_in |
| 67 | GND | power_in |
| 68 | GND | power_in |
| 69 | GND | power_in |
| 70 | GND | power_in |
| 71 | GND | power_in |
| 72 | GND | power_in |
| 73 | GND | power_in |
| 74 | PAD1 | no_connect |
| 75 | PAD2 | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://docs.particle.io/reference/datasheets/wi-fi/p1-datasheet/)



Particle P1 datasheet pp. 3&#x2013;5, 13&#x2013;15, 18&#x2013;19, 23 and https://learn.sparkfun.com/tutorials/photon-redboard-hookup-guide/all identify P1. USI shield code WM-N-BM-14-S. Legacy reel of 500, NRND at publication. Module now deprecated.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_particle_p1reel)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 14 | `particle` |
| 15 | `p1reel` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_particle_p1reel.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_particle_p1reel.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_particle_p1reel)



[Browse this category](../../navigation/electronic/module/wifi/particle/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).