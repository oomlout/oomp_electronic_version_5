# Microchip PIC24FJ256GB206-I/PT 16-bit USB OTG microcontroller, 256 KB, TQFP-64

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/16_bit_pic24_256_kb_flash/tqfp_64/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2EZWVP`** or the three words **digital kidney tide**.






## Drawing and model handoff

- **assembly** — Review land size, AVDD filter, VCAP capacitor ESR, ENVREG, USB VBUS sense and oscillator configuration on BOOT/HOST. Verify industrial grade and assembly before assigning.
- **board evidence** — SparkFun IOIO OTG U1 IC-11312. All 64 port or dedicated names agree. Ignore inherited graphics aliases like GD12 and VSYNC. Use DS39975A multiplexing. AVDD via L1 on N$9, C7 10 uF on VCAP N$5, ENVREG high. Pins 33&#x2013;37 USBID, VBUS, 3.3V, D-, D+. BOOT and HOST on RC12/RC15. Grade unspecified.
- **dimensions** — 10 &#x00D7; 10 &#x00D7; 1 mm nominal mould. 0.50 pitch. 12 mm span and 1.10 height from KiCad display model. C04-085B p. 364. Overall height &#x2264;1.20, mould thickness 0.95&#x2013;1.05, foot 0.45&#x2013;0.75 long by 0.17&#x2013;0.27 wide.
- **land pattern** — Original 0.22 &#x00D7; 1.00 at 5.75 radius vs KiCad 0.30 &#x00D7; 1.475 at 5.6625. Pitch and order agree after quarter turn. Check paste and toe clearance.
- **marking** — DS39975A p. 363 exact example. Three fixed lines PIC24FJ256 / GB206-I/ / PT. Omit logo, finish and variable YYWWNNN. Typeface and spacing illustrative.
- **model reference** — KiCad TQFP-64, 0.50 pitch. Index face at (-4.129, +4.129) mm. Render three fixed lines only.
- **orientation** — Pin 1 RE5 upper left on electrical view and KiCad STEP. Text rotated 270 degrees CCW to put index at lower left when read as in section 30.1.
- **package reference** — PT 64-pin TQFP, no EP. See pp. 363&#x2013;364. Exclude 9 mm MR QFN and 100-pin GB210.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_16_bit_pic24_256_kb_flash_tqfp_64_microchip_pic24fj256gb206_i_pt` |
| Type | IC |
| Package / style | tqfp 64 |
| Outline | 12.0 &#x00D7; 12.0 mm |
| Documented pins | 64 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core | PIC24F, 16 MIPS at 32 MHz |
| Flash kb | 256 |
| Sram kb | 96 |
| Supply | 2.2 to 3.6 V, check USB operating limits separately |
| Temperature | Industrial, -40 to +85 &#x00B0;C |
| Usb | USB 2.0 OTG, full speed |





## Engineering drawings


[![Microchip PIC24FJ256GB206-I/PT 16-bit USB OTG microcontroller, 256 KB, TQFP-64 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 1.0 mm |
| Body Length | 10.0 mm |
| Body Width | 10.0 mm |
| Height | 1.1 mm |
| Lead Pitch | 0.5 mm |
| Length | 12.0 mm |
| Width | 12.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PIC24FJ256GB206-I/PT` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RE5 | bidirectional |
| 2 | RE6 | bidirectional |
| 3 | RE7 | bidirectional |
| 4 | RG6 | bidirectional |
| 5 | RG7 | bidirectional |
| 6 | RG8 | bidirectional |
| 7 | ~{MCLR} | input |
| 8 | RG9 | bidirectional |
| 9 | VSS | power_in |
| 10 | VDD | power_in |
| 11 | RB5/PGEC3 | bidirectional |
| 12 | RB4/PGED3 | bidirectional |
| 13 | RB3 | bidirectional |
| 14 | RB2 | bidirectional |
| 15 | RB1/PGEC1 | bidirectional |
| 16 | RB0/PGED1 | bidirectional |
| 17 | RB6/PGEC2 | bidirectional |
| 18 | RB7/PGED2 | bidirectional |
| 19 | AVDD | power_in |
| 20 | AVSS | power_in |
| 21 | RB8 | bidirectional |
| 22 | RB9 | bidirectional |
| 23 | RB10 | bidirectional |
| 24 | RB11 | bidirectional |
| 25 | VSS | power_in |
| 26 | VDD | power_in |
| 27 | RB12 | bidirectional |
| 28 | RB13 | bidirectional |
| 29 | RB14 | bidirectional |
| 30 | RB15 | bidirectional |
| 31 | RF4/SDA2 | bidirectional |
| 32 | RF5/SCL2 | bidirectional |
| 33 | RF3/USBID | bidirectional |
| 34 | RF7/VBUS | bidirectional |
| 35 | VUSB | power_in |
| 36 | RG3/D- | bidirectional |
| 37 | RG2/D+ | bidirectional |
| 38 | VDD | power_in |
| 39 | RC12/OSCI | bidirectional |
| 40 | RC15/OSCO | bidirectional |
| 41 | VSS | power_in |
| 42 | RD8 | bidirectional |
| 43 | RD9/SDA1 | bidirectional |
| 44 | RD10/SCL1 | bidirectional |
| 45 | RD11 | bidirectional |
| 46 | RD0 | bidirectional |
| 47 | RC13/SOSCI | bidirectional |
| 48 | RC14/SOSCO | bidirectional |
| 49 | RD1 | bidirectional |
| 50 | RD2 | bidirectional |
| 51 | RD3 | bidirectional |
| 52 | RD4 | bidirectional |
| 53 | RD5 | bidirectional |
| 54 | RD6 | bidirectional |
| 55 | RD7 | bidirectional |
| 56 | VCAP | passive |
| 57 | ENVREG | input |
| 58 | RF0 | bidirectional |
| 59 | RF1 | bidirectional |
| 60 | RE0 | bidirectional |
| 61 | RE1 | bidirectional |
| 62 | RE2 | bidirectional |
| 63 | RE3 | bidirectional |
| 64 | RE4 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/PIC24FJ256GB206)



Microchip DS39975A pp. 3&#x2013;5, 363&#x2013;364. PT package marking and drawing C04-085B confirmed on local PDF.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_16_bit_pic24_256_kb_flash_tqfp_64_microchip_pic24fj256gb206_i_pt)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `16_bit_pic24_256_kb_flash` |
| 5 | `tqfp_64` |
| 14 | `microchip` |
| 15 | `pic24fj256gb206_i_pt` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_16_bit_pic24_256_kb_flash_tqfp_64_microchip_pic24fj256gb206_i_pt.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_16_bit_pic24_256_kb_flash_tqfp_64_microchip_pic24fj256gb206_i_pt.kicad_mod) |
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
| **Tqfp-64 10x10mm p0.5mm** | — | [STEP](data/kicad_models/Package_QFP.3dshapes/TQFP-64_10x10mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_16_bit_pic24_256_kb_flash_tqfp_64_microchip_pic24fj256gb206_i_pt)



[Browse this category](../../navigation/electronic/ic/microcontroller/16_bit_pic24_256_kb_flash/tqfp_64/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).