# WiseChip UG-2856KLBAG01 transparent 1.51 inch 128 &#x00D7; 56 light blue OLED with 24-way flex

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/oled/1_51_inch/128_x_56_pixel/light_blue_transparent/24_pin/wisechip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4RQLKS`** or the three words **kid brave carpet**.






## Drawing and model handoff

- **assembly** — 3.3 V logic and 12 V display at opposite DC limits. Verify tolerances, reset, IREF, VCOMH, D2 and BS1 straps, contact face and revision before assigning.
- **board evidence** — U2 matches 1&#x2013;24 by function. Ground supports 1/24 and 2/3. 4 open, 5 logic, 6 mode, 7 low, 8&#x2013;10 control, 11/12 low, 13 clock and 14 data, 15 D2, 16&#x2013;20 low. Check N$1 resistor on 21 and N$3 bypass on 22. 23 display supply.
- **dimensions** — 42.04 &#x00D7; 27.22 &#x00D7; 1.25 glass including driver end, 36 mm straight flex extension. 0.274 mm pixels. Check protective film during assembly.
- **land pattern** — Panel symbol only. 24 lands 0.30 by 0.80 on 0.50 mm pitch belong to FPC05024-42201.
- **marking** — No fixed front legend in section 1.4. Omit drawing text, film labels and variable factory codes.
- **model reference** — Nominal flat glass and flex from pp. 1&#x2013;2. Partial transmission, inactive matrix, adhesive, perforations, contact face and edge relief illustrative. No socket or protective film.
- **orientation** — Front, tail down, segment 127 on left. Drawing shows contacts on one face. Verify finger side and numbering against socket before folding.
- **package reference** — Transparent light blue panel, 4WSPI is a bus mode. CONN-14195 identifies a separate board connector.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | WiseChip Semiconductor |
| OOMP ID | `electronic_display_oled_1_51_inch_128_x_56_pixel_light_blue_transparent_24_pin_wisechip_ug_2856klbag01` |
| Type | Display |
| Package / style | oled |
| Outline | 42.04 &#x00D7; 63.22 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Display | SSD1309 passive matrix, parallel, I2C or 4-wire SPI |
| Iref | 10 uA maximum |
| Vcc | 12 to 13 V, 12.5 V typical |
| Vdd | 1.65 to 3.30 V, 2.8 V typical |





## Engineering drawings


[![WiseChip UG-2856KLBAG01 transparent 1.51 inch 128 &#x00D7; 56 light blue OLED with 24-way flex A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Length | 15.32 mm |
| Active Width | 35.05 mm |
| Finger Length | 3.0 mm |
| Finger Width | 0.3 mm |
| Flex Width | 12.5 mm |
| Height | 1.25 mm |
| Length | 42.04 mm |
| Panel Length | 27.22 mm |
| Pitch | 0.5 mm |
| Tail Thickness | 0.3 mm |
| Width | 63.22 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `UG-2856KLBAG01` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC(GND) | passive |
| 2 | VLSS | power_in |
| 3 | VSS | power_in |
| 4 | NC | no_connect |
| 5 | VDD | power_in |
| 6 | BS1 | input |
| 7 | BS2 | input |
| 8 | ~{CS} | input |
| 9 | ~{RES} | input |
| 10 | D/C | input |
| 11 | R/W | input |
| 12 | E/RD | input |
| 13 | D0/SCLK | bidirectional |
| 14 | D1/SDIN | bidirectional |
| 15 | D2 | bidirectional |
| 16 | D3 | bidirectional |
| 17 | D4 | bidirectional |
| 18 | D5 | bidirectional |
| 19 | D6 | bidirectional |
| 20 | D7 | bidirectional |
| 21 | IREF | passive |
| 22 | VCOMH | output |
| 23 | VCC | power_in |
| 24 | NC(GND) | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://github.com/sparkfun/Qwiic_Transparent_Graphical_OLED/blob/master/Documentation/SAS1-1U001-A%20UG-2856KLBAG01.pdf)



WiseChip SAS1-1U001-A rev A. PDF pp. 4&#x2013;7 and 9 for UG-2856KLBAG01. Mechanical drawing, bus selection and pins, section 3.2 DC limits. Original PDF downloaded from SparkFun via GitHub.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_oled_1_51_inch_128_x_56_pixel_light_blue_transparent_24_pin_wisechip_ug_2856klbag01)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `oled` |
| 4 | `1_51_inch` |
| 5 | `128_x_56_pixel` |
| 6 | `light_blue_transparent` |
| 7 | `24_pin` |
| 14 | `wisechip` |
| 15 | `ug_2856klbag01` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_oled_1_51_inch_128_x_56_pixel_light_blue_transparent_24_pin_wisechip_ug_2856klbag01.kicad_sym) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_oled_1_51_inch_128_x_56_pixel_light_blue_transparent_24_pin_wisechip_ug_2856klbag01)



[Browse this category](../../navigation/electronic/display/oled/1_51_inch/128_x_56_pixel/light_blue_transparent/24_pin/wisechip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).