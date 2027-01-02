# WiseChip Semiconductor UG-2896GDEAF11 1.27 inch 128 &#x00D7; 96 RGB OLED with 30-way flex

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/oled/1_27_inch/128_x_96_pixel/rgb/30_pin/wisechip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`44L47Q`** or the three words **hawk dish sniff**.






## Drawing and model handoff

- **assembly** — Do not fit to a 13 V supply. Measure the actual boost rail, change it if needed and resolve value conflict. Confirm straps, memory window, pin direction and folded clearance.
- **board evidence** — Rank 389 1.27 inch schematic and project name agree. Its UG-2828GDEDF11 value is inconsistent. Reject the larger board. Reversing all 30 contacts gives panel 2 on 13V, 4 and 27 on 3.3 V, 13 MOSI, 14 SCK and 28 ground.
- **dimensions** — 33.7 &#x00D7; 26.9 &#x00D7; 1.60 mm panel, 14.35 mm flat flex extension. Tail stiffener 4 mm. 1.95 mm assembled maximum with protective layers.
- **land pattern** — Module symbol only. The 30 &#x00D7; 0.25 by 1.10 lands on 0.5 pitch and two hold-downs belong to the board connector.
- **marking** — PDF p. 5 front has no fixed legend shown. Screen off. Omit protective film, drawing annotations and variable trace codes.
- **model reference** — Unfolded flex, nominal polarizer and glass, approximate shoulder relief and adhesive. No socket, cover or transport film.
- **orientation** — Panel front, tail down, 1 left. Board connector P$1 at right meets 30. Map socket i to panel 31 minus i. Verify exposed contacts before assembly.
- **package reference** — Bare 128 &#x00D7; 96 panel. The Omron XF2M-3015-1A socket is separate.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | WiseChip Semiconductor |
| OOMP ID | `electronic_display_oled_1_27_inch_128_x_96_pixel_rgb_30_pin_wisechip_ug_2896gdeaf11` |
| Type | Display |
| Package / style | oled |
| Outline | 33.7 &#x00D7; 41.25 mm |
| Documented pins | 30 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Display | SSD1351 RGB passive matrix, parallel or 3/4-wire SPI |
| Vcc | 11.5&#x2013;12.5 V display rail, 12 V nominal |
| Vci | 2.4&#x2013;3.5 V |
| Vdd | Internal 2.5 V regulator. Bypass 26 to VSS. |
| Vddio | 1.65 V to VCI |





## Engineering drawings


[![WiseChip Semiconductor UG-2896GDEAF11 1.27 inch 128 &#x00D7; 96 RGB OLED with 30-way flex A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Length | 19.28 mm |
| Active Width | 25.708 mm |
| Finger Length | 3.0 mm |
| Finger Width | 0.3 mm |
| Flex Width | 15.5 mm |
| Height | 1.6 mm |
| Length | 33.7 mm |
| Panel Length | 26.9 mm |
| Pitch | 0.5 mm |
| Tail Thickness | 0.3 mm |
| Width | 41.25 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `UG-2896GDEAF11` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC(GND) | passive |
| 2 | VCC | power_in |
| 3 | VCOMH | passive |
| 4 | VDDIO | power_in |
| 5 | VSL | passive |
| 6 | NC | no_connect |
| 7 | D7 | bidirectional |
| 8 | D6 | bidirectional |
| 9 | D5 | bidirectional |
| 10 | D4 | bidirectional |
| 11 | D3 | bidirectional |
| 12 | D2 | bidirectional |
| 13 | D1/SDIN | bidirectional |
| 14 | D0/SCLK | bidirectional |
| 15 | E/RD | input |
| 16 | R/W | input |
| 17 | BS0 | input |
| 18 | BS1 | input |
| 19 | ~{CS} | input |
| 20 | D/C | input |
| 21 | ~{RES} | input |
| 22 | IREF | passive |
| 23 | GPIO1 | passive |
| 24 | GPIO0 | passive |
| 25 | NC | no_connect |
| 26 | VDD | power_out |
| 27 | VCI | power_in |
| 28 | VSS | power_in |
| 29 | NC | no_connect |
| 30 | NC(GND) | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.mctronic.net/wp-content/uploads/2024/08/SAS1-0H013-B-UG-2896GDEAF11-WiseChip.pdf)



WiseChip Semiconductor preliminary SAS1-0H013-B. PDF p. 5 mechanical drawing and numbering, pp. 6&#x2013;8 interface, p. 10 DC operating limits.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_oled_1_27_inch_128_x_96_pixel_rgb_30_pin_wisechip_ug_2896gdeaf11)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `oled` |
| 4 | `1_27_inch` |
| 5 | `128_x_96_pixel` |
| 6 | `rgb` |
| 7 | `30_pin` |
| 14 | `wisechip` |
| 15 | `ug_2896gdeaf11` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_oled_1_27_inch_128_x_96_pixel_rgb_30_pin_wisechip_ug_2896gdeaf11.kicad_sym) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_oled_1_27_inch_128_x_96_pixel_rgb_30_pin_wisechip_ug_2896gdeaf11)



[Browse this category](../../navigation/electronic/display/oled/1_27_inch/128_x_96_pixel/rgb/30_pin/wisechip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).