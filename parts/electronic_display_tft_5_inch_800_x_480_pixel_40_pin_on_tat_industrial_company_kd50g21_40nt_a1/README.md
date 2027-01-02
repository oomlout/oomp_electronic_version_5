# On Tat KD50G21-40NT-A1 5 inch 800 &#x00D7; 480 RGB TFT LCD, non-touch

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/5_inch/800_x_480_pixel/40_pin/on_tat_industrial_company/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`D7XXMR`** or the three words **annual entry elite**.






## Drawing and model handoff

- **assembly** — Board 24V is a boost net. Check current limit before use, 2260 advertises 50 mA while panel specifies 40 mA test. Confirm pixel timing. Keep 35 and 37&#x2013;40 open on this suffix. Verify controller and touch requirement.
- **board evidence** — Adafruit 5in HDMI Backpack J1. LED polarity, GND 3/29/36, VDD 4, RGB 5&#x2013;28 via R6&#x2013;11 and 30&#x2013;34 agree, 35 open. Reject touch mapping on 37&#x2013;40. Legacy lands 1.1 x 0.25 omit mask layer, floating anchors 22.8 apart.
- **dimensions** — 120.70 &#x00D7; 75.80 &#x00B1;0.20 mm, 3.1 max, tail projects 48.8 &#x00B1;0.5, tip 20.50 &#x00D7; 0.30 &#x00B1;0.05. Active area 108 &#x00D7; 64.8 displaced 2.13 mm up.
- **land pattern** — No board lands on the panel. Use separate 40-way socket. Confirm contact side after folding, cable thickness and 0.5 pitch.
- **marking** — No fixed full legend verified. Omit variable matrix and optional touch print. Show unpowered glass.
- **model reference** — P. 25 drawing. Approximate bezel recess, radii, hidden stack, flex neck, film and plating. 0.5 pitch inferred from width and board. Component envelope not populated.
- **orientation** — Front glass up, flex south and left of centre. Exposed fingers on front, pin 1 at left, stiffener behind.
- **package reference** — 5 inch non-touch TFT with 40-way FPC. Display only. Host ZIF socket is a separate part.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | On Tat Industrial Company |
| OOMP ID | `electronic_display_tft_5_inch_800_x_480_pixel_40_pin_on_tat_industrial_company_kd50g21_40nt_a1` |
| Type | Display |
| Package / style | tft |
| Outline | 120.7 &#x00D7; 124.6 mm |
| Documented pins | 40 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backlight | 18 to 20.4 V at 40 mA, 12 white LEDs |
| Driver | HX8264D and HX8664B, RGB888, falling clock edge |
| Operating temperature | -20 to +70 C |
| Supply | 3.3 V nominal DVDD, see pp. 7&#x2013;8 |





## Engineering drawings


[![On Tat KD50G21-40NT-A1 5 inch 800 &#x00D7; 480 RGB TFT LCD, non-touch A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Height | 64.8 mm |
| Active Width | 108.0 mm |
| Flex Projection | 48.8 mm |
| Height | 3.1 mm |
| Length | 120.7 mm |
| Panel Height | 75.8 mm |
| Panel Width | 120.7 mm |
| Tail Thickness | 0.3 mm |
| Tail Width | 20.5 mm |
| Width | 124.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `KD50G21-40NT-A1` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | LEDK | passive |
| 2 | LEDA | passive |
| 3 | GND | power_in |
| 4 | VDD | power_in |
| 5 | R0 | input |
| 6 | R1 | input |
| 7 | R2 | input |
| 8 | R3 | input |
| 9 | R4 | input |
| 10 | R5 | input |
| 11 | R6 | input |
| 12 | R7 | input |
| 13 | G0 | input |
| 14 | G1 | input |
| 15 | G2 | input |
| 16 | G3 | input |
| 17 | G4 | input |
| 18 | G5 | input |
| 19 | G6 | input |
| 20 | G7 | input |
| 21 | B0 | input |
| 22 | B1 | input |
| 23 | B2 | input |
| 24 | B3 | input |
| 25 | B4 | input |
| 26 | B5 | input |
| 27 | B6 | input |
| 28 | B7 | input |
| 29 | GND | power_in |
| 30 | CLK | input |
| 31 | DISP | input |
| 32 | HSYNC | input |
| 33 | VSYNC | input |
| 34 | DEN | input |
| 35 | NC | no_connect |
| 36 | GND | power_in |
| 37 | NC | no_connect |
| 38 | NC | no_connect |
| 39 | NC | no_connect |
| 40 | NC | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://cdn-shop.adafruit.com/datasheets/KD50G21-40NT-A1.pdf)



On Tat specification Rev A pp. 7&#x2013;11 and 25, drawing A01. Adafruit 2260 listing saved at queue/301_600/evidence/495/product.jpg describes the host with touch, not proof of the fitted panel.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_5_inch_800_x_480_pixel_40_pin_on_tat_industrial_company_kd50g21_40nt_a1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `5_inch` |
| 5 | `800_x_480_pixel` |
| 6 | `40_pin` |
| 14 | `on_tat_industrial_company` |
| 15 | `kd50g21_40nt_a1` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_tft_5_inch_800_x_480_pixel_40_pin_on_tat_industrial_company_kd50g21_40nt_a1.kicad_sym) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_5_inch_800_x_480_pixel_40_pin_on_tat_industrial_company_kd50g21_40nt_a1)



[Browse this category](../../navigation/electronic/display/tft/5_inch/800_x_480_pixel/40_pin/on_tat_industrial_company/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).