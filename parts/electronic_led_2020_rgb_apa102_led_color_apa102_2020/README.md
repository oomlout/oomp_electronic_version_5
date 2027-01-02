# LED Color APA102-2020 clocked RGB LED

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/led/2020/rgb/apa102/led_color/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4YI30F`** or the three words **lecture parrot behave**.






## Drawing and model handoff

- **board evidence** — The audit identifies 60 references on SparkFun's LuMini ring project (queue rank 12). Individual board footprints were not inspected here; the SparkFun hookup guide confirms APA102 in 2020 package.
- **dimensions** — Body 2.0 x 2.0 mm nominal with height 0.9 mm. Six SMD contacts around the package perimeter; inspect the manufacturer drawing for pad details. Viewing angle 160 degrees. Operating voltage 5V typical, maximum 5.5V. Operating temperature -40 to +70 C.
- **model reference** — KiCad 10.99 installed libraries. Footprint LED_SMD:LED-APA102-2020 has six numbered pads plus two wider center-edge pads sharing numbers 1 and 6. Symbol LED:APA102-2020 matches all six functions after rotation. No 3D model found locally or on GitLab.
- **open questions** — LCSC C22439302 is currently out of stock. Package marking could not be verified at this scale (2x2mm). Whether all LuMini ring revisions use this exact Led-Color variant or a compatible APA102-2020 replacement.
- **orientation** — Rotate the lens view by 180 degrees to align the IC below the RGB dies as in the second drawing. No pin-1 polarity marking documented on the package itself; the lens face is top-side.
- **package reference** — APA102-2020 Super LED datasheet (Shenzhen LED Color Opto Electronic), page 2 physical dimensions drawing and product specifications table. Manufacturer www.led-color.com.
- **terminals** — Page 2 lens view shows SDI, CKI, GND down the left and SDO, CKO, VCC down the right. KiCad assigns the numbers. Its left column is 1 VDD, 2 CKO, 3 SDO and its right is 6 GND, 5 CKI, 4 SDI.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Shenzhen LED Color Opto Electronic |
| OOMP ID | `electronic_led_2020_rgb_apa102_led_color_apa102_2020` |
| Type | LED |
| Package / style | 2020 |
| Outline | 2.0 &#x00D7; 2.0 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Absolute maximum supply voltage | -0.3 to 6.0 V |
| Operating temperature | -40 to +70 &#x00B0;C |
| Supply voltage | 5.0 V typical, 5.5 V maximum (electrical characteristics) |
| Viewing angle | 160&#x00B0; |





## Engineering drawings


[![LED Color APA102-2020 clocked RGB LED A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Length | 2.0 mm |
| Maximum Height | 0.9 mm |
| Width | 2.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `APA102-2020` |
| LCSC | [`C22439302`](https://www.lcsc.com/product-detail/C22439302.html) |
| JLCPCB | [`C22439302`](https://jlcpcb.com/partdetail/C22439302) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD | power_in |
| 2 | CKO | output |
| 3 | SDO | output |
| 4 | SDI | input |
| 5 | CKI | input |
| 6 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Shenzhen LED Color Opto Electronic APA102-2020 Super LED datasheet, 6 pages. Page 1 covers the general description (CMOS process, three-color RGB driver, 256-level grayscale, clocked data protocol). Page 2 gives product specifications table: SMD-6P, 2.0 x 2.0 x 0.9 mm body, 160 deg viewing angle, 5V supply, operating -40 to +70 C. Pin function table shows SDI (data input), CKI (clock input), SDO (data output), CKO (clock output), GND, VCC (+5V). Physical dimension drawing shows six pads around the package perimeter with three on each side. Page 3 has absolute maximum ratings (supply -0.3 to 6.0V, operating -40 to +70 C), electrical characteristics (VDD typ 5.0/max 5.5V, VREG 4.4-4.7V), and cascading data structure diagrams. Pages 4-5 cover brightness settings, PWM timing and reliability. The downloaded PDF is image-based with headers containing manufacturer text on each page.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_2020_rgb_apa102_led_color_apa102_2020)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `2020` |
| 4 | `rgb` |
| 5 | `apa102` |
| 6 | `led_color` |
| 7 | `apa102_2020` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_led_2020_rgb_apa102_led_color_apa102_2020.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_led_2020_rgb_apa102_led_color_apa102_2020.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_2020_rgb_apa102_led_color_apa102_2020)



[Browse this category](../../navigation/electronic/led/2020/rgb/apa102/led_color/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).