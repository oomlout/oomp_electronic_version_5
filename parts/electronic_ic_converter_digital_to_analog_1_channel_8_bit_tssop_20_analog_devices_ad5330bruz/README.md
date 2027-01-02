# Analog Devices AD5330BRUZ single 8-bit parallel DAC, TSSOP-20

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/converter/digital_to_analog_1_channel_8_bit/tssop_20/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1V33AO`** or the three words **cool basket penalty**.






## Drawing and model handoff

- **assembly** — Check alignment and toe margin before board reuse. Decouple 10 &#x00B5;F and 0.1 &#x00B5;F. With VREF at VDD use unity gain for full usable span and verify BUF configuration.
- **board evidence** — SparkFun breakout U1. Pin 2 open, 3 and 12 VCC, 4 VOUT, 5 ground. Control pins 1 and 6&#x2013;11 and data DB0&#x2013;7 on 13&#x2013;20 match Table 5. Board lands 1.00 &#x00D7; 0.40 mostly on 5.842 centres at pitch 0.6604. Centring leaves 0.0468 mm end offset per side.
- **dimensions** — Fig. 48. 6.40&#x2013;6.60 &#x00D7; 4.30&#x2013;4.50 body, 6.40 span, 1.20 high maximum, pitch 0.65.
- **land pattern** — KiCad 1.475 &#x00D7; 0.40 pads on 5.725 row centres. Use nominal 0.65 pitch.
- **marking** — C207670 photo.jpg shows AD5330 over BRUZ read with pin-one dot lower left. Omit logo and production line.
- **model reference** — KiCad TSSOP-20 MO-153 AC with 6.40 span, 6.50 length and 1.20 maximum display height.
- **orientation** — Fig. 4 top. BUF upper left, NC 2, DB7 opposite BUF, LDAC lower left.
- **package reference** — ADI AD5330BRUZ RU-20 per p. 25. Select lead-free base order, historical packing unspecified.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_converter_digital_to_analog_1_channel_8_bit_tssop_20_analog_devices_ad5330bruz` |
| Type | IC |
| Package / style | tssop 20 |
| Outline | 6.5 &#x00D7; 4.4 mm |
| Documented pins | 20 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | 8-bit parallel data, active-low CS, WR, CLR, LDAC and PD |
| Output | One buffered voltage output, selectable gain of one or two |
| Supply voltage | 2.5 to 5.5 V |
| Temperature | &#x2212;40 to 105 &#x00B0;C |





## Engineering drawings


[![Analog Devices AD5330BRUZ single 8-bit parallel DAC, TSSOP-20 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.2 mm |
| Lead Pitch | 0.65 mm |
| Length | 6.5 mm |
| Maximum Height | 1.2 mm |
| Overall Width Across Leads | 6.4 mm |
| Width | 4.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AD5330BRUZ` |
| JLCPCB | [`C207670`](https://jlcpcb.com/partdetail/C207670) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | BUF | input |
| 2 | NC | no_connect |
| 3 | VREF | input |
| 4 | VOUT | output |
| 5 | GND | power_in |
| 6 | ~{CS} | input |
| 7 | ~{WR} | input |
| 8 | GAIN | input |
| 9 | ~{CLR} | input |
| 10 | ~{LDAC} | input |
| 11 | ~{PD} | input |
| 12 | VDD | power_in |
| 13 | DB0 | input |
| 14 | DB1 | input |
| 15 | DB2 | input |
| 16 | DB3 | input |
| 17 | DB4 | input |
| 18 | DB5 | input |
| 19 | DB6 | input |
| 20 | DB7 | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ADI AD5330/AD5331/AD5340/AD5341 Rev. A pp. 7, 17, 24&#x2013;25. C207670 front photo in queue/301_600/evidence/593/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_converter_digital_to_analog_1_channel_8_bit_tssop_20_analog_devices_ad5330bruz)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `converter` |
| 4 | `digital_to_analog_1_channel_8_bit` |
| 5 | `tssop_20` |
| 14 | `analog_devices` |
| 15 | `ad5330bruz` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout and scale reference** | <img src="data/display_render/pinout_preview.webp" alt="Pinout and scale reference" width="160"> | [BLEND](data/display_render/pinout.blend) · [PNG](data/display_render/pinout.png) · [Preview](data/display_render/pinout_preview.webp) |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_converter_digital_to_analog_1_channel_8_bit_tssop_20_analog_devices_ad5330bruz.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_converter_digital_to_analog_1_channel_8_bit_tssop_20_analog_devices_ad5330bruz.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Pinout sources and scene settings** | — | [JSON](data/display_render/pinout_manifest.json) |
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
| **Tssop-20 4.4x6.5mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/TSSOP-20_4.4x6.5mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_converter_digital_to_analog_1_channel_8_bit_tssop_20_analog_devices_ad5330bruz)



[Browse this category](../../navigation/electronic/ic/converter/digital_to_analog_1_channel_8_bit/tssop_20/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).