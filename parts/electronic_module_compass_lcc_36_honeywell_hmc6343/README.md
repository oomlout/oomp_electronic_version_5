# Honeywell HMC6343 tilt-compensated three-axis digital compass LCC-36

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/compass/lcc_36/honeywell/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8S1B7E`** or the three words **thought unfair skill**.






## Drawing and model handoff

- **assembly** — Keep magnetic parts and high current traces away. Bypass with 1 &#x00B5;F. Verify jumper-enabled 10k pull-ups and calibrate after assembly.
- **board evidence** — SEN-12916 U1 pins 3/11/21 on 3V3, 25/29 ground, 32 and 36 SCL/SDA, 22 and 35 linked as p. 6. Pins 23/24 are X OFF on p. 3 and NC on p. 4. Leave open with other offset pins.
- **dimensions** — 9 mm square at 0.8 pitch. Height 1.73&#x2013;2.02. 0.34 &#x00D7; 0.57 contacts inset 0.10.
- **land pattern** — Host LCC36 copper 1.0 &#x00D7; 0.42 centred &#x00B1;4.4 at 0.8 pitch. p. 5 underside dimensions describe terminals. 100 percent paste per stencil note.
- **marking** — SparkFun README hmc6343_angled.jpg shows HONEYWELL over HMC6343 with dot upper left. Omit four date digits. PDF p. 5 underside only.
- **model reference** — Honeywell nominal outline and pad layout, illustrative substrate split, edge finish, index and font.
- **orientation** — Pin 1 top left with print upright. Reflect lower-left pin 1 in underside photo vertically into top view.
- **package reference** — Order HMC6343 in tubes per p. 13. A is the SparkFun EAGLE variant. Page 5 caption says 32 but photo shows nine contacts per side and pp. 3&#x2013;4 number 1 through 36.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Honeywell |
| OOMP ID | `electronic_module_compass_lcc_36_honeywell_hmc6343` |
| Type | Module |
| Package / style | compass |
| Outline | 9.0 &#x00D7; 9.0 mm |
| Documented pins | 36 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Heading resolution | 0.1 degree |
| Interface | I2C, 7-bit 0x19 default |
| Power up | Wait at least 500 ms |
| Supply | 2.7&#x2013;3.6 V |





## Engineering drawings


[![Honeywell HMC6343 tilt-compensated three-axis digital compass LCC-36 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.87 mm |
| Lead Pitch | 0.8 mm |
| Length | 9.0 mm |
| Maximum Height | 2.02 mm |
| Minimum Height | 1.73 mm |
| Terminal Length | 0.57 mm |
| Terminal Width | 0.34 mm |
| Width | 9.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `HMC6343` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC | no_connect |
| 2 | NC | no_connect |
| 3 | VDD1 | power_in |
| 4 | NC | no_connect |
| 5 | NC | no_connect |
| 6 | NC | no_connect |
| 7 | NC | no_connect |
| 8 | NC | no_connect |
| 9 | NC | no_connect |
| 10 | NC | no_connect |
| 11 | VDD3 | power_in |
| 12 | NC | no_connect |
| 13 | NC | no_connect |
| 14 | NC | no_connect |
| 15 | Z_OFF- | passive |
| 16 | Z_OFF+ | passive |
| 17 | NC | no_connect |
| 18 | NC | no_connect |
| 19 | Y_OFF- | passive |
| 20 | Y_OFF+ | passive |
| 21 | VDD2 | power_in |
| 22 | CS | input |
| 23 | X_OFF- | passive |
| 24 | X_OFF+ | passive |
| 25 | GND2 | power_in |
| 26 | NC | no_connect |
| 27 | NC | no_connect |
| 28 | NC | no_connect |
| 29 | GND1 | power_in |
| 30 | NC | no_connect |
| 31 | NC | no_connect |
| 32 | SCK/SCL | input |
| 33 | NC | no_connect |
| 34 | NC | no_connect |
| 35 | CS_CTRL | output |
| 36 | SDA | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/products/12916)



Honeywell HMC6343 pp. 2&#x2013;6 and 13. SparkFun SEN-12916 photo.jpg and v13 schematic.pdf in queue/301_600/evidence/554/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_compass_lcc_36_honeywell_hmc6343)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `compass` |
| 4 | `lcc_36` |
| 14 | `honeywell` |
| 15 | `hmc6343` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_compass_lcc_36_honeywell_hmc6343.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_compass_lcc_36_honeywell_hmc6343.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_compass_lcc_36_honeywell_hmc6343)



[Browse this category](../../navigation/electronic/module/compass/lcc_36/honeywell/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).