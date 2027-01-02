# SparkFun COM-10860 right-angle SMD slide switch, SPDT

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/slide/surface_mount/spdt/sparkfun/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7SPD3U`** or the three words **sick rebel sorry**.






## Drawing and model handoff

- **assembly** — Hold all for overlay. Confirm side, contact handedness and connectivity, lever option, edge access and voltage/current including battery peaks. Check 6.3 anchor gap interpretation against stock. Leave solder tabs electrically isolated.
- **board evidence** — Seven SWCH-10651 sites. SAMD21 explicitly cites COM-10860 and SLIDE.pdf. Five SPST-named layouts put common at X &#x2212;0.75 with different anchors. Edison and IOIO KPS-1290 have common at +0.75 but Y &#x2212;2.25 and anchors at X &#x00B1;4.15. Unused throws explain SPST applications.
- **dimensions** — 6.7 &#x00D7; 2.6 body, 1.4 above PCB, &#x00D8;0.8 &#x00D7; 0.5 pegs 3 apart. Actuator 1.3 wide, projection and travel each 1.5. Overall 7.7 &#x00D7; 5.0 &#x00D7; 1.9 including pegs. General tolerance &#x00B1;0.3 mm.
- **land pattern** — Three 0.7 &#x00D7; 1.5 lands at X &#x2212;2.25, +0.75, +2.25 and Y &#x2212;1.75. Four isolated 1 &#x00D7; 0.8 anchors at X &#x00B1;3.65 and Y &#x00B1;1.1 using 6.3 and 1.4 inner gaps. &#x00D8;0.9 NPTH pair on 3 pitch. Fab envelope includes slider.
- **marking** — SparkFun 10860-01 and gallery image 2 show plain metal top and black slider. No lettering visible. Leave blank. Underside unverified.
- **model reference** — Drawing p. 1 with metal wrap and clipped corners from photo. L = 1.1 mm illustrated, 0.4 mm alternate unconfirmed. Folds and hidden mechanism simplified.
- **orientation** — Top view, slider toward viewer. Terminal 1 isolated at left, 2 common and 3 paired at right. Drawing shows 2&#x2013;3 closed in right position.
- **package reference** — On Shine KPS-1290 right-angle SMD, sold as SparkFun COM-10860. No substitution by similar Alps or Shouhan outline.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | SparkFun |
| OOMP ID | `electronic_switch_slide_surface_mount_spdt_sparkfun_com_10860` |
| Type | Switch |
| Package / style | slide |
| Outline | 7.7 &#x00D7; 5.0 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact form | SPDT, two positions, pin 2 common |
| Contact resistance | 70 m&#x03A9; maximum |
| Life | 10000 cycles |
| Operating force | 150 &#x00B1;100 gf |
| Rating | 300 mA at 4 V DC |





## Engineering drawings


[![SparkFun COM-10860 right-angle SMD slide switch, SPDT A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Actuator Projection | 1.5 mm |
| Actuator Width | 1.3 mm |
| Body Length | 6.7 mm |
| Body Width | 2.6 mm |
| Height | 1.9 mm |
| Installed Height | 1.4 mm |
| Length | 7.7 mm |
| Peg Depth | 0.5 mm |
| Peg Diameter | 0.8 mm |
| Peg Pitch | 3 mm |
| Travel | 1.5 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `COM-10860` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Throw 1 | passive |
| 2 | Common | passive |
| 3 | Throw 2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/surface-mount-right-angle-switch.html)



SparkFun COM-10860 links On Shine Enterprise KPS-1290 slide switch drawing, SLIDE.pdf p. 1. Retain the supplier SKU as the drawing lists two actuator thickness options.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_slide_surface_mount_spdt_sparkfun_com_10860)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `slide` |
| 4 | `surface_mount` |
| 5 | `spdt` |
| 14 | `sparkfun` |
| 15 | `com_10860` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_switch_slide_surface_mount_spdt_sparkfun_com_10860.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_switch_slide_surface_mount_spdt_sparkfun_com_10860.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_slide_surface_mount_spdt_sparkfun_com_10860)



[Browse this category](../../navigation/electronic/switch/slide/surface_mount/spdt/sparkfun/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).