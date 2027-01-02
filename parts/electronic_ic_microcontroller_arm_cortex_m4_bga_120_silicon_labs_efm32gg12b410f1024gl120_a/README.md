# Silicon Labs EFM32GG12B410F1024GL120-A Giant Gecko 72 MHz Cortex-M4, BGA120

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/arm_cortex_m4/bga_120/silicon_labs/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`9LRTGO`** or the three words **wage emerge casino**.






## Drawing and model handoff

- **assembly** — Check revision, power sequencing, regulator loading on A12, J13 decoupling and SWD firmware before substitution. Confirm current drawing and via escape.
- **board evidence** — SparkFun U3 IC-16889. All 120 labels and positions compared to 5.3. USB A13/B13, V_USB A11/B12, reset M7 also tied PB9, DECOUPLE J13. Ground pins match. Verify shared debug IO drive modes.
- **dimensions** — Table 6.1, height 0.78&#x2013;0.90, typical 0.84, A1 gap 0.18, substrate 0.21, mould 0.45 reference. Ball diameter 0.20&#x2013;0.30.
- **land pattern** — OOMP_Custom:electronic_ic_microcontroller_arm_cortex_m4_bga_120_silicon_labs_efm32gg12b410f1024gl120_a per table 6.2. Circular 0.20 NSMD with 0.06 mask expansion per side, 1:1 apertures, 0.125 stencil. No EP.
- **marking** — EFM32 and A1 dot as solid legend per fig 6.3. Exclude unspecified ten-character designation, revision/trace and year/week. Top texture left empty.
- **model reference** — Tables 6.1 and 6.2 with fig 6.3. Nominal outline, rounded mould, illustrative ball immersion, substrate color and italic lettering.
- **orientation** — A1 upper left dot, PE15. 13 x 13 minus central 7 x 7. Skip I. Columns increase right, rows down.
- **package reference** — G temperature class, L120, revision A. Exact order p. 5. Source omits revision. Do not infer packing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Silicon Labs |
| OOMP ID | `electronic_ic_microcontroller_arm_cortex_m4_bga_120_silicon_labs_efm32gg12b410f1024gl120_a` |
| Type | IC |
| Package / style | bga 120 |
| Outline | 7 &#x00D7; 7 mm |
| Documented pins | 120 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Frequency | 72 MHz max, VSCALE2 WS3 |
| Gpio | 93 |
| Memory | 1024 kB flash, 192 kB RAM |
| Supply | AVDD 1.8&#x2013;3.8 V, nominal 3.3 V. Consult table 4.2 for DVDD/IOVDD and USB regulator requirements. |
| Temperature | -40 to 85 C |





## Engineering drawings


[![Silicon Labs EFM32GG12B410F1024GL120-A Giant Gecko 72 MHz Cortex-M4, BGA120 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Ball Diameter | 0.25 mm |
| Height | 0.84 mm |
| Height Max | 0.9 mm |
| Length | 7 mm |
| Pitch | 0.5 mm |
| Width | 7 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `EFM32GG12B410F1024GL120-A` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A1 | PE15 | bidirectional |
| A10 | PF2 | bidirectional |
| A11 | VREGI | power_in |
| A12 | VREGO | power_out |
| A13 | PF11 | bidirectional |
| A2 | PE14 | bidirectional |
| A3 | PE12 | bidirectional |
| A4 | PE9 | bidirectional |
| A5 | PD11 | bidirectional |
| A6 | PD9 | bidirectional |
| A7 | PF7 | bidirectional |
| A8 | PF5 | bidirectional |
| A9 | PF4 | bidirectional |
| B1 | PA15 | bidirectional |
| B10 | PF1 | bidirectional |
| B11 | PF12 | bidirectional |
| B12 | VBUS | power_in |
| B13 | PF10 | bidirectional |
| B2 | PE13 | bidirectional |
| B3 | PE11 | bidirectional |
| B4 | PE8 | bidirectional |
| B5 | PD12 | bidirectional |
| B6 | PD10 | bidirectional |
| B7 | PF8 | bidirectional |
| B8 | PF6 | bidirectional |
| B9 | PF3 | bidirectional |
| C1 | PA1 | bidirectional |
| C10 | PF0 | bidirectional |
| C11 | PE4 | bidirectional |
| C12 | PC14 | bidirectional |
| C13 | PC15 | bidirectional |
| C2 | PA0 | bidirectional |
| C3 | PE10 | bidirectional |
| C4 | PD13 | bidirectional |
| C5 | VSS | power_in |
| C6 | IOVDD1 | power_in |
| C7 | PF9 | bidirectional |
| C8 | VSS | power_in |
| C9 | IOVDD0 | power_in |
| D1 | PA3 | bidirectional |
| D11 | PE5 | bidirectional |
| D12 | PC12 | bidirectional |
| D13 | PC13 | bidirectional |
| D2 | PA2 | bidirectional |
| D3 | PB15 | bidirectional |
| E1 | PA6 | bidirectional |
| E11 | PE6 | bidirectional |
| E12 | PC10 | bidirectional |
| E13 | PC11 | bidirectional |
| E2 | PA5 | bidirectional |
| E3 | PA4 | bidirectional |
| F1 | PB0 | bidirectional |
| F11 | PE7 | bidirectional |
| F12 | PC8 | bidirectional |
| F13 | PC9 | bidirectional |
| F2 | PB1 | bidirectional |
| F3 | PB2 | bidirectional |
| G1 | PB3 | bidirectional |
| G11 | PE0 | bidirectional |
| G12 | PE1 | bidirectional |
| G13 | PE3 | bidirectional |
| G2 | PB4 | bidirectional |
| G3 | IOVDD0 | power_in |
| H1 | PB5 | bidirectional |
| H11 | DVDD | power_in |
| H12 | PE2 | bidirectional |
| H13 | PC7 | bidirectional |
| H2 | PB6 | bidirectional |
| H3 | VSS | power_in |
| J1 | PD14 | bidirectional |
| J11 | IOVDD0 | power_in |
| J12 | PC6 | bidirectional |
| J13 | DECOUPLE | power_out |
| J2 | PD15 | bidirectional |
| J3 | VSS | power_in |
| K1 | PC0 | bidirectional |
| K11 | VSS | power_in |
| K12 | VSS | power_in |
| K13 | PD8 | bidirectional |
| K2 | PC1 | bidirectional |
| K3 | IOVDD0 | power_in |
| L1 | PC2 | bidirectional |
| L10 | PD0 | bidirectional |
| L11 | PD1 | bidirectional |
| L12 | PD4 | bidirectional |
| L13 | PD7 | bidirectional |
| L2 | PC3 | bidirectional |
| L3 | PA7 | bidirectional |
| L4 | IOVDD0 | power_in |
| L5 | VSS | power_in |
| L6 | VSS | power_in |
| L7 | IOVDD0 | power_in |
| L8 | PB9 | bidirectional |
| L9 | PB10 | bidirectional |
| M1 | PB7 | bidirectional |
| M10 | AVDD | power_in |
| M11 | VSS | power_in |
| M12 | PD3 | bidirectional |
| M13 | PD6 | bidirectional |
| M2 | PC4 | bidirectional |
| M3 | PA8 | bidirectional |
| M4 | PA10 | bidirectional |
| M5 | PA13 | bidirectional |
| M6 | PA14 | bidirectional |
| M7 | ~{RESET} | input |
| M8 | VSS | power_in |
| M9 | AVDD | power_in |
| N1 | PB8 | bidirectional |
| N10 | PB14 | bidirectional |
| N11 | AVDD | power_in |
| N12 | PD2 | bidirectional |
| N13 | PD5 | bidirectional |
| N2 | PC5 | bidirectional |
| N3 | PA9 | bidirectional |
| N4 | PA11 | bidirectional |
| N5 | PA12 | bidirectional |
| N6 | PB11 | bidirectional |
| N7 | PB12 | bidirectional |
| N8 | VSS | power_in |
| N9 | PB13 | bidirectional |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_arm_cortex_m4_bga_120_silicon_labs_efm32gg12b410f1024gl120_a)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `arm_cortex_m4` |
| 5 | `bga_120` |
| 14 | `silicon_labs` |
| 15 | `efm32gg12b410f1024gl120_a` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_arm_cortex_m4_bga_120_silicon_labs_efm32gg12b410f1024gl120_a.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_arm_cortex_m4_bga_120_silicon_labs_efm32gg12b410f1024gl120_a.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_arm_cortex_m4_bga_120_silicon_labs_efm32gg12b410f1024gl120_a)



[Browse this category](../../navigation/electronic/ic/microcontroller/arm_cortex_m4/bga_120/silicon_labs/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).