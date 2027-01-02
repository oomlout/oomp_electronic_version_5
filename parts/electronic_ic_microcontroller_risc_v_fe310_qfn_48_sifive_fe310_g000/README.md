# SiFive FE310-G000 RISC-V microcontroller, QFN-48

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/risc_v_fe310/qfn_48/sifive/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`10LVXC`** or the three words **borrow lazy flight**.






## Drawing and model handoff

- **assembly** — Hold assembly. Incompatible PCB. Relayout required, never fit this part to the 7 mm footprint. Verify 1.8 V connection on PLL_AVDD 7, separate PLL_AVSS 8 bypass, clock, reset and EP land. Confirm supply routing and silicon revision.
- **board evidence** — U1 on adafruit_feather_risc_v_pcb_feather_five. E310-G000 KiCad QFN48 7x7 with 0.50 pitch and grounded pad 49 split into 16 lands. QSPI flash on 1&#x2013;5/48, JTAG on 13&#x2013;16, +1V8 on 6/19/23/30/46, +3V3 on 11/12/32/47. Schematic unavailable. FE310-G000 p. 20 is 6&#x00D7;6 mm, pitch 0.40, EP 4.20. Source PCB 7&#x00D7;7 mm, pitch 0.50, centre 5.15. Pin 7 PLL_AVDD appears only on capacitor net C5.2.
- **dimensions** — G000 Fig. 7.1 6.00 &#x00D7; 6.00 &#x00D7; 0.85 with 48 pads at 0.40 pitch, 4.20 exposed paddle. Reuse checked QFN display geometry only. Dot size, edge fillets and model standoff illustrative.
- **land pattern** — Incompatible with source board 7 mm QFN at 0.50 pitch. New layout only. KiCad 0.85 &#x00D7; 0.20 on 5.90 mm rows, 4.20 EP versus Fig. 7.2 lands 0.65 &#x00D7; 0.20 on 5.85 mm rows, 4.40 centre. Review copper, stencil and ground vias.
- **marking** — P. 20 Fig. 7.1 specifies pin 1 laser ID area only. Show index only. No literal top code known.
- **model reference** — G000 Fig. 7.1 6.00 &#x00D7; 6.00 &#x00D7; 0.85 with 48 pads at 0.40 pitch, 4.20 exposed paddle. Reuse checked QFN display geometry only. Dot size, edge fillets and model standoff illustrative.
- **orientation** — Pin 1 QSPI_DQ_3 in laser-marked upper left, count counterclockwise viewed from top. Solder EP 49 to ground.
- **package reference** — QFN 48


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | SiFive |
| OOMP ID | `electronic_ic_microcontroller_risc_v_fe310_qfn_48_sifive_fe310_g000` |
| Type | IC |
| Package / style | qfn 48 |
| Outline | 6.0 &#x00D7; 6.0 mm |
| Documented pins | 49 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core | SiFive E31 up to 320 MHz. Preliminary specifications. |
| Core supply | 1.8 V &#x00B1;10% on VDD, AON_VDD, AON_IVDD and PLL_AVDD |
| Crystal | 16 MHz, 12 pF load. Check the oscillator and errata before use. |
| Io supply | 3.3 V &#x00B1;10% on IVDD and OTP_AIVDD |
| Pll | 1 uF between 7 and 8. Do not tie PLL_AVSS 8 directly to GND. |





## Engineering drawings


[![SiFive FE310-G000 RISC-V microcontroller, QFN-48 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 4.2 mm |
| Exposed Pad Width | 4.2 mm |
| Height | 0.85 mm |
| Lead Length | 0.4 mm |
| Lead Pitch | 0.4 mm |
| Lead Width | 0.2 mm |
| Length | 6.0 mm |
| Width | 6.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `FE310-G000` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | QSPI_DQ_3 | bidirectional |
| 2 | QSPI_DQ_2 | bidirectional |
| 3 | QSPI_DQ_1 | bidirectional |
| 4 | QSPI_DQ_0 | bidirectional |
| 5 | ~{QSPI_CS} | output |
| 6 | VDD | power_in |
| 7 | PLL_AVDD | power_in |
| 8 | PLL_AVSS | power_in |
| 9 | XTAL_XI | input |
| 10 | XTAL_XO | output |
| 11 | IVDD | power_in |
| 12 | OTP_AIVDD | power_in |
| 13 | JTAG_TCK | input |
| 14 | JTAG_TDO | output |
| 15 | JTAG_TMS | input |
| 16 | JTAG_TDI | input |
| 17 | AON_PMU_OUT_1 | output |
| 18 | ~{AON_PMU_DWAKEUP} | input |
| 19 | AON_IVDD | power_in |
| 20 | AON_PSD_LFALTCLK | input |
| 21 | AON_PSD_LFCLKSEL | input |
| 22 | AON_PMU_OUT_0 | output |
| 23 | AON_VDD | power_in |
| 24 | ~{AON_ERST} | input |
| 25 | GPIO_0 | bidirectional |
| 26 | GPIO_1 | bidirectional |
| 27 | GPIO_2 | bidirectional |
| 28 | GPIO_3 | bidirectional |
| 29 | GPIO_4 | bidirectional |
| 30 | VDD | passive |
| 31 | GPIO_5 | bidirectional |
| 32 | IVDD | passive |
| 33 | GPIO_9 | bidirectional |
| 34 | GPIO_10 | bidirectional |
| 35 | GPIO_11 | bidirectional |
| 36 | GPIO_12 | bidirectional |
| 37 | GPIO_13 | bidirectional |
| 38 | GPIO_16 | bidirectional |
| 39 | GPIO_17 | bidirectional |
| 40 | GPIO_18 | bidirectional |
| 41 | GPIO_19 | bidirectional |
| 42 | GPIO_20 | bidirectional |
| 43 | GPIO_21 | bidirectional |
| 44 | GPIO_22 | bidirectional |
| 45 | GPIO_23 | bidirectional |
| 46 | VDD | passive |
| 47 | IVDD | passive |
| 48 | QSPI_SCK | output |
| 49 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://xonstorage.z8.web.core.windows.net/pdf/crowdsupply_cshifive101_apr22_xonlink.pdf#page=1)



SiFive FE310-G000 preliminary datasheet v1p5 PDF pp. 5&#x2013;9, 13, 15&#x2013;17, 20&#x2013;21. Pin names from text &#x00A7;&#x00A7;2.3&#x2013;2.7 and KiCad FE310-G000. QSPI 3/4 use &#x00A7;2.6 over duplicate figure labels.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_risc_v_fe310_qfn_48_sifive_fe310_g000)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `risc_v_fe310` |
| 5 | `qfn_48` |
| 14 | `sifive` |
| 15 | `fe310_g000` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_risc_v_fe310_qfn_48_sifive_fe310_g000.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_risc_v_fe310_qfn_48_sifive_fe310_g000.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_risc_v_fe310_qfn_48_sifive_fe310_g000)



[Browse this category](../../navigation/electronic/ic/microcontroller/risc_v_fe310/qfn_48/sifive/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).