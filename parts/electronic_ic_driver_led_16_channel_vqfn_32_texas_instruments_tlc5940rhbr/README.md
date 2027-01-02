# Texas Instruments TLC5940RHBR 16-channel constant-current PWM LED driver, VQFN-32

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/led_16_channel/vqfn_32/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4N70KX`** or the three words **jacket demand describe**.






## Drawing and model handoff

- **assembly** — Solder EP33 to ground copper with thermal vias. Size IREF resistor for allowable channel and total power, verify BLANK during start-up.
- **board evidence** — Rank 104. Both 5 V boards use DCPRG high, VCC 27, GND 30. Legacy pad 1 on lower left edge and thermal pad unassigned. Resolve heat sinking before reuse.
- **dimensions** — 5 &#x00D7; 5 mm, height 0.8 to 1 mm, pitch 0.50 mm, exposed pad 3.15 &#x00B1;0.10 mm.
- **land pattern** — KiCad VQFN-32, 3.15 mm square thermal land and 0.875 &#x00D7; 0.25 mm peripheral lands. Review stencil and thermal vias.
- **marking** — TI p. 28 RHB order and JLC C702079 photo 3. TLC above 5940 with index at upper left. Omit logo and trace codes.
- **model reference** — TI RHB midpoint dimensions, simplified exposed pad chamfer and pin dot.
- **orientation** — SCLK pin 1 at upper left on the KiCad land pattern. TI page 3 has pin 1 at lower left. Rotate the whole part a quarter turn to compare.
- **package reference** — RHB 32 lead VQFN with thermal pad 33.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_driver_led_16_channel_vqfn_32_texas_instruments_tlc5940rhbr` |
| Type | IC |
| Package / style | vqfn 32 |
| Outline | 5 &#x00D7; 5 mm |
| Documented pins | 33 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Control | 12-bit grayscale, 6-bit dot correction |
| Led supply | 17 V maximum |
| Output | 16 sinks, up to 60 mA below 3.6 V and 120 mA above 3.6 V, subject to dissipation |
| Supply voltage | 3 to 5.5 V |
| Temperature | -40 to 85 &#x00B0;C |





## Engineering drawings


[![Texas Instruments TLC5940RHBR 16-channel constant-current PWM LED driver, VQFN-32 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 3.15 mm |
| Height | 0.9 mm |
| Lead Pitch | 0.5 mm |
| Length | 5 mm |
| Width | 5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TLC5940RHBR` |
| JLCPCB | [`C702079`](https://jlcpcb.com/partdetail/C702079) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SCLK | input |
| 2 | SIN | input |
| 3 | VPRG | input |
| 4 | OUT0 | open_collector |
| 5 | OUT1 | open_collector |
| 6 | OUT2 | open_collector |
| 7 | OUT3 | open_collector |
| 8 | OUT4 | open_collector |
| 9 | OUT5 | open_collector |
| 10 | OUT6 | open_collector |
| 11 | OUT7 | open_collector |
| 12 | NC | no_connect |
| 13 | NC | no_connect |
| 14 | OUT8 | open_collector |
| 15 | OUT9 | open_collector |
| 16 | OUT10 | open_collector |
| 17 | OUT11 | open_collector |
| 18 | OUT12 | open_collector |
| 19 | OUT13 | open_collector |
| 20 | OUT14 | open_collector |
| 21 | OUT15 | open_collector |
| 22 | ~{XERR} | open_collector |
| 23 | SOUT | output |
| 24 | GSCLK | input |
| 25 | DCPRG | input |
| 26 | IREF | passive |
| 27 | VCC | power_in |
| 28 | NC | no_connect |
| 29 | NC | no_connect |
| 30 | GND | power_in |
| 31 | BLANK | input |
| 32 | XLAT | input |
| 33 | EP | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI SLVS515D. RHB pins pp. 3&#x2013;4, order and marking PDF p. 28, outline pp. 33&#x2013;34.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_led_16_channel_vqfn_32_texas_instruments_tlc5940rhbr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `led_16_channel` |
| 5 | `vqfn_32` |
| 14 | `texas_instruments` |
| 15 | `tlc5940rhbr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_led_16_channel_vqfn_32_texas_instruments_tlc5940rhbr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_led_16_channel_vqfn_32_texas_instruments_tlc5940rhbr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_led_16_channel_vqfn_32_texas_instruments_tlc5940rhbr)



[Browse this category](../../navigation/electronic/ic/driver/led_16_channel/vqfn_32/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).