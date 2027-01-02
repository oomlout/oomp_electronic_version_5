# Allegro MicroSystems A6282ELPTR-T 16-channel serial constant-current LED driver, LP TSSOP-24 exposed pad

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/led_16_channel/tssop_24_ep/allegro_microsystems/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9DBMLD`** or the three words **usual cigar gift**.






## Drawing and model handoff

- **assembly** — Do not release the original board until EP orientation is corrected. Check power-ground plane, separate REXT return, thermal vias, paste and output load limits. Use local 100 nF VDD decoupling, set current per p. 9.
- **board evidence** — Legacy SparkFun Serial Alphanumeric Display Driver U3 A6282-LP R90. 1 GND, 2 SDI, 3 CLK, 4 LE, OUT0&#x2013;15 drive M N D1 E G1 F H A1 J K A2 B G2 C L D2, 21 OE, 22 SDO, 23 REXT, 24 3.3V. Original converted lands 0.40 &#x00D7; 1.65 at 0.65 pitch. Original EP to GND is 3.00 &#x00D7; 4.32 with axes interchanged vs p. 12 and only 0.065 mm pad clearance. New CAD uses manufacturer layout.
- **dimensions** — LP 7.80 &#x00D7; 4.40 mm body, 6.40 mm lead span, 1.20 mm max height. 24 leads at 0.65 pitch. 4.32 &#x00D7; 3.00 mm exposed metal with long side parallel to 12-lead rows.
- **land pattern** — Use p. 12 PCB reference. 0.45 &#x00D7; 1.65 lands, 0.65 pitch, 6.10 row spacing. Centre copper 4.32 &#x00D7; 3.00, six 1.16 &#x00D7; 1.20 windows provide 64.4% paste as a starting point. Thermal vias by board design.
- **marking** — Vendor p. 12 specifies a terminal 1 mark area only. Display with pin 1 dot and no inferred text.
- **model reference** — LP TSSOP outline p. 12. Approximate height 1.15 mm within 1.20 maximum. Lead forming, mould radii, dot size and colours illustrative.
- **orientation** — Top view p. 12. Pin 1 GND lower left, 12 lower right, 13 upper right and 24 upper left. Unnumbered thermal pad is 25 here.
- **package reference** — Allegro 6282-DS Rev. 4. PDF pp. 1&#x2013;2 ratings and 4000-piece reel order, p. 4 LP pinout, pp. 9&#x2013;10 current and layout, p. 12 MO-153 ADT outline and PCB layout.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Allegro MicroSystems |
| OOMP ID | `electronic_ic_driver_led_16_channel_tssop_24_ep_allegro_microsystems_a6282elptr_t` |
| Type | IC |
| Package / style | tssop 24 ep |
| Outline | 7.8 &#x00D7; 6.4 mm |
| Documented pins | 25 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Channel current | Up to 50 mA per channel, thermally limited |
| Exposed pad | Not internally connected. Tie to power ground separately from REXT return. |
| Interface | Serial shift register, latch enable, active-low output enable |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Output voltage | Up to 12 V |
| Supply voltage | 3.0 to 5.5 V |





## Engineering drawings


[![Allegro MicroSystems A6282ELPTR-T 16-channel serial constant-current LED driver, LP TSSOP-24 exposed pad A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 4.4 mm |
| Exposed Pad Length | 4.32 mm |
| Exposed Pad Width | 3.0 mm |
| Height | 1.15 mm |
| Lead Pitch | 0.65 mm |
| Lead Thickness | 0.15 mm |
| Lead Width | 0.25 mm |
| Length | 7.8 mm |
| Maximum Height | 1.2 mm |
| Width | 6.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `A6282ELPTR-T` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | SDI | input |
| 3 | CLK | input |
| 4 | LE | input |
| 5 | OUT0 | output |
| 6 | OUT1 | output |
| 7 | OUT2 | output |
| 8 | OUT3 | output |
| 9 | OUT4 | output |
| 10 | OUT5 | output |
| 11 | OUT6 | output |
| 12 | OUT7 | output |
| 13 | OUT8 | output |
| 14 | OUT9 | output |
| 15 | OUT10 | output |
| 16 | OUT11 | output |
| 17 | OUT12 | output |
| 18 | OUT13 | output |
| 19 | OUT14 | output |
| 20 | OUT15 | output |
| 21 | nOE | input |
| 22 | SDO | output |
| 23 | REXT | passive |
| 24 | VDD | power_in |
| 25 | EP_GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/allegro-microsystems/A6282ELPTR-T/1785725)



Allegro 6282-DS Rev. 4. PDF pp. 1&#x2013;2 ratings and 4000-piece reel order, p. 4 LP pinout, pp. 9&#x2013;10 current and layout, p. 12 MO-153 ADT outline and PCB layout.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_led_16_channel_tssop_24_ep_allegro_microsystems_a6282elptr_t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `led_16_channel` |
| 5 | `tssop_24_ep` |
| 14 | `allegro_microsystems` |
| 15 | `a6282elptr_t` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_led_16_channel_tssop_24_ep_allegro_microsystems_a6282elptr_t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_led_16_channel_tssop_24_ep_allegro_microsystems_a6282elptr_t.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_led_16_channel_tssop_24_ep_allegro_microsystems_a6282elptr_t)



[Browse this category](../../navigation/electronic/ic/driver/led_16_channel/tssop_24_ep/allegro_microsystems/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).