# Winbond W25Q32JVZPIQ 32 Mbit SPI NOR flash, 6 &#x00D7; 5 mm WSON-8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/memory/serial_flash_32_megabit/wson_8/winbond/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3WPS2F`** or the three words **goddess hire possible**.






## Drawing and model handoff

- **assembly** — Review IQ fixed QE against firmware and pin states despite board net names. Verify timing, bypassing and exposed pad stencil.
- **board evidence** — nRF9160 Thing Plus U6. FLASH_CS/SO/WP/SI/SCK/HOLD to U1 pads 4/86/15/16/19/18 respectively. GND 4, +3V3 8 and floating 9 per ZP note.
- **dimensions** — 6 &#x00D7; 5 body &#x00B1;0.10, height 0.70&#x2013;0.80, pitch 1.27, EP 3.40 &#x00D7; 4.30 nominal.
- **land pattern** — KiCad 0.75 &#x00D7; 0.50 at X &#x00B1;2.70, pitch 1.27. Source 0.8604 &#x00D7; 0.4026 at &#x00B1;2.8178. Pad 9 source 3.4544 &#x00D7; 4.3434 vs 3.4 &#x00D7; 4.3.
- **marking** — Winbond p. 77 (PDF 78) and C571260. Lowercase winbond over 25Q32JVIQ. Omit trace lines and approximate wordmark with text.
- **model reference** — Official WSON-8 as for W25Q128JVPIM. Actual model spans 6 &#x00D7; 4.98 at nominal height. Dot and print positions approximate.
- **orientation** — Dot upper left at CS. Left edge pins 1&#x2013;4. IO0 pin 5, IO1 pin 2. VCC 8 and GND 4.
- **package reference** — ZP WSON-8 section 10.4. Do not infer ZP from marking alone as ZE uses the same print.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Winbond |
| OOMP ID | `electronic_ic_memory_serial_flash_32_megabit_wson_8_winbond_w25q32jvzpiq` |
| Type | IC |
| Package / style | wson 8 |
| Outline | 4.98 &#x00D7; 6.0 mm |
| Documented pins | 9 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Density | 32 Mbit, 4 MiB |
| Exposed pad | Internally unconnected. Float or connect to GND. Avoid exposed vias beneath. |
| Interface | Standard, dual and quad SPI. 256-byte pages, 4 KiB sectors. |
| Quad enable | IQ fixed QE=1 per rev G. Treat pads 3 and 7 as IO2 and IO3. Generic symbol aliases do not guarantee WP or HOLD. |
| Supply | 2.7 to 3.6 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Winbond W25Q32JVZPIQ 32 Mbit SPI NOR flash, 6 &#x00D7; 5 mm WSON-8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 4.3 mm |
| Exposed Pad Width | 3.4 mm |
| Height | 0.75 mm |
| Lead Pitch | 1.27 mm |
| Length | 4.98 mm |
| Maximum Height | 0.8 mm |
| Nominal Length | 5.0 mm |
| Width | 6.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `W25Q32JVZPIQ` |
| JLCPCB | [`C571260`](https://jlcpcb.com/partdetail/C571260) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{CS} | input |
| 2 | DO/IO_{1} | bidirectional |
| 3 | ~{WP}/IO_{2} | bidirectional |
| 4 | GND | power_in |
| 5 | DI/IO_{0} | bidirectional |
| 6 | CLK | input |
| 7 | ~{HOLD}/~{RESET}/IO_{3} | bidirectional |
| 8 | VCC | power_in |
| 9 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Winbond W25Q32JV rev G PDF pp. 6, 70, 77&#x2013;78. Ordering table and LCSC C571260 image agree on 25Q32JVIQ. ZP denotes the smaller WSON.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_memory_serial_flash_32_megabit_wson_8_winbond_w25q32jvzpiq)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `memory` |
| 4 | `serial_flash_32_megabit` |
| 5 | `wson_8` |
| 14 | `winbond` |
| 15 | `w25q32jvzpiq` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_memory_serial_flash_32_megabit_wson_8_winbond_w25q32jvzpiq.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_memory_serial_flash_32_megabit_wson_8_winbond_w25q32jvzpiq.kicad_mod) |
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
| **Wson-8-1ep 6x5mm p1.27mm ep3.4x4.3mm** | — | [STEP](data/kicad_models/Package_SON.3dshapes/WSON-8-1EP_6x5mm_P1.27mm_EP3.4x4.3mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_memory_serial_flash_32_megabit_wson_8_winbond_w25q32jvzpiq)



[Browse this category](../../navigation/electronic/ic/memory/serial_flash_32_megabit/wson_8/winbond/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).