# RiTdisplay RTD9922102000 1.5 inch 128 &#x00D7; 128 white grayscale OLED with 25-way solder flex

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/oled/1_5_inch/128_x_128_pixel/white/25_pin/ritdisplay/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`55PYAA`** or the three words **loud rug quality**.






## Drawing and model handoff

- **assembly** — Hold assembly. Board 12V outside specified operating rail. Saved application.pdf pp. 3, 6&#x2013;7 uses 15V and internal VDD regulator. Do not enable it blindly on a driven pin 6. Confirm actual boost setting and module revision. Verify VDD strap vs capacitor instruction, GPIO state, IREF, sequence, fold and narrower source lands.
- **board evidence** — Rank 960 Adafruit Grayscale 1.5 OLED X1. MR0 lands 0.35 &#x00D7; 2.5. VCC 2/24 12V, VCI 5 and VDD 6 both 3.3V. GPIO and BS2 grounded, BS1 SJ2, D1/D2 SJ1. CS, reset and D/C translated.
- **dimensions** — Glass 33.8 &#x00D7; 36.5, overall 43.7 unfolded. 1.41 &#x00B1;0.1 including polarizer. Active area square 26.86 at 1.9 from top. Alignment holes &#x00D8;0.8 on 17.5 span.
- **land pattern** — Page 19 direct solder row, 0.45 &#x00D7; 3 lands on 0.65 pitch. Footprint locates tail only, reserve folded panel and bend space separately. No socket.
- **marking** — Page 18 and assembled breakout. Screen off. Omit display content, drawing callouts and uncertain tail legends.
- **model reference** — Nominal flat panel, estimated seal, tail neck and flex thickness. Omit film pull tab and adhesives.
- **orientation** — Front view unfolded tail down. 1 left. Row axis shifted 0.5 left of glass centre. Contacts on both faces. For MR0 reverse side use board flip once and confirm fold.
- **package reference** — Bare panel P22102 with Ni/Au direct solder tail. Adafruit 4741 is the host breakout.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | RiTdisplay |
| OOMP ID | `electronic_display_oled_1_5_inch_128_x_128_pixel_white_25_pin_ritdisplay_rtd9922102000` |
| Type | Display |
| Package / style | oled |
| Outline | 33.8 &#x00D7; 43.7 mm |
| Documented pins | 25 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current | 32 mA typical, 34 mA maximum panel current all pixels on at 15 V, 0x77, 105 Hz |
| Display | SSD1327, 128 &#x00D7; 128 &#x00D7; 4 bits, white. 0.21 mm pitch. |
| Interface | BS1 and BS2 select interface. Adafruit supports I&#x00B2;C and SPI. |
| Vcc | 14.5&#x2013;15.5 V at 25 &#x00B0;C, 15 V nominal |
| Vci | 2.6&#x2013;3.5 V at 25 &#x00B0;C |
| Vdd | Pin 6 capacitor to VSS per p. 10. Verify regulator configuration. |





## Engineering drawings


[![RiTdisplay RTD9922102000 1.5 inch 128 &#x00D7; 128 white grayscale OLED with 25-way solder flex A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Length | 26.86 mm |
| Active Width | 26.86 mm |
| Finger Length | 2 mm |
| Finger Width | 0.35 mm |
| Flex Width | 18.9 mm |
| Height | 1.41 mm |
| Length | 33.8 mm |
| Panel Length | 36.5 mm |
| Panel Thickness | 1.22 mm |
| Pitch | 0.65 mm |
| Width | 43.7 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RTD9922102000` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VSS | power_in |
| 2 | VCC | power_in |
| 3 | VCOMH | power_out |
| 4 | GPIO | bidirectional |
| 5 | VCI | power_in |
| 6 | VDD | passive |
| 7 | BS1 | input |
| 8 | BS2 | input |
| 9 | VSS | power_in |
| 10 | IREF | passive |
| 11 | CS# | input |
| 12 | RES# | input |
| 13 | D/C | input |
| 14 | WR# | input |
| 15 | RD# | input |
| 16 | D0 | bidirectional |
| 17 | D1 | bidirectional |
| 18 | D2 | bidirectional |
| 19 | D3 | bidirectional |
| 20 | D4 | bidirectional |
| 21 | D5 | bidirectional |
| 22 | D6 | bidirectional |
| 23 | D7 | bidirectional |
| 24 | VCC | power_in |
| 25 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.adafruit.com/adafruit-grayscale-1-5-128x128-oled-display/downloads)



RiTdisplay RGS15128128WR000 P22102 A03, Adafruit 4741 element link. pp. 5&#x2013;7, 10&#x2013;11 and 18&#x2013;19. Use 26.86 per dimensions and pitch calculation despite p. 18 note typo. Check distribution rights before sharing.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_oled_1_5_inch_128_x_128_pixel_white_25_pin_ritdisplay_rtd9922102000)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `oled` |
| 4 | `1_5_inch` |
| 5 | `128_x_128_pixel` |
| 6 | `white` |
| 7 | `25_pin` |
| 14 | `ritdisplay` |
| 15 | `rtd9922102000` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_oled_1_5_inch_128_x_128_pixel_white_25_pin_ritdisplay_rtd9922102000.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_oled_1_5_inch_128_x_128_pixel_white_25_pin_ritdisplay_rtd9922102000.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_oled_1_5_inch_128_x_128_pixel_white_25_pin_ritdisplay_rtd9922102000)



[Browse this category](../../navigation/electronic/display/oled/1_5_inch/128_x_128_pixel/white/25_pin/ritdisplay/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).