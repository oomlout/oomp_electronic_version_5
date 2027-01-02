# WCH CH32V203G6U6 RISC-V microcontroller, 32 KB zero-wait flash

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/risc_v_32_bit/qfn_28_ep_4x4/wch/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2ZYKXZ`** or the three words **error teach garlic**.






## Drawing and model handoff

- **assembly** — Check EP, ROT=270 assembly transform, BOOT0 pull-down, oscillator configuration and shared PA10/11 state for USB.
- **board evidence** — Rank 942 Adafruit QT Py IC2. D&#x2212; 19, D+ 20, SWD 21/22, SCL/SDA 27/28, VDD and VDDA 3V3, ground 16/29. 2&#x2013;3 unused.
- **dimensions** — Fig 5-3 4 &#x00B1;0.1 square. EP 2.7 &#x00B1;0.2. Lands on device 0.2 &#x00D7; 0.35. Show 0.75 height option, also drawn 0.55.
- **land pattern** — KiCad 0.825 &#x00D7; 0.20 on centres &#x00B1;1.9625, EP 2.7. Original 0.60 &#x00D7; 0.18 on &#x00B1;2, EP 2.3. Review stencil and solder volume.
- **marking** — CH32V203 over G6U6 as seen in C5142280, dot lower left in reading view. Omit lot and WCH logo.
- **model reference** — Drawing construction because installed KiCad 28-pin 4 mm STEP has a different EP. Approximate end radii and dot.
- **orientation** — Numbered counterclockwise from upper left on KiCad pattern. Rotate WCH mechanical top view clockwise to match KiCad.
- **package reference** — G6U6 QFN28. Ground pad 0 in diagram maps to KiCad 29 and THERMAL.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | WCH |
| OOMP ID | `electronic_ic_microcontroller_risc_v_32_bit_qfn_28_ep_4x4_wch_ch32v203g6u6` |
| Type | IC |
| Package / style | qfn 28 ep 4x4 |
| Outline | 4 &#x00D7; 4 mm |
| Documented pins | 29 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core | QingKe V4B RISC-V up to 144 MHz |
| Memory | 32 KB zero-wait flash and 10 KB SRAM |
| Supply | 3.3 V nominal |
| Temperature | &#x2212;40 to +85 &#x00B0;C |
| Usb | USB FS device. PA10 and PA11 share physical pin 19. Avoid conflicting output enables. |





## Engineering drawings


[![WCH CH32V203G6U6 RISC-V microcontroller, 32 KB zero-wait flash A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.7 mm |
| Exposed Pad Width | 2.7 mm |
| Height | 0.75 mm |
| Lead Pitch | 0.4 mm |
| Length | 4 mm |
| Width | 4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CH32V203G6U6` |
| JLCPCB | [`C5142280`](https://jlcpcb.com/partdetail/C5142280) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | BOOT0/PB8 | bidirectional |
| 2 | OSC_IN/PD0 | bidirectional |
| 3 | OSC_OUT/PD1 | bidirectional |
| 4 | ~{RST} | input |
| 5 | VDDA | power_in |
| 6 | PA0 | bidirectional |
| 7 | PA1 | bidirectional |
| 8 | PA2 | bidirectional |
| 9 | PA3 | bidirectional |
| 10 | PA4 | bidirectional |
| 11 | PA5 | bidirectional |
| 12 | PA6 | bidirectional |
| 13 | PA7 | bidirectional |
| 14 | PB0 | bidirectional |
| 15 | PB1 | bidirectional |
| 16 | VSS | power_in |
| 17 | VDD | power_in |
| 18 | PA9 | bidirectional |
| 19 | PA10/PA11/USB_DM | bidirectional |
| 20 | PA12/USB_DP | bidirectional |
| 21 | PA13/SWDIO | bidirectional |
| 22 | PA14/SWCLK | bidirectional |
| 23 | PA15 | bidirectional |
| 24 | PB3 | bidirectional |
| 25 | PB4 | bidirectional |
| 26 | PB5 | bidirectional |
| 27 | PB6 | bidirectional |
| 28 | PB7 | bidirectional |
| 29 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



WCH CH32V203 v2.8 PDF pp. 7, 22, 28&#x2013;30, 35, 58, 60. LCSC C5142280.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_risc_v_32_bit_qfn_28_ep_4x4_wch_ch32v203g6u6)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `risc_v_32_bit` |
| 5 | `qfn_28_ep_4x4` |
| 14 | `wch` |
| 15 | `ch32v203g6u6` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_risc_v_32_bit_qfn_28_ep_4x4_wch_ch32v203g6u6.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_risc_v_32_bit_qfn_28_ep_4x4_wch_ch32v203g6u6.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_risc_v_32_bit_qfn_28_ep_4x4_wch_ch32v203g6u6)



[Browse this category](../../navigation/electronic/ic/microcontroller/risc_v_32_bit/qfn_28_ep_4x4/wch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).