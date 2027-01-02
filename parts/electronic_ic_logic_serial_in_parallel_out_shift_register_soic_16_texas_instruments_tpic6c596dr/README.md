# Texas Instruments TPIC6C596DR power logic 8-bit shift register, SOIC-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/logic/serial_in_parallel_out_shift_register/soic_16/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1C00LE`** or the three words **captain gaze doll**.






## Drawing and model handoff

- **assembly** — Check drain dissipation and inductive transients. At 5 V supply logic high minimum 4.25 V. Use compatible logic levels.
- **board evidence** — SparkFun Large Digit Driver U1 IC-12522 SO016 rotates to match. 1 and 7 5V, 2 SER_IN, 3&#x2013;6 and 11&#x2013;14 drains 0&#x2013;7, 8 and 16 GND, 9 SER_OUT, 10 LATCH, 15 CLOCK. Reel unspecified.
- **dimensions** — 3.8&#x2013;4.0 x 9.8&#x2013;10.0 body, span 5.8&#x2013;6.2, 1.75 maximum height.
- **land pattern** — KiCad 1.95 x 0.60 at 4.95 row spacing vs board 1.20 x 0.60 at 5.60. Both 1.27 pitch. Review toe and heel.
- **marking** — P. 21 DR row TPIC6C596. Omit variable codes.
- **model reference** — KiCad narrow SOIC-16, illustrative lead form and index.
- **orientation** — P. 27 pin 1 lower left on long edge. Rotate to pin 1 upper left. Text placement illustrative.
- **package reference** — D SOIC narrow 16, 4040047-6/M.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_logic_serial_in_parallel_out_shift_register_soic_16_texas_instruments_tpic6c596dr` |
| Type | IC |
| Package / style | soic 16 |
| Outline | 6.0 &#x00D7; 9.9 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Case temperature | -40 to +125 C |
| Drain current | 100 mA continuous per drain at 25 C case, subject to thermal limits |
| Input high | 0.85 VCC minimum |
| Supply | 4.5&#x2013;5.5 V |





## Engineering drawings


[![Texas Instruments TPIC6C596DR power logic 8-bit shift register, SOIC-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 3.9 mm |
| Height | 1.75 mm |
| Lead Pitch | 1.27 mm |
| Length | 6.0 mm |
| Width | 9.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TPIC6C596DR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VCC | power_in |
| 2 | SER_IN | input |
| 3 | DRAIN0 | open_collector |
| 4 | DRAIN1 | open_collector |
| 5 | DRAIN2 | open_collector |
| 6 | DRAIN3 | open_collector |
| 7 | ~{CLR} | input |
| 8 | ~{G} | input |
| 9 | SER_OUT | output |
| 10 | RCK | input |
| 11 | DRAIN4 | open_collector |
| 12 | DRAIN5 | open_collector |
| 13 | DRAIN6 | open_collector |
| 14 | DRAIN7 | open_collector |
| 15 | SRCK | input |
| 16 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/TPIC6C596)



TI SLIS093D pp. 1, 3&#x2013;4, 21 and 27. D package, NiPdAu large reel 2500, addendum 10 Nov 2025.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_logic_serial_in_parallel_out_shift_register_soic_16_texas_instruments_tpic6c596dr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `logic` |
| 4 | `serial_in_parallel_out_shift_register` |
| 5 | `soic_16` |
| 14 | `texas_instruments` |
| 15 | `tpic6c596dr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_logic_serial_in_parallel_out_shift_register_soic_16_texas_instruments_tpic6c596dr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_logic_serial_in_parallel_out_shift_register_soic_16_texas_instruments_tpic6c596dr.kicad_mod) |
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
| **Soic-16 3.9x9.9mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-16_3.9x9.9mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_logic_serial_in_parallel_out_shift_register_soic_16_texas_instruments_tpic6c596dr)



[Browse this category](../../navigation/electronic/ic/logic/serial_in_parallel_out_shift_register/soic_16/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).