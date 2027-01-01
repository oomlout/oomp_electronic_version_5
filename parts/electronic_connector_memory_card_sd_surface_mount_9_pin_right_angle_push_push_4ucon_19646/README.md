# 4UCON 19646 full-size SD push-push SMT socket with card detect and write protect

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/memory_card/sd/surface_mount/9_pin/right_angle/push_push/4ucon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2O8C6S`** or the three words **duty balance replace**.






## Drawing and model handoff

- **assembly** — Hold for tolerance and paste review, Imp ID wiring and eject clearance. Keep the protecting card inserted for soldering per sheet 2. Do not short Imp 6 to ground or substitute 19608.
- **board evidence** — Both SparkFun Electric Imp SD_1:1 sites explicitly call for 19646. Pin 6 is Imp ID (Breakout U4 ID and Shield U1 N$2), not SD ground. CD used, WP open, shell grounded. Historical holes spaced 24.26 vs 24.20 and lands 0.90 &#x00D7; 1.80 (WP 1.10 &#x00D7; 1.80) differ from A5.
- **dimensions** — 28.50 &#x00D7; 28.80, installed height 2.80 &#x00B1;0.15, 0.70 below board. Lead projection 1.44 &#x00B1;0.15. &#x00D8;1.40 locating posts. Allow 5.50 push, 6.80 lock and 11.80 eject projections. Card centre offset 0.23.
- **land pattern** — Sheet 2 from mouth centre. Eleven 1.05 &#x00D7; 1.56 lands at Y &#x2212;29.87 derived from limits 29.09 and 30.65. Shell centres (&#x2212;14.8,&#x2212;7.6) and (14.8,&#x2212;8.8), &#x00D8;1.55 holes at X &#x2212;12.22/+11.98 and Y &#x2212;5.50.
- **marking** — No fixed marking specified. Omit document callouts, protective insert and variable print from the display.
- **model reference** — Sheet 1 metal shell, curved opening and locating posts. 30.10 span assumes two 0.80 shell projections. Contact bends, colour, shell cutouts and hidden mechanism illustrative.
- **orientation** — Sheet 2 component view, entry at +Y, contact 9 at right. S2 closes CD to 3 with card inserted. S1 closes WP to shell with unlocked card. Both open without card. SD pin 1 CD/DAT3 is separate from mechanical CD.
- **package reference** — Normal push-push, zero standoff. Glass-filled high-temperature thermoplastic UL94V-0, stainless steel shell with gold-plated solder tails. Separate CD and WP.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | 4UCON |
| OOMP ID | `electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_push_4ucon_19646` |
| Type | Connector |
| Package / style | memory card |
| Outline | 30.1 &#x00D7; 30.24 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact material | Phosphor bronze, gold flash over nickel contact, tin solder tails |
| Contact resistance | 80 m&#x03A9; maximum |
| Current rating a | 0.5 |
| Insulation | 1000 M&#x03A9; minimum |
| Life cycles min | 10000 |
| Operating temperature | &#x2212;20 to +85 &#x00B0;C |
| Voltage rating | 100 V |
| Withstand | 500 V AC |





## Engineering drawings


[![4UCON 19646 full-size SD push-push SMT socket with card detect and write protect A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Depth | 28.8 mm |
| Body Width | 28.5 mm |
| Height | 3.5 mm |
| Installed Height | 2.8 mm |
| Length | 30.1 mm |
| Pcb Hole Diameter | 1.55 mm |
| Post Depth | 0.7 mm |
| Post Diameter | 1.4 mm |
| Post Spacing | 24.2 mm |
| Tail Length | 1.44 mm |
| Width | 30.24 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `19646` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CD/DAT3 | passive |
| 2 | CMD | passive |
| 3 | VSS1 | passive |
| 4 | VDD | passive |
| 5 | CLK | passive |
| 6 | VSS2 | passive |
| 7 | DAT0 | passive |
| 8 | DAT1 | passive |
| 9 | DAT2 | passive |
| CD | CARD_DETECT | passive |
| SH | SHELL | passive |
| WP | WRITE_PROTECT | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](http://www.4uconnector.com/online/SearchPro.asp?FormName=ProSearch&FormAction=search&s_GroupNo=&sample=0&s_keyword=19646)



4UCON file 147, drawing 19646 A5 dated 2012-06-11. Archived PDF pp. 1&#x2013;2. Product URL records a zero-match search. Current 19608 is a separate drawing. Availability unverified.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_push_4ucon_19646)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `memory_card` |
| 4 | `sd` |
| 5 | `surface_mount` |
| 6 | `9_pin` |
| 7 | `right_angle` |
| 8 | `push_push` |
| 14 | `4ucon` |
| 15 | `19646` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_push_4ucon_19646.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_push_4ucon_19646.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_push_4ucon_19646)



[Browse this category](../../navigation/electronic/connector/memory_card/sd/surface_mount/9_pin/right_angle/push_push/4ucon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).