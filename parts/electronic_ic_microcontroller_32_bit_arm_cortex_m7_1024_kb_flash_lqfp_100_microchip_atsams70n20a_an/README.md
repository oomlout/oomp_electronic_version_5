# Microchip ATSAMS70N20A-AN SAM S70 Arm Cortex-M7, 1 MB, LQFP-100

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_arm_cortex_m7_1024_kb_flash/lqfp_100/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8TZWPN`** or the three words **tiny blue gravity**.






## Drawing and model handoff

- **assembly** — Check original A revision errata, JTAGSEL and TST defaults, audio and SD multiplexing, 11.2896 MHz oscillator compatibility with USB PLL, VBG bias, supply filtering and land pattern before use.
- **board evidence** — SparkFun Tsunami U3 IC-13238. Original A order explicit. Table 6-2 agrees on all primary pins. 3.3 V on VDDIN, IO and UTMII. VDDOUT feeds all four core pads, FB1 to UTMIC and FB2 to PLL. VBG R17 5.62 k and C20 10 pF. Check PLLUSB filter on pin 90, PB8/9 clock and actual USB usage. Population unspecified.
- **dimensions** — Section 61.5 gives 14 mm square body, 0.50 pitch. Nominal 16 mm overall span and 1.50 height from KiCad model, check production tolerances.
- **land pattern** — KiCad 0.30 &#x00D7; 1.60 at 7.675 offset. Original 0.28 &#x00D7; 1.50 at 7.90 offset. Check heel and toe overlap before reuse.
- **marking** — Section 60 states Atmel logo and order code. Show ATSAMS70N20A-AN only. Layout illustrative. Omit logo and additional YYWW, revision and lot fields.
- **model reference** — KiCad LQFP-100 14 mm mould and 0.5 pitch. Fixed code with illustrative type and placement.
- **orientation** — Pin 1 PD0 upper left in STEP (-6.087, +6.087 index). HSDM 94 and HSDP 95. Text orientation illustrative.
- **package reference** — N20A-AN original A variant, 100-lead LQFP. Exclude B revision and BGA orders. Check A silicon against current family documentation before substitution.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_32_bit_arm_cortex_m7_1024_kb_flash_lqfp_100_microchip_atsams70n20a_an` |
| Type | IC |
| Package / style | lqfp 100 |
| Outline | 16.0 &#x00D7; 16.0 mm |
| Documented pins | 100 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core | Arm Cortex-M7 with FPU, up to 300 MHz |
| Flash kb | 1024 |
| Sram kb | 384 |
| Temperature | N industrial, -40 to +105 &#x00B0;C |
| Usb supply | VDDIO 3.0&#x2013;3.6 V when using USB. Tie VDDUTMII to VDDIO. Observe separate core and PLL rail requirements. |





## Engineering drawings


[![Microchip ATSAMS70N20A-AN SAM S70 Arm Cortex-M7, 1 MB, LQFP-100 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 14.0 mm |
| Body Width | 14.0 mm |
| Height | 1.5 mm |
| Lead Pitch | 0.5 mm |
| Length | 16.0 mm |
| Width | 16.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ATSAMS70N20A-AN` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PD0 | bidirectional |
| 2 | PD31 | bidirectional |
| 3 | GND | power_in |
| 4 | VDDOUT | power_out |
| 5 | VDDIN | power_in |
| 6 | VREFN | input |
| 7 | GND | power_in |
| 8 | GND | power_in |
| 9 | VREFP | input |
| 10 | GND | power_in |
| 11 | PB1 | bidirectional |
| 12 | PB0 | bidirectional |
| 13 | PA20 | bidirectional |
| 14 | PA19 | bidirectional |
| 15 | PA18 | bidirectional |
| 16 | PA17 | bidirectional |
| 17 | PB2 | bidirectional |
| 18 | VDDCORE | power_in |
| 19 | VDDIO | power_in |
| 20 | PB3 | bidirectional |
| 21 | PA21 | bidirectional |
| 22 | VDDCORE | power_in |
| 23 | PD30 | bidirectional |
| 24 | PA7 | bidirectional |
| 25 | PA8 | bidirectional |
| 26 | PA22 | bidirectional |
| 27 | PA13 | bidirectional |
| 28 | VDDIO | power_in |
| 29 | GND | power_in |
| 30 | PA16 | bidirectional |
| 31 | PA23 | bidirectional |
| 32 | PD27 | bidirectional |
| 33 | PA15 | bidirectional |
| 34 | PA14 | bidirectional |
| 35 | PD25 | bidirectional |
| 36 | PD26 | bidirectional |
| 37 | PD24 | bidirectional |
| 38 | PA24 | bidirectional |
| 39 | VDDCORE | power_in |
| 40 | PA25 | bidirectional |
| 41 | PD22 | bidirectional |
| 42 | PA26 | bidirectional |
| 43 | PD21 | bidirectional |
| 44 | PA11 | bidirectional |
| 45 | PD20 | bidirectional |
| 46 | PA10 | bidirectional |
| 47 | PD19 | bidirectional |
| 48 | PA12 | bidirectional |
| 49 | PD18 | bidirectional |
| 50 | PA27 | bidirectional |
| 51 | PD28 | bidirectional |
| 52 | PA5 | bidirectional |
| 53 | PD17 | bidirectional |
| 54 | PA9 | bidirectional |
| 55 | PA4 | bidirectional |
| 56 | PD16 | bidirectional |
| 57 | PB6 | bidirectional |
| 58 | NRST | input |
| 59 | PD14 | bidirectional |
| 60 | TST | input |
| 61 | PB12 | bidirectional |
| 62 | PD13 | bidirectional |
| 63 | PB7 | bidirectional |
| 64 | PA3 | bidirectional |
| 65 | PD12 | bidirectional |
| 66 | PA2 | bidirectional |
| 67 | GND | power_in |
| 68 | VDDIO | power_in |
| 69 | PD11 | bidirectional |
| 70 | PA1 | bidirectional |
| 71 | PD10 | bidirectional |
| 72 | PA0 | bidirectional |
| 73 | JTAGSEL | input |
| 74 | PB4 | bidirectional |
| 75 | PD15 | bidirectional |
| 76 | VDDCORE | power_in |
| 77 | PB5 | bidirectional |
| 78 | PD9 | bidirectional |
| 79 | PA28 | bidirectional |
| 80 | PD8 | bidirectional |
| 81 | VDDIO | power_in |
| 82 | PA30 | bidirectional |
| 83 | PA31 | bidirectional |
| 84 | PD7 | bidirectional |
| 85 | PD6 | bidirectional |
| 86 | VDDPLL | power_in |
| 87 | PD5 | bidirectional |
| 88 | PD4 | bidirectional |
| 89 | PD3 | bidirectional |
| 90 | VDDPLLUSB | power_in |
| 91 | PD2 | bidirectional |
| 92 | PD1 | bidirectional |
| 93 | VDDUTMII | power_in |
| 94 | HSDM | bidirectional |
| 95 | HSDP | bidirectional |
| 96 | VDDUTMIC | power_in |
| 97 | VBG | input |
| 98 | PB8 | bidirectional |
| 99 | PB9 | bidirectional |
| 100 | PB13 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/ATSAMS70N20)



Microchip DS60001527J &#x00A7;&#x00A7;2, 6.4 Table 6-2, 7.1, 60 and 61.5. PDF pp. 33&#x2013;35, 1960 and 1969. Original A order cross-check https://www.digikey.com/en/products/detail/microchip-technology/ATSAMS70N20A-AN/5235915





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_32_bit_arm_cortex_m7_1024_kb_flash_lqfp_100_microchip_atsams70n20a_an)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `32_bit_arm_cortex_m7_1024_kb_flash` |
| 5 | `lqfp_100` |
| 14 | `microchip` |
| 15 | `atsams70n20a_an` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_32_bit_arm_cortex_m7_1024_kb_flash_lqfp_100_microchip_atsams70n20a_an.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_32_bit_arm_cortex_m7_1024_kb_flash_lqfp_100_microchip_atsams70n20a_an.kicad_mod) |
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
| **Lqfp-100 14x14mm p0.5mm** | — | [STEP](data/kicad_models/Package_QFP.3dshapes/LQFP-100_14x14mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_32_bit_arm_cortex_m7_1024_kb_flash_lqfp_100_microchip_atsams70n20a_an)



[Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_arm_cortex_m7_1024_kb_flash/lqfp_100/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).