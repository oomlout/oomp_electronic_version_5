# Macronix MX25L12833FZNI-10G 128 Mbit serial NOR flash

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/memory/serial_flash_128_megabit/wson_8/macronix/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6R043H`** or the three words **provide whisper velvet**.






## Drawing and model handoff

- **assembly** — Check mirrored orientation, routing clearance and paste before adopting EP. Leave EP floating or tie only to GND. Avoid traces and vias under EP per p. 88.
- **board evidence** — SparkFun Thing Plus RA6M5 U5 MR180 IC-21738. PN omits package suffix. EAGLE device description specifies MX25L12833FZNI-10G. Pins 1&#x2013;8 QCS active low, QIO1, QIO2, GND, QIO0, QSPCLK, QIO3, 3.3 V.
- **dimensions** — 6.00 &#x00B1;0.10 &#x00D7; 5.00 &#x00B1;0.10 &#x00D7; 0.70&#x2013;0.80 mm. EP 3.40 &#x00B1;0.05 &#x00D7; 4.00 &#x00B1;0.05. 1.27 pitch. Leads 0.60 &#x00B1;0.05 &#x00D7; 0.35&#x2013;0.48.
- **land pattern** — KiCad WSON 6 &#x00D7; 5 with 0.775 &#x00D7; 0.50 lands at X &#x00B1;2.6625 and EP 9. Source has 0.85 &#x00D7; 0.50 lands at X &#x00B1;2.775 without EP.
- **marking** — Laser index per p. 88 only. Distributor underside image is representative. Top legend and variable production markings unresolved.
- **model reference** — Custom display from p. 88 at midpoint height. Index size, edge radii, plating finish and chamfer illustrative.
- **orientation** — Top view with laser index at upper left by CS. Left row 1 through 4 down, right row 5 through 8 up. EP indexed corner beneath pin 1.
- **package reference** — Macronix ZN WSON-8 with exposed metal pad, PM2517 p. 88. Distinct from the larger Z2 package.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Macronix |
| OOMP ID | `electronic_ic_memory_serial_flash_128_megabit_wson_8_macronix_mx25l12833fzni_10g` |
| Type | IC |
| Package / style | wson 8 |
| Outline | 6.0 &#x00D7; 5.0 mm |
| Documented pins | 9 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Capacity | 128 Mbit (16 MiB) |
| Interface | SPI modes 0 and 3, dual and quad I/O, QPI |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Speed grade | 104 MHz (-10) |
| Supply voltage | 2.7&#x2013;3.6 V |





## Engineering drawings


[![Macronix MX25L12833FZNI-10G 128 Mbit serial NOR flash A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.4 mm |
| Exposed Pad Width | 4.0 mm |
| Height | 0.75 mm |
| Lead Length | 0.6 mm |
| Lead Width | 0.4 mm |
| Length | 6.0 mm |
| Maximum Height | 0.8 mm |
| Pitch | 1.27 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MX25L12833FZNI-10G` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{CS} | input |
| 2 | SO/SIO1 | bidirectional |
| 3 | ~{WP}/SIO2 | bidirectional |
| 4 | GND | power_in |
| 5 | SI/SIO0 | bidirectional |
| 6 | SCLK | input |
| 7 | ~{RESET}/SIO3 | bidirectional |
| 8 | VCC | power_in |
| 9 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/macronix/MX25L12833FZNI-10G/9808865)



Macronix PM2517 Rev 1.1 pp. 4, 6, 84&#x2013;85, 88. ZN identifies 6 &#x00D7; 5 mm WSON. The unnumbered metal pad under the device is represented by local pad 9.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_memory_serial_flash_128_megabit_wson_8_macronix_mx25l12833fzni_10g)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `memory` |
| 4 | `serial_flash_128_megabit` |
| 5 | `wson_8` |
| 14 | `macronix` |
| 15 | `mx25l12833fzni_10g` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_memory_serial_flash_128_megabit_wson_8_macronix_mx25l12833fzni_10g.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_memory_serial_flash_128_megabit_wson_8_macronix_mx25l12833fzni_10g.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_memory_serial_flash_128_megabit_wson_8_macronix_mx25l12833fzni_10g)



[Browse this category](../../navigation/electronic/ic/memory/serial_flash_128_megabit/wson_8/macronix/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).