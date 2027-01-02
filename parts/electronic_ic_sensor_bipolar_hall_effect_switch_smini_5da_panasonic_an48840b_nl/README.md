# Panasonic AN48840B-NL bipolar Hall switch, SMINI-5DA

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/bipolar_hall_effect_switch/smini_5da/panasonic/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8TORUY`** or the three words **timber fetch quote**.






## Drawing and model handoff

- **assembly** — Candidate only for 2.5&#x2013;3.5 V. Do not run at the guide&#x2019;s 5 V example or 5.25 V limit. Verify actual sensor revision, logic levels and magnet gap. Avoid excessive screw torque.
- **board evidence** — Blackberry Trackballer U1&#x2013;4 IC-09214 all match. Pin 5 UP, DWN, LFT, RHT respectively, 4 VCC, 2 GND. SparkFun links AN48840B but also suggests 5 V. Exact as-built suffix and rail unconfirmed.
- **dimensions** — 2.00 &#x00D7; 1.65 moulding, 2.10 across flat leads, 0.80 nominal height. 0.65 pitch. Sensing depth 0.31 reference.
- **land pattern** — Use inspected SparkFun pattern with 0.40 &#x00D7; 0.75 lands at y &#x00B1;0.825. Nominal contact from 0.73 to 1.05 fits inside 0.45 to 1.2. Manufacturer page gives outline only.
- **marking** — DigiKey representative SMINI image has no legible legend. No verified device code. Blank illustrative top only.
- **model reference** — Drawing-based flat pads and tapered encapsulation. Nominal height, simplified terminal roots and mould draft.
- **orientation** — Pin 1 lower left viewed from above. Pin 4 supply upper right, 5 OUT upper left. Leave 1 and 3 isolated.
- **package reference** — Panasonic SMINI-5DA flat leads, p.1 outline, p.3 active area. SparkFun SC70 library name is generic.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Panasonic |
| OOMP ID | `electronic_ic_sensor_bipolar_hall_effect_switch_smini_5da_panasonic_an48840b_nl` |
| Type | IC |
| Package / style | smini 5da |
| Outline | 2.0 &#x00D7; 2.1 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Absolute maximum supply v | 5 |
| Average supply current typ ua at 3v | 56 |
| Output | Push-pull CMOS, south field switches low, north field switches high |
| Sampling period typ us at 3v | 670 |
| Supply max v | 3.5 |
| Supply min v | 2.5 |
| Thresholds | 0.5 to 6 mT operate, &#x2212;6 to &#x2212;0.5 mT release at 2.5 or 3 V, 25 &#x00B0;C per p.2 |





## Engineering drawings


[![Panasonic AN48840B-NL bipolar Hall switch, SMINI-5DA A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 1.65 mm |
| Hall Element Depth | 0.31 mm |
| Height | 0.8 mm |
| Lead Length | 0.32 mm |
| Lead Pitch | 0.65 mm |
| Lead Width | 0.22 mm |
| Length | 2.0 mm |
| Width | 2.1 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AN48840B-NL` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC | no_connect |
| 2 | GND | power_in |
| 3 | NC | no_connect |
| 4 | VCC | power_in |
| 5 | OUT | output |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.at/en/products/detail/panasonic-industry/AN48840B-NL/1017731)



Panasonic SPC00018BEB March 2009 pp.1&#x2013;3. Obsolete -NL ordering code from DigiKey. SparkFun hookup guide links matching AN48840B sheet pp.36&#x2013;39. Both sheets recommend 2.5&#x2013;3.5 V only.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_bipolar_hall_effect_switch_smini_5da_panasonic_an48840b_nl)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `bipolar_hall_effect_switch` |
| 5 | `smini_5da` |
| 14 | `panasonic` |
| 15 | `an48840b_nl` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_bipolar_hall_effect_switch_smini_5da_panasonic_an48840b_nl.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_bipolar_hall_effect_switch_smini_5da_panasonic_an48840b_nl.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_bipolar_hall_effect_switch_smini_5da_panasonic_an48840b_nl)



[Browse this category](../../navigation/electronic/ic/sensor/bipolar_hall_effect_switch/smini_5da/panasonic/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).