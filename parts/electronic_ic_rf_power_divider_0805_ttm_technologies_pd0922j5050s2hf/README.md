# TTM Xinger PD0922J5050S2HF 50 &#x03A9; Wilkinson RF power divider, 950&#x2013;2150 MHz, 0805

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/rf/power_divider/0805/ttm_technologies/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8MH7VF`** or the three words **tackle earn zero**.






## Drawing and model handoff

- **assembly** — Maintain nearby 0603 isolation resistor, three ground returns and 50 &#x03A9; lines adjusted to stackup. Confirm mask expansion and line geometry on actual PCB.
- **board evidence** — RTK Facet L-Band Main U13 IC-16658, explicit manufacturer number. EAGLE R270 pads give 0.41 &#x00D7; 0.33 on 0.65 pitch and 0.9652 rows. 1/3/5 ground, 2 via C33 47 pF to RF_IN, 4 ZED_RF_IN and 6 NEO_RF_IN. R43 100 &#x03A9; 0603 bridges outputs.
- **dimensions** — 2.04 &#x00B1;0.10 &#x00D7; 1.29 &#x00B1;0.10 &#x00D7; 0.54 &#x00B1;0.05. 0.30 &#x00D7; 0.22 terminals on 0.65 pitch with 0.98 row spacing.
- **land pattern** — P4 test pattern with 0.41 &#x00D7; 0.33 lands, gaps 0.25 and 0.66 giving 0.66 pitch and 0.99 row spacing. Ground vias, RF tracks and resistor are board features.
- **marking** — P1 top and bottom drawings show a circular index at the middle of the pin 1 end with no text. Retain both markers.
- **model reference** — P1 and representative underside image. Pale substrate, six metal lands. Approximate corner radii, metal thickness and marker contrast.
- **orientation** — Top view with orientation dot at right. Pin 1 upper right, input 2 top centre. OUT1 lower left and OUT2 lower right. Mirror underside drawing horizontally.
- **package reference** — TTM Xinger 0805, six underside terminals on ceramic-filled PTFE per rev D pp1 and 4.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | TTM Technologies |
| OOMP ID | `electronic_ic_rf_power_divider_0805_ttm_technologies_pd0922j5050s2hf` |
| Type | IC |
| Package / style | 0805 |
| Outline | 2.04 &#x00D7; 1.29 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Amplitude balance max db | 0.3 |
| External resistor ohm | 100 |
| Frequency range mhz | 950&#x2013;2150 |
| Insertion loss max db | 0.8 |
| Isolation min db | 9 |
| Operating temperature c | &#x2212;55 to +140 |
| Phase balance max deg | 3 |
| Port impedance ohm | 50 |
| Power handling | 2 W at 85 &#x00B0;C, 1.2 W at 105 &#x00B0;C |
| Return loss min db | 10.4 |





## Engineering drawings


[![TTM Xinger PD0922J5050S2HF 50 &#x03A9; Wilkinson RF power divider, 950&#x2013;2150 MHz, 0805 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.54 mm |
| Length | 2.04 mm |
| Maximum Height | 0.59 mm |
| Row Spacing | 0.98 mm |
| Terminal Length | 0.22 mm |
| Terminal Pitch | 0.65 mm |
| Terminal Width | 0.3 mm |
| Width | 1.29 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PD0922J5050S2HF` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | passive |
| 2 | IN | passive |
| 3 | GND | passive |
| 4 | OUT1 | passive |
| 5 | GND | passive |
| 6 | OUT2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/ttm-technologies-inc/PD0922J5050S2HF/3069216)



TTM Technologies PD0922J5050S2HF rev D pp1 and 4. DigiKey 1173-1094-2-ND matches U13 exactly. External 100 &#x03A9; resistor required. Representative DigiKey image shows underside.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_rf_power_divider_0805_ttm_technologies_pd0922j5050s2hf)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `rf` |
| 4 | `power_divider` |
| 5 | `0805` |
| 14 | `ttm_technologies` |
| 15 | `pd0922j5050s2hf` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_rf_power_divider_0805_ttm_technologies_pd0922j5050s2hf.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_rf_power_divider_0805_ttm_technologies_pd0922j5050s2hf.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_rf_power_divider_0805_ttm_technologies_pd0922j5050s2hf)



[Browse this category](../../navigation/electronic/ic/rf/power_divider/0805/ttm_technologies/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).