# HopeRF RFM95W-915S2 915 MHz LoRa SPI radio module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/lora/915_mhz/hoperf/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4AGO8S`** or the three words **hospital resemble account**.






## Drawing and model handoff

- **assembly** — Check 3.3 V current headroom, reset, DIO and matched antenna. MISO is data out and MOSI data in on module, per descriptions despite inverted I/O column on p. 11.
- **board evidence** — Rank 160. Both B.Cu patterns match after reversing local Y. Original lands 3.0 &#x00D7; 1.0 at X &#x00B1;7.5 mm. SparkFun gateway hardware overview and SAMD21 Pro RF guide specify 915 MHz operation. Verify fitted order and region. The module order differs from the chip legend.
- **dimensions** — 16 mm square, 1 mm PCB, 1.8 mm nominal overall. Castellations R0.4 at 2 mm pitch.
- **land pattern** — KiCad HOPERF_RFM9xW_SMD. 2.95 &#x00D7; 1.27 mm lands at X &#x00B1;7.525 mm. Match pin 9 to the antenna feed.
- **marking** — Both SparkFun close-ups show H over RF96 on the IC, upside down with the antenna at lower right. This identifies a photographed chip marking only. Exclude production lines and crystal text. https://cdn.sparkfun.com/assets/learn_tutorials/8/1/0/Radio_and_LoRa_Jumpers.jpg and https://cdn.sparkfun.com/assets/learn_tutorials/8/2/6/15006-SparkFun_LoRa_Gateway_-_1-Channel__ESP32_bottom_rfm95.jpg
- **model reference** — Board dimensions from p. 120. Populated board illustration based on SparkFun photos, simplified QFN, crystal, passives and exposed gold castellations. No shield.
- **orientation** — GND 1 upper left and ANT 9 lower right in top view. Chip dot lower right.
- **package reference** — HopeRF sixteen castellated contacts. Figure on p. 120 shows the PCB and parts on top.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | HopeRF |
| OOMP ID | `electronic_module_lora_915_mhz_hoperf_rfm95w_915s2` |
| Type | Module |
| Package / style | lora |
| Outline | 16 &#x00D7; 16 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Frequency | 915 MHz |
| Interface | SPI and DIO |
| Supply voltage | 1.8&#x2013;3.7 V, see &#x00A7;5.4.3 for +20 dBm limits |
| Temperature | -20 to +70 &#x00B0;C |





## Engineering drawings


[![HopeRF RFM95W-915S2 915 MHz LoRa SPI radio module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.8 mm |
| Length | 16 mm |
| Terminal Pitch | 2 mm |
| Width | 16 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RFM95W-915S2` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | MISO | output |
| 3 | MOSI | input |
| 4 | SCK | input |
| 5 | NSS | input |
| 6 | RESET | bidirectional |
| 7 | DIO5 | bidirectional |
| 8 | GND | power_in |
| 9 | ANT | bidirectional |
| 10 | GND | power_in |
| 11 | DIO3 | bidirectional |
| 12 | DIO4 | bidirectional |
| 13 | 3.3V | power_in |
| 14 | DIO0 | bidirectional |
| 15 | DIO1 | bidirectional |
| 16 | DIO2 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/sparkfun-lora-gateway-1-channel-hookup-guide/resources-and-going-further)



HopeRF RFM95/96/97/98(W) V1.0 preliminary. Pin arrangement pp. 10&#x2013;11, limits p. 12, dimensions p. 120 and RFM95W-915S2 order p. 121.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_lora_915_mhz_hoperf_rfm95w_915s2)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `lora` |
| 4 | `915_mhz` |
| 14 | `hoperf` |
| 15 | `rfm95w_915s2` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_lora_915_mhz_hoperf_rfm95w_915s2.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_lora_915_mhz_hoperf_rfm95w_915s2.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_lora_915_mhz_hoperf_rfm95w_915s2)



[Browse this category](../../navigation/electronic/module/lora/915_mhz/hoperf/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).