# Microchip ATSAMD10D14A-MUT SAM D10 Arm Cortex-M0+ 16 KB flash QFN-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_arm_cortex_m0_plus_16_kb_flash/qfn_24/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8GM5VL`** or the three words **sugar thunder trade**.






## Drawing and model handoff

- **assembly** — Check ground connection and stencil at EP. Verify PA22/23 SERCOM, PA04 touch channel and PA30/31 SWD. PA24/25 labels D-/D+ do not imply USB hardware on D10.
- **board evidence** — STEMMA Soil Sensor IC1. All 24 positions agree. 3 sensor, 13&#x2013;14 address, 15&#x2013;16 I2C, 17 ACT, 18 reset, 19&#x2013;20 SWD, 23 ground, 24 3V3. THERM grounded on host, no EP electrical assignment on pinout. MUT selection, grade unconfirmed.
- **dimensions** — 4 &#x00D7; 4 mm, 0.80&#x2013;0.90 high, 2.45&#x2013;2.75 exposed pad.
- **land pattern** — 0.5 pitch. 0.825 &#x00D7; 0.25 lands at &#x00B1;1.9375 vs Adafruit 0.80 &#x00D7; 0.28 at &#x00B1;2.0. Pad 25 maps THERM. Host 1.778 square is smaller than package EP. Verify coverage and paste windows.
- **marking** — LCSC C177166 photo shows Atmel above SAMD10U, dot at upper left. Plain text approximation. Omit trace and origin lines. PDF p. 6 confirms the order, not the print.
- **model reference** — KiCad QFN-24 with 2.6 EP resized to 0.85 mm high. Typography and lead ends illustrative.
- **orientation** — Pin 1 upper left. PA02 starts the left edge.
- **package reference** — MUT QFN-24 tape and reel. Exclude WLCSP20 UUT, SOIC20 and SAM D11.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_32_bit_arm_cortex_m0_plus_16_kb_flash_qfn_24_microchip_atsamd10d14a_mut` |
| Type | IC |
| Package / style | qfn 24 |
| Outline | 4.0 &#x00D7; 4.0 mm |
| Documented pins | 25 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core | Arm Cortex-M0+ up to 48 MHz |
| Memory | 16 KB flash and 4 KB SRAM |
| Supply | 1.62 to 3.63 V subject to clock limits |





## Engineering drawings


[![Microchip ATSAMD10D14A-MUT SAM D10 Arm Cortex-M0+ 16 KB flash QFN-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Side | 2.6 mm |
| Height | 0.85 mm |
| Lead Pitch | 0.5 mm |
| Length | 4.0 mm |
| Maximum Height | 0.9 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ATSAMD10D14A-MUT` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PA02 | bidirectional |
| 2 | PA03 | bidirectional |
| 3 | PA04 | bidirectional |
| 4 | PA05 | bidirectional |
| 5 | PA06 | bidirectional |
| 6 | PA07 | bidirectional |
| 7 | PA08 | bidirectional |
| 8 | PA09 | bidirectional |
| 9 | PA10 | bidirectional |
| 10 | PA11 | bidirectional |
| 11 | PA14 | bidirectional |
| 12 | PA15 | bidirectional |
| 13 | PA16 | bidirectional |
| 14 | PA17 | bidirectional |
| 15 | PA22 | bidirectional |
| 16 | PA23 | bidirectional |
| 17 | PA27 | bidirectional |
| 18 | PA28/~{RESET} | bidirectional |
| 19 | PA30/SWCLK | bidirectional |
| 20 | PA31/SWDIO | bidirectional |
| 21 | PA24 | bidirectional |
| 22 | PA25 | bidirectional |
| 23 | GND | power_in |
| 24 | VDD | power_in |
| 25 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/ATSAMD10D14)



Atmel 42242H SAM D10 PDF pp. 1&#x2013;2, 6, 10, 846 (printed 845). https://www.lcsc.com/product-detail/C177166.html exact order photo queue/301_600/evidence/514/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_32_bit_arm_cortex_m0_plus_16_kb_flash_qfn_24_microchip_atsamd10d14a_mut)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `32_bit_arm_cortex_m0_plus_16_kb_flash` |
| 5 | `qfn_24` |
| 14 | `microchip` |
| 15 | `atsamd10d14a_mut` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_32_bit_arm_cortex_m0_plus_16_kb_flash_qfn_24_microchip_atsamd10d14a_mut.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_32_bit_arm_cortex_m0_plus_16_kb_flash_qfn_24_microchip_atsamd10d14a_mut.kicad_mod) |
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
| **Qfn-24-1ep 4x4mm p0.5mm ep2.6x2.6mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_32_bit_arm_cortex_m0_plus_16_kb_flash_qfn_24_microchip_atsamd10d14a_mut)



[Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_arm_cortex_m0_plus_16_kb_flash/qfn_24/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).