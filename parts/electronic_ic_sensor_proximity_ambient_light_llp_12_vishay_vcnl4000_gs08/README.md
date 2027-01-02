# Vishay VCNL4000-GS08 I&#x00B2;C proximity and ambient light sensor with IR emitter

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/proximity_ambient_light/llp_12/vishay/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5101UP`** or the three words **liar swing memory**.






## Drawing and model handoff

- **assembly** — Keep cathode nodes 2/3 open per board and internal driver. No trace on 8&#x2013;11. Verify cover aperture, emitter isolation, bus pull-ups and availability.
- **board evidence** — Rank 391. Both route 1 to IR supply, 4 SDA, 5 SCL, 6/12 GND, 7 3.3 V. One uses 0.20 rather than 0.175 offset on 12. Verify IR rail and tape suffix.
- **dimensions** — 3.95 &#x00D7; 3.95 &#x00D7; 0.75 mm. Die body 0.60 mm plus 0.15 mm optical windows.
- **land pattern** — P. 11 recommended. Two rows of five 0.35 &#x00D7; 0.805 lands on 0.75 pitch. 6 and 12 are 0.805 &#x00D7; 0.40 shifted 0.715 and 0.175 below centre.
- **marking** — P. 1 photograph shows faint VCNL prefix. Illustrate prefix only, rotated to drawing view. Remaining characters unresolved.
- **model reference** — Optical centres per p. 11. Lenses, lower termination extent, encapsulation and laser contrast approximate.
- **orientation** — Page 11 top view. Pin 1 lower left IR anode, 6 right ground and 12 left ground. IR source lower left, proximity sensor upper left and ambient detector upper right.
- **package reference** — VCNL4000 LLP, 12 lands including four isolated solder pads.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Vishay |
| OOMP ID | `electronic_ic_sensor_proximity_ambient_light_llp_12_vishay_vcnl4000_gs08` |
| Type | IC |
| Package / style | llp 12 |
| Outline | 3.95 &#x00D7; 3.95 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Function | 16-bit ambient light and proximity |
| Interface | I&#x00B2;C high level 1.7&#x2013;5 V |
| Supply | VDD 2.5&#x2013;3.6 V, IR anode 2.5&#x2013;5 V |
| Temperature | -25 to +85 &#x00B0;C |





## Engineering drawings


[![Vishay VCNL4000-GS08 I&#x00B2;C proximity and ambient light sensor with IR emitter A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.75 mm |
| Lead Pitch | 0.75 mm |
| Length | 3.95 mm |
| Width | 3.95 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `VCNL4000-GS08` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | IR_A | power_in |
| 2 | IR_K | passive |
| 3 | IR_K | passive |
| 4 | SDA | bidirectional |
| 5 | SCL | input |
| 6 | GND | power_in |
| 7 | VDD | power_in |
| 8 | NC | no_connect |
| 9 | NC | no_connect |
| 10 | NC | no_connect |
| 11 | NC | no_connect |
| 12 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.alldatasheet.com/datasheet-pdf/pdf/425013/VISHAY/VCNL4000-GS08.html)



Vishay 83798 Rev 1.8, 10 May 2012. Photo and numbering p. 1, order and limits p. 2, internal IRED p. 3, drawing 6.550-5302.01-4 on p. 11. GS08 MOQ 1800, exclude GS18.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_proximity_ambient_light_llp_12_vishay_vcnl4000_gs08)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `proximity_ambient_light` |
| 5 | `llp_12` |
| 14 | `vishay` |
| 15 | `vcnl4000_gs08` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_proximity_ambient_light_llp_12_vishay_vcnl4000_gs08.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_proximity_ambient_light_llp_12_vishay_vcnl4000_gs08.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_proximity_ambient_light_llp_12_vishay_vcnl4000_gs08)



[Browse this category](../../navigation/electronic/ic/sensor/proximity_ambient_light/llp_12/vishay/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).