# SIMCom SIM800L quad-band GSM and GPRS module, LGA-88

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/cellular_gsm_gprs/simcom/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`LZU2UP`** or the three words **autumn earn mushroom**.






## Drawing and model handoff

- **assembly** — Block substitution on all three. Check exact H/L silicon, NC conflicts, antenna matching, 2G service availability, SIM and UART levels and 2 A bursts before use.
- **board evidence** — Feather 32u4 FONA, FONA 800 breakout and shield U1 all say SIM800H/L. All ground pad 57 as FM_ANT_N, conflicting with MT6261 NC. Feather routes 36 to X7.FP on N$6. Others use 17 on HP+. Legacy inner side rows at &#x00B1;6.36 vs &#x00B1;6.45, pad 77 reduced to 1.50 square. Verify land rotation.
- **dimensions** — 17.80 &#x00D7; 15.80 &#x00D7; 2.40 mm, each &#x00B1;0.15. Shield 17.10 &#x00D7; 15.10, board 0.80. Terminals on 1.40 pitch and 12 ground lands on 2.60 &#x00D7; 3.00 pitch.
- **land pattern** — Fig. 4 top view lands 1.10 &#x00D7; 0.90 radial, centre group 2.30 &#x00D7; 2.70 with 1.03 chamfer at 77. Keep clear 18.80 &#x00D7; 16.80. Confirm stencil and RF keepouts.
- **marking** — LCSC C124276 shows SIM800L at upper right on a white label. Retain model only. Omit logo, certification, identifiers and matrix code. Label rotation relative to underside inferred.
- **model reference** — Hardware fig. 3 envelope with shield, label and two perimeter rows. Approximate corner radii, shield seam, label placement and pad 77 cut. Pad centres aligned to fig. 4.
- **orientation** — Top view pad 1 VBAT upper left, chamfer at pad 77. Use Table 5 for USB_DN 19 and USB_DP 59. Keep 36 and 57 open. Check ISINK direction before use.
- **package reference** — SIM800L MT6261 LGA-88, hardware.pdf V1.01 pp. 15&#x2013;20. Verify revision on receipt. Exclude SIM800H and carrier boards.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | SIMCom |
| OOMP ID | `electronic_module_cellular_gsm_gprs_simcom_sim800l` |
| Type | Module |
| Package / style | cellular gsm gprs |
| Outline | 17.8 &#x00D7; 15.8 mm |
| Documented pins | 88 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Frequency bands mhz | 850/900/1800/1900 |
| Network | 2G GSM/GPRS |
| Peak current a | 2 |
| Supply | 3.4&#x2013;4.4 V, 4.0 V recommended |





## Engineering drawings


[![SIMCom SIM800L quad-band GSM and GPRS module, LGA-88 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.4 mm |
| Lead Pitch | 1.4 mm |
| Length | 17.8 mm |
| Pcb Thickness | 0.8 mm |
| Shield Length | 17.1 mm |
| Shield Width | 15.1 mm |
| Width | 15.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SIM800L` |
| JLCPCB | [`C124276`](https://jlcpcb.com/partdetail/C124276) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VBAT | power_in |
| 2 | GND | power_in |
| 3 | GPIO1 | bidirectional |
| 4 | STATUS | output |
| 5 | RF_SYNC | output |
| 6 | GND | power_in |
| 7 | VBUS | power_in |
| 8 | GND | power_in |
| 9 | MIC2P | input |
| 10 | MIC2N | input |
| 11 | SPK2N | output |
| 12 | MIC1N | input |
| 13 | SPK1N | output |
| 14 | SIM_DATA | bidirectional |
| 15 | SIM_RST | output |
| 16 | SIM_VDD | power_out |
| 17 | FM_ANT | input |
| 18 | VDD_EXT | power_out |
| 19 | USB_DN | bidirectional |
| 20 | KBC0 | input |
| 21 | KBC3 | input |
| 22 | KBC2 | input |
| 23 | KBR3 | output |
| 24 | KBC4 | input |
| 25 | KBC1 | input |
| 26 | PWM | output |
| 27 | GPIO2 | bidirectional |
| 28 | GPIO3 | bidirectional |
| 29 | PCM_CLK | output |
| 30 | PCM_OUT | output |
| 31 | RXD | input |
| 32 | TXD | output |
| 33 | RTS | input |
| 34 | CTS | output |
| 35 | GND | power_in |
| 36 | NC | no_connect |
| 37 | GND | power_in |
| 38 | GND | power_in |
| 39 | GND | power_in |
| 40 | GSM_ANT | bidirectional |
| 41 | GND | power_in |
| 42 | VBAT | power_in |
| 43 | GND | power_in |
| 44 | GND | power_in |
| 45 | GND | power_in |
| 46 | ISINK1 | passive |
| 47 | ISINK0 | passive |
| 48 | PWRKEY | input |
| 49 | ~{RESET} | input |
| 50 | ADC | input |
| 51 | SPK2P | output |
| 52 | MIC1P | input |
| 53 | SPK1P | output |
| 54 | SIM_DET | input |
| 55 | SIM_CLK | output |
| 56 | VRTC | bidirectional |
| 57 | NC | no_connect |
| 58 | GND | power_in |
| 59 | USB_DP | bidirectional |
| 60 | KBR1 | output |
| 61 | KBR2 | output |
| 62 | KBR0 | output |
| 63 | KBR4 | output |
| 64 | NETLIGHT | output |
| 65 | PCM_SYNC | output |
| 66 | PCM_IN | input |
| 67 | GND | power_in |
| 68 | RI | output |
| 69 | DTR | input |
| 70 | DCD | output |
| 71 | GND | power_in |
| 72 | GND | power_in |
| 73 | GND | power_in |
| 74 | SCL | output |
| 75 | SDA | bidirectional |
| 76 | GND | power_in |
| 77 | GND | power_in |
| 78 | GND | power_in |
| 79 | GND | power_in |
| 80 | GND | power_in |
| 81 | GND | power_in |
| 82 | GND | power_in |
| 83 | GND | power_in |
| 84 | GND | power_in |
| 85 | GND | power_in |
| 86 | GND | power_in |
| 87 | GND | power_in |
| 88 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



SIMCom SIM800L brief v1005 via LCSC C124276. MT6261 Hardware Design V1.01 pp. 15&#x2013;20 and photographs under queue/601_1100/evidence/656/. Confirm redistribution rights for confidential-marked hardware.pdf before publication.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_cellular_gsm_gprs_simcom_sim800l)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `cellular_gsm_gprs` |
| 14 | `simcom` |
| 15 | `sim800l` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_cellular_gsm_gprs_simcom_sim800l.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_cellular_gsm_gprs_simcom_sim800l.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_cellular_gsm_gprs_simcom_sim800l)



[Browse this category](../../navigation/electronic/module/cellular_gsm_gprs/simcom/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).