# UG-2832HSWEG02 0.91 inch 128 &#x00D7; 32 white I&#x00B2;C OLED, 14-way flex

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/oled/0_91_inch/128_x_32_pixel/14_pin/univision/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`98TYPI`** or the three words **undo night inch**.






## Drawing and model handoff

- **assembly** — Confirm regulator tolerance, pull-ups and converter capacitors against p.10. Check backside pad order after flipping, adhesive stack and flex overlap on sample. Review paste separately on FeatherWing. No automatic assignment.
- **board evidence** — All three use 3.2 &#x00D7; .35 at .62 pitch, C2P/N then C1P/N, VBREF alone, 390 k&#x03A9; IREF and 10 &#x00B5;F on both VCOMH and VCC. SCL/SDA 10/11. Pi rotated R270. Both rails 3.3 V, the common boundary of the VDD and VBAT ranges.
- **dimensions** — 30 &#x00D7; 11.50 &#x00D7; 1.45 glass, 10.50 extension, 22.384 &#x00D7; 5.584 active. Pitch .62, 8.06 total span. Alignment holes &#x00D8;.8 on 6.2 centres, 6.1 from tip.
- **land pattern** — Flex termination only, centred on land row, pin 1 at Y +4.03. Back copper on all source boards. In original unrotated top projection centre (-2.03,+1.27), pin 1 at (-2.03,+5.30) in KiCad coordinates. Pi and Bonnet no paste, FeatherWing has paste. No board holes. Check edge fold and clearance separately.
- **marking** — No fixed front text shown on pp.6&#x2013;7. Omit illustration callouts, demo pixels, release tab and unverified production codes.
- **model reference** — Unfolded outline p.7. Approximate layer thicknesses, copper relief, taper and colour. Protective films excluded. Allow up to 1.80 with films.
- **orientation** — Face up with unfolded flex to right. Pin 1 at bottom. Drawing labels contact side on both faces. Host lands on opposite board face from glass.
- **package reference** — COG white OLED. UT-0206-P02 wraparound solder flex. Keep distinct from the SPI UG-2832HSWEG04.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Univision Technology |
| OOMP ID | `electronic_display_oled_0_91_inch_128_x_32_pixel_14_pin_univision_ug_2832hsweg02` |
| Type | Display |
| Package / style | oled |
| Outline | 40.5 &#x00D7; 11.5 mm |
| Documented pins | 14 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Driver | SSD1306, I&#x00B2;C, 1/32 duty |
| Reference current | Below 12.5 &#x00B5;A |
| Supply voltage | VDD 1.65&#x2013;3.3 V, VBAT 3.3&#x2013;4.2 V with internal converter, VCC 7&#x2013;7.5 V |





## Engineering drawings


[![UG-2832HSWEG02 0.91 inch 128 &#x00D7; 32 white I&#x00B2;C OLED, 14-way flex A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Height | 5.584 mm |
| Active Width | 22.384 mm |
| Finger Length | 2.0 mm |
| Finger Width | 0.32 mm |
| Flex Extension | 10.5 mm |
| Flex Thickness | 0.1 mm |
| Flex Width | 9.0 mm |
| Height | 1.45 mm |
| Lead Pitch | 0.62 mm |
| Length | 40.5 mm |
| Panel Length | 30.0 mm |
| Width | 11.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `UG-2832HSWEG02` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | C2P | passive |
| 2 | C2N | passive |
| 3 | C1P | passive |
| 4 | C1N | passive |
| 5 | VBAT | power_in |
| 6 | VBREF | passive |
| 7 | VSS | power_in |
| 8 | VDD | power_in |
| 9 | ~{RES} | input |
| 10 | SCL | input |
| 11 | SDA | bidirectional |
| 12 | IREF | passive |
| 13 | VCOMH | passive |
| 14 | VCC | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.adafruit.com/monochrome-oled-breakouts/downloads)



Univision SAS1-B026-B via Adafruit, PDF pp.6&#x2013;10 and 12. Drawing marked confidential, check rights before redistribution. Adafruit 2900 reference shows an assembled FeatherWing.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_oled_0_91_inch_128_x_32_pixel_14_pin_univision_ug_2832hsweg02)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `oled` |
| 4 | `0_91_inch` |
| 5 | `128_x_32_pixel` |
| 6 | `14_pin` |
| 14 | `univision` |
| 15 | `ug_2832hsweg02` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_oled_0_91_inch_128_x_32_pixel_14_pin_univision_ug_2832hsweg02.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_oled_0_91_inch_128_x_32_pixel_14_pin_univision_ug_2832hsweg02.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_oled_0_91_inch_128_x_32_pixel_14_pin_univision_ug_2832hsweg02)



[Browse this category](../../navigation/electronic/display/oled/0_91_inch/128_x_32_pixel/14_pin/univision/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).