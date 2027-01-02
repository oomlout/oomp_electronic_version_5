# Texas Instruments PCF8574RGYR 8-bit I2C I/O expander VQFN-20

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/io_expander_8_bit/vqfn_20/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2BEQ1S`** or the three words **derive apart enjoy**.






## Drawing and model handoff

- **assembly** — Check EP connection and dimensions with TI before production. Pin 15 is mandatory GND. Leave NC open. Set address inputs. Provide pull-ups on I2C and interrupt.
- **board evidence** — Adafruit PCF8574-QT IC1 matches INT, SCL, SDA, VCC, A0&#x2013;2, P0&#x2013;7, GND and four NC. Board grounds paddle numbered 21 by KiCad. Fig. 4-2 only assigns pins 1&#x2013;20. Reel selected.
- **dimensions** — 3.5 &#x00D7; 4.5, 0.5 pitch and 1 maximum height. Nominal 0.92 from KiCad model.
- **land pattern** — KiCad 0.60 &#x00D7; 0.24, centres &#x00B1;1.65 and &#x00B1;2.15 vs board 0.85 &#x00D7; 0.28, &#x00B1;1.725 and &#x00B1;2.225. KiCad EP 2.05 &#x00D7; 3.05 with four 0.92 &#x00D7; 1.33 paste openings vs board 2.0 &#x00D7; 3.05 with four manual 0.6 &#x00D7; 1.0 windows. RGY detail unavailable in TI sheet. Pages 32&#x2013;34 are RGT.
- **marking** — TI p. 24 confirms PF574. Trace fields and logo omitted.
- **model reference** — Material-separated RGY geometry following KiCad STEP and TI generic package view. Index, lead detail and 2.05 &#x00D7; 3.05 paddle representative.
- **orientation** — One at upper left on short top edge, two down left edge and twenty at upper right. Read direction illustrative.
- **package reference** — RGY VQFN 20, NiPdAu reel of 3000. Exclude PCF8574A address variant and 16-pin RGT.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_interface_io_expander_8_bit_vqfn_20_texas_instruments_pcf8574rgyr` |
| Type | IC |
| Package / style | vqfn 20 |
| Outline | 3.5 &#x00D7; 4.5 mm |
| Documented pins | 21 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | 100 kHz I2C |
| Interrupt | Active low open drain |
| Ports | 8 quasi-bidirectional lines |
| Supply | 2.5&#x2013;6 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Texas Instruments PCF8574RGYR 8-bit I2C I/O expander VQFN-20 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.92 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.5 mm |
| Maximum Height | 1.0 mm |
| Width | 4.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PCF8574RGYR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{INT} | open_collector |
| 2 | SCL | input |
| 3 | NC | no_connect |
| 4 | SDA | bidirectional |
| 5 | VCC | power_in |
| 6 | A0 | input |
| 7 | A1 | input |
| 8 | NC | no_connect |
| 9 | A2 | input |
| 10 | P0 | bidirectional |
| 11 | P1 | bidirectional |
| 12 | P2 | bidirectional |
| 13 | NC | no_connect |
| 14 | P3 | bidirectional |
| 15 | GND | power_in |
| 16 | P4 | bidirectional |
| 17 | P5 | bidirectional |
| 18 | NC | no_connect |
| 19 | P6 | bidirectional |
| 20 | P7 | bidirectional |
| 21 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/PCF8574/part-details/PCF8574RGYR)



TI PCF8574 pp. 1, 3&#x2013;6, 24, 30. Fig. 4-2 RGY. KiCad Texas RGY R-PVQFN-N20 geometry proxy.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_io_expander_8_bit_vqfn_20_texas_instruments_pcf8574rgyr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `io_expander_8_bit` |
| 5 | `vqfn_20` |
| 14 | `texas_instruments` |
| 15 | `pcf8574rgyr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_io_expander_8_bit_vqfn_20_texas_instruments_pcf8574rgyr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_io_expander_8_bit_vqfn_20_texas_instruments_pcf8574rgyr.kicad_mod) |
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
| **Texas rgy r-pvqfn-n20 ep2.05x3.05mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/Texas_RGY_R-PVQFN-N20_EP2.05x3.05mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_io_expander_8_bit_vqfn_20_texas_instruments_pcf8574rgyr)



[Browse this category](../../navigation/electronic/ic/interface/io_expander_8_bit/vqfn_20/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).