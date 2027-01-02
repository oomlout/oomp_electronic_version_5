# WiseChip UG-6032CSWBGA1 flexible 1.8 inch 160 &#x00D7; 32 white OLED with 13-way flex

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/oled/1_8_inch/160_x_32_pixel/white/13_pin/wisechip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2A3F8N`** or the three words **denial modify appear**.






## Drawing and model handoff

- **assembly** — Respect 6.84 driver no-bend zone. Use at least 40 mm bend radius for panel. Confirm contact face, latch, tail orientation and module power sequencing before fitting. Never infer socket order from display ID.
- **board evidence** — SparkFun Flexible Grayscale OLED DS1 MR0 LCD-13910 with CONN-13933. 1 and 13 to 12 V, 2/3/8/9 grounded, 4&#x2013;7 CS, RES, SCLK and SDIN via TXB0104, 10 at 3.3 V, 11 open, 12 bypassed by C7 2.2 &#x00B5;F to ground. All agree with &#x00A7;1.5.
- **dimensions** — Panel 55.30 &#x00D7; 14.94 &#x00D7; 0.30, overall flat length 113.30. Active area 45.096 &#x00D7; 9.00. Tail end 4.20 &#x00B1;0.05 wide and 0.20 &#x00B1;0.03 thick. Contact centres span 3.60 &#x00B1;0.05.
- **land pattern** — Symbol only. Separate Panasonic Y3B connector on back of PCB. Board uses 13 staggered 0.23 &#x00D7; 1.0 lands with 0.30 effective pitch and 0.60 per row. These are not panel solder lands.
- **marking** — No fixed front legend visible. Hello World and clock in SparkFun photo are live pixel data. Leave inactive, omit film tab and variable codes.
- **model reference** — Illustrative inactive white OLED, reflective border, driver strip and stepped amber flex laid flat. Conductor widths, contact lengths and individual layer stack approximated. Socket excluded.
- **orientation** — Front view with tail to right offset below centre. Contacts face viewer per side detail. Pin 1 and 13 both VCC, distinguish 2 VLSS from 12 VCOMH. Verify which end is pin 1 against actual socket and flex before insertion.
- **package reference** — WiseChip UG-6032CSWBGA1. Rev B mechanical drawing &#x00A7;1.4, pin table &#x00A7;1.5. Use nominal active area diagonal 1.8 inch. SparkFun markets the assembly as 1.81 inch.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | WiseChip Semiconductor |
| OOMP ID | `electronic_display_oled_1_8_inch_160_x_32_pixel_white_13_pin_wisechip_ug_6032cswbga1` |
| Type | Display |
| Package / style | oled |
| Outline | 113.3 &#x00D7; 14.94 mm |
| Documented pins | 13 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Brightness typ cd m2 | 600 |
| Controller | SSD1320 |
| Duty | 1/32 |
| Interface | 3-wire serial, MSB first with data/command bit |
| Logic vdd | 1.65 to 3.5 V, typical 2.8 V |
| Operating temperature | &#x2212;40 to +60 &#x00B0;C |
| Panel vcc | 11.5 to 12.5 V, typical 12 V |





## Engineering drawings


[![WiseChip UG-6032CSWBGA1 flexible 1.8 inch 160 &#x00D7; 32 white OLED with 13-way flex A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Length | 45.096 mm |
| Active Width | 9.0 mm |
| Bend Radius | 40 mm |
| Contact End Thickness | 0.2 mm |
| Contact Pitch | 0.3 mm |
| Contact Span | 3.6 mm |
| Height | 0.3 mm |
| Length | 113.3 mm |
| No Bend Length | 6.84 mm |
| Panel Length | 55.3 mm |
| Pixel Pitch | 0.282 mm |
| Pixel Size | 0.258 mm |
| Stiffener Length | 4.0 mm |
| Tail Extension | 58.0 mm |
| Tail Width | 4.2 mm |
| Width | 14.94 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `UG-6032CSWBGA1` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VCC | power_in |
| 2 | VLSS | power_in |
| 3 | VSS | power_in |
| 4 | ~{CS} | input |
| 5 | ~{RES} | input |
| 6 | SCLK | input |
| 7 | SDIN | input |
| 8 | VSS | power_in |
| 9 | VLSS | power_in |
| 10 | VDD | power_in |
| 11 | NC | no_connect |
| 12 | VCOMH | output |
| 13 | VCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/flexible-grayscale-oled-hookup-guide/all)



WiseChip SAS1-12003-B PDF pp. 4&#x2013;6, 8 from SparkFun Flexible Grayscale OLED guide. Flexible display module only. Panasonic Y3B is a separate board socket.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_oled_1_8_inch_160_x_32_pixel_white_13_pin_wisechip_ug_6032cswbga1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `oled` |
| 4 | `1_8_inch` |
| 5 | `160_x_32_pixel` |
| 6 | `white` |
| 7 | `13_pin` |
| 14 | `wisechip` |
| 15 | `ug_6032cswbga1` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_oled_1_8_inch_160_x_32_pixel_white_13_pin_wisechip_ug_6032cswbga1.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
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
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_oled_1_8_inch_160_x_32_pixel_white_13_pin_wisechip_ug_6032cswbga1)



[Browse this category](../../navigation/electronic/display/oled/1_8_inch/160_x_32_pixel/white/13_pin/wisechip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).