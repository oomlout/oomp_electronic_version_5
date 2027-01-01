# Molex 1462000001 ceramic LTE chip antenna, right feed, 40 &#x00D7; 5 &#x00D7; 5 mm

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/antenna/chip/40_mm_x_5_mm/lte/molex/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`73DKQU`** or the three words **remind inherit paddle**.






## Drawing and model handoff

- **assembly** — RF HOLD. Apply p. 9 asymmetric 60 x 12 mm clearance across board layers. Confirm 19.4 and 5.3 margins, 50 ohm feed, grounding, jumper and matching in enclosure. Review split stencil above 0.1 mm thickness and single reflow.
- **board evidence** — SparkFun SARA R4 E1 ANT-14096. Right feed to JP7.2, JP8 for U.FL, C19 zero and L2 DNP. All centres match except GND shifted down 0.95 and shortened to 3.7 on source. Fixing pads isolated. SparkFun https://learn.sparkfun.com/tutorials/lte-cat-m1nb-iot-shield-hookup-guide/all?print=1 confirms 1462000001 and default onboard routing. Check individual jumper modifications.
- **dimensions** — 40 x 5 x 5. Underside fixing pads 2 x 5, ground 1 x 5, feed 1 x 2.
- **land pattern** — PS p. 8 and SD sheet 1. X centres -19, 10.5, 12.5, 19. Fix 2.6 x 5.6, GND 1.4 x 5.6, FEED 1.4 x 3.7 offset 0.95 down. Stencil split on fixing pads per diagram. Window sizes inferred. Board-level 60 x 12 clearance not embedded.
- **marking** — PS p. 2 and SD sheet 1 show 146200 over MOLEX with downward triangle at left. Typeface, size and position approximate.
- **model reference** — SD sheet 1. Underside reflected into top coordinates. Nominal 7 micrometre plating, edge radius and ceramic shade illustrative.
- **orientation** — Top view with 146200 and MOLEX at lower left, short feed pad on right toward lower edge. Fabrication dot denotes left fixing pad.
- **package reference** — Ceramic, 4&#x2013;10 micrometre Ag plating. Local numbers left to right for named contacts. Isolated fixing pads.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Molex |
| OOMP ID | `electronic_antenna_chip_40_mm_x_5_mm_lte_molex_1462000001` |
| Type | Antenna |
| Package / style | chip |
| Outline | 40.0 &#x00D7; 5.0 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Bands mhz | 698&#x2013;960 and 1710&#x2013;2700 |
| Impedance | 50 ohm with matching |
| Polarization | Linear |
| Rf power w | 2 |
| Temperature | -40 to +125 C |





## Engineering drawings


[![Molex 1462000001 ceramic LTE chip antenna, right feed, 40 &#x00D7; 5 &#x00D7; 5 mm A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 5.0 mm |
| Keepout Length | 60.0 mm |
| Keepout Width | 12.0 mm |
| Length | 40.0 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `1462000001` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | FIX_L | no_connect |
| 2 | GND | passive |
| 3 | FEED | passive |
| 4 | FIX_R | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/molex/1462000001/6185708)



Molex PS-1462000001 Rev D pp. 2, 4, 6, 8&#x2013;9. Drawing 1462000001 C3 sheet 1 saved as queue/301_600/evidence/431/drawing.pdf. Exclude mirrored 1462000011 on sheet 2.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_antenna_chip_40_mm_x_5_mm_lte_molex_1462000001)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `antenna` |
| 3 | `chip` |
| 4 | `40_mm_x_5_mm` |
| 5 | `lte` |
| 14 | `molex` |
| 15 | `1462000001` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_antenna_chip_40_mm_x_5_mm_lte_molex_1462000001.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_antenna_chip_40_mm_x_5_mm_lte_molex_1462000001.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_antenna_chip_40_mm_x_5_mm_lte_molex_1462000001)



[Browse this category](../../navigation/electronic/antenna/chip/40_mm_x_5_mm/lte/molex/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).