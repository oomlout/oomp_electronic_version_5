# Omron A6S-2101-H two-position surface-mount SPST DIP switch, flat actuator

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/dip_switch/surface_mount/spst_2_position/recessed_actuator/omron/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6U344S`** or the three words **quality mechanic copper**.






## Drawing and model handoff

- **assembly** — Candidate only. Verify housing clearance, sealed versus unsealed requirements, low-current contact suitability and switch settings before use. Do not wash this version.
- **board evidence** — Both Adafruit SW1s have 2.0 &#x00D7; 1.1 lands at 8.8 row centres, covering recommended copper. LTC4316 grounds both OFF ends. STEMMA Piezo Driver ties OFF to VIN and ON to EN1/EN2. Align by pad names.
- **dimensions** — 6.20 &#x00D7; 6.02 &#x00D7; 3.0 housing, minimum 0.70 standoff. Illustrate at 3.70 seated. 9.8 span, 1.10 lead width on 2.54 centres. Check actual mounted maximum.
- **land pattern** — KiCad Omron A6S-210x 1.5 &#x00D7; 1.1 pads spaced 8.90, 2.54 pitch per p.3. Use standard Switch SW_DIP_x02.
- **marking** — ON and digits 1 and 2 reproduced as separate pale geometry per DigiKey image and p.3. Both slides illustrated off.
- **model reference** — Omron p.3 custom flat sliders and formed leads. KiCad switch STEP 3.10 overall omits required clearance under 3 mm housing. Approximate openings and actuator travel.
- **orientation** — Rotate printed ON edge to right in KiCad. Pole 1 is top pair 1&#x2013;4. Pole 2 is bottom pair 2&#x2013;3. Each OFF pad and ON pad are the ends of a single switch.
- **package reference** — A6S-2101-H, flat actuator without tape. Two poles in tube format. See A6S-H pp.1 and 3.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Omron |
| OOMP ID | `electronic_switch_dip_switch_surface_mount_spst_2_position_recessed_actuator_omron_a6s_2101_h` |
| Type | Switch |
| Package / style | dip switch |
| Outline | 9.8 &#x00D7; 6.02 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact form | 2 independent latching SPST |
| Electrical life cycles min | 1000 |
| Initial contact resistance max milliohm | 200 |
| Minimum load | 10 &#x00B5;A at 3.5 V DC |
| Operating temperature | &#x2212;20 to +70 &#x00B0;C |
| Rated load | 25 mA at 24 V DC resistive |





## Engineering drawings


[![Omron A6S-2101-H two-position surface-mount SPST DIP switch, flat actuator A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 3.0 mm |
| Body Length | 6.2 mm |
| Height | 3.7 mm |
| Length | 9.8 mm |
| Minimum Clearance | 0.7 mm |
| Pitch | 2.54 mm |
| Width | 6.02 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `A6S-2101-H` |
| JLCPCB | [`C2733296`](https://jlcpcb.com/partdetail/C2733296) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | 1OFF | passive |
| 2 | 2OFF | passive |
| 3 | 2ON | passive |
| 4 | 1ON | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Omron A6S-H p.1 standard flat tube order, pp.2&#x2013;3 rating and mechanical diagram. C2733296. DigiKey A6S-2101-H photo. Proposed fit for generic two-pole positions.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_dip_switch_surface_mount_spst_2_position_recessed_actuator_omron_a6s_2101_h)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `dip_switch` |
| 4 | `surface_mount` |
| 5 | `spst_2_position` |
| 6 | `recessed_actuator` |
| 14 | `omron` |
| 15 | `a6s_2101_h` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_switch_dip_switch_surface_mount_spst_2_position_recessed_actuator_omron_a6s_2101_h.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_switch_dip_switch_surface_mount_spst_2_position_recessed_actuator_omron_a6s_2101_h.kicad_mod) |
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
| **Sw dip spstx02 slide omron a6s-210x w8.9mm p2.54mm** | — | [STEP](data/kicad_models/Button_Switch_SMD.3dshapes/SW_DIP_SPSTx02_Slide_Omron_A6S-210x_W8.9mm_P2.54mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_dip_switch_surface_mount_spst_2_position_recessed_actuator_omron_a6s_2101_h)



[Browse this category](../../navigation/electronic/switch/dip_switch/surface_mount/spst_2_position/recessed_actuator/omron/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).