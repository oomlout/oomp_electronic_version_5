# RAiO RA8875L3N TFT LCD controller with touch interface, LQFP-100

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/controller/tft_lcd/lqfp_100/raio/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8860OY`** or the three words **spot sense churn**.






## Drawing and model handoff

- **assembly** — Hold assembly. Pin 5 OSC_VDD and pin 60 LDO_OUT share the 1.5V net. Both are outputs on p. 12. Figure 6-51 shows a separate OSC bypass and LDO_OUT feeding CORE_VDD. Verify silicon revision, output isolation and actual core voltage before applying power. Do not externally force 1.5 V on LDO_OUT. Review bias of inactive DB lines per p. 9, panel timing and bypass capacitors.
- **board evidence** — Adafruit RA8875 U1. All 100 positions checked against Fig. 9-1. PS high and SIFS1:0 = 10 select four-wire SPI on 41&#x2013;44. Pins 5, 17, 38, 60 and 86 share a net named 1.5V, contrary to the 1.8 V nominal value in v1.9. DB0&#x2013;15 open.
- **dimensions** — MS-026 BED. 14 mm square body, 16 mm lead span on both axes, 1.40 mm nominal body thickness, 1.60 mm maximum installed. 0.20 mm nominal leads on 0.50 mm pitch.
- **land pattern** — Stock LQFP-100 has 1.6 &#x00D7; 0.3 mm pads on 15.35 mm row centres, 0.50 mm pitch. Original PCB uses 1.50 &#x00D7; 0.27 mm at 15.50 mm centres. Check toe and heel allowances.
- **marking** — Fig. 9-1 shows the fixed order string below the logo. Omit example 1020-N date and logo. Rotate clockwise for the KiCad pin-1 view.
- **model reference** — KiCad LQFP-100_14x14mm_P0.5mm. Nominal display shape with schematic mould details. Typography and placement illustrative.
- **orientation** — Turn Fig. 9-1 clockwise 90&#x00B0; to put pin 1 OSC_GNDP at upper left in KiCad. TEST0&#x2013;2 grounded. CORE_VDD is an input from LDO_OUT per pp. 12 and 92. OSC_VDD described as output on p. 12.
- **package reference** — RAiO RA8875 v1.9. Features p. 7, signal functions pp. 9&#x2013;12, power p. 92, ratings p. 171, pin assignment and marking p. 173, package and full order p. 174.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | RAiO |
| OOMP ID | `electronic_ic_controller_tft_lcd_lqfp_100_raio_ra8875l3n` |
| Type | IC |
| Package / style | lqfp 100 |
| Outline | 16.00 &#x00D7; 16.00 mm |
| Documented pins | 100 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core voltage | 1.8 V internal regulator |
| Interface | 8080 or 6800 parallel, 3-wire or 4-wire SPI, I&#x00B2;C |
| Operating temperature | &#x2212;30 to +85 &#x00B0;C |
| Supply voltage | 3.0 to 3.6 V |





## Engineering drawings


[![RAiO RA8875L3N TFT LCD controller with touch interface, LQFP-100 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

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
| Maximum Height | 1.6 mm |
| Overall Width Across Leads | 16.0 mm |
| Width | 16.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RA8875L3N` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OSC_GNDP | power_in |
| 2 | OSC_VDDP | power_in |
| 3 | XI | input |
| 4 | XO | output |
| 5 | OSC_VDD | power_out |
| 6 | OSC_GND | power_in |
| 7 | WAIT# | output |
| 8 | INT# | output |
| 9 | RST# | input |
| 10 | TEST0 | input |
| 11 | TEST1 | input |
| 12 | TEST2 | input |
| 13 | VDDP | power_in |
| 14 | PWM1 | output |
| 15 | PWM2 | output |
| 16 | GND | power_in |
| 17 | CORE_VDD | power_in |
| 18 | SFCL | output |
| 19 | SFDI | bidirectional |
| 20 | SFDO | bidirectional |
| 21 | SFCS0# | output |
| 22 | SFCS1# | output |
| 23 | IICA0 | input |
| 24 | IICA1 | input |
| 25 | PS | input |
| 26 | GND | power_in |
| 27 | SIFS1 | input |
| 28 | SIFS0 | input |
| 29 | KOUT3/GPO3 | open_collector |
| 30 | KOUT2/GPO2 | open_collector |
| 31 | KOUT1/GPO1 | open_collector |
| 32 | KOUT0/GPO0 | open_collector |
| 33 | KIN4/GPI4 | input |
| 34 | KIN3/GPI3 | input |
| 35 | KIN2/GPI2 | input |
| 36 | KIN1/GPI1 | input |
| 37 | KIN0/GPI0 | input |
| 38 | CORE_VDD | power_in |
| 39 | GND | power_in |
| 40 | VDDP | power_in |
| 41 | SCS# | input |
| 42 | SDO | bidirectional |
| 43 | SDI/SDA | bidirectional |
| 44 | SCL | input |
| 45 | GPIX | input |
| 46 | GPOX | output |
| 47 | HSYNC | output |
| 48 | VSYNC | output |
| 49 | PCLK | output |
| 50 | DE | output |
| 51 | PDAT0 | output |
| 52 | PDAT1 | output |
| 53 | PDAT2 | output |
| 54 | PDAT3 | output |
| 55 | PDAT4 | output |
| 56 | PDAT5 | output |
| 57 | PDAT6 | output |
| 58 | PDAT7 | output |
| 59 | PDAT8 | output |
| 60 | LDO_OUT | power_out |
| 61 | LDO_GND | power_in |
| 62 | VDDP | power_in |
| 63 | PDAT9 | output |
| 64 | PDAT10 | output |
| 65 | PDAT11 | output |
| 66 | PDAT12 | output |
| 67 | PDAT13 | output |
| 68 | PDAT14 | output |
| 69 | PDAT15 | output |
| 70 | ADC_GND | power_in |
| 71 | ADC_VREF | passive |
| 72 | XN | passive |
| 73 | YP | passive |
| 74 | YN | passive |
| 75 | XP | passive |
| 76 | ADC_VDD | power_in |
| 77 | RD#/EN | input |
| 78 | WR#/RW# | input |
| 79 | CS# | input |
| 80 | RS | input |
| 81 | C86 | input |
| 82 | DB0 | bidirectional |
| 83 | DB1 | bidirectional |
| 84 | DB2 | bidirectional |
| 85 | GND | power_in |
| 86 | CORE_VDD | power_in |
| 87 | VDDP | power_in |
| 88 | DB3 | bidirectional |
| 89 | DB4 | bidirectional |
| 90 | DB5 | bidirectional |
| 91 | DB6 | bidirectional |
| 92 | DB7 | bidirectional |
| 93 | DB8 | bidirectional |
| 94 | DB9 | bidirectional |
| 95 | DB10 | bidirectional |
| 96 | DB11 | bidirectional |
| 97 | DB12 | bidirectional |
| 98 | DB13 | bidirectional |
| 99 | DB14 | bidirectional |
| 100 | DB15 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.adafruit.com/ra8875-touch-display-driver-board/downloads)



RAiO RA8875 v1.9. Features p. 7, signal functions pp. 9&#x2013;12, power p. 92, ratings p. 171, pin assignment and marking p. 173, package and full order p. 174.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_controller_tft_lcd_lqfp_100_raio_ra8875l3n)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `controller` |
| 4 | `tft_lcd` |
| 5 | `lqfp_100` |
| 14 | `raio` |
| 15 | `ra8875l3n` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_controller_tft_lcd_lqfp_100_raio_ra8875l3n.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_controller_tft_lcd_lqfp_100_raio_ra8875l3n.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_controller_tft_lcd_lqfp_100_raio_ra8875l3n)



[Browse this category](../../navigation/electronic/ic/controller/tft_lcd/lqfp_100/raio/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).