# CUI CEM-1203(42) 12 mm through-hole passive magnetic buzzer, 2048 Hz

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/buzzer/magnetic/passive/through_hole/12_mm/2048_hz/cui/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9N0L4G`** or the three words **warfare fruit decade**.






## Drawing and model handoff

- **assembly** — Check GPIO current, ISP loading, flyback protection and actual waveform before driving. CUI p. 2 shows transistor and clamp diode. No wave solder per p. 3. Verify lead fit and kit mask separately.
- **board evidence** — COMP-08253. Binary Blaster SG1 positive via S2 to AVR 12, negative grounded. Simon Tilts positive to MISO 18 and negative switched to SCK 19. Both guides link product 7950, see guides.json.
- **dimensions** — &#x00D8;12 &#x00D7; 8.5 high, &#x00D8;2.3 port, &#x00D8;0.6 &#x00B1;0.1 leads on 6.5 centres extending 5.5 mm. General tolerance &#x00B1;0.5 mm.
- **land pattern** — Both SG1 sites have &#x00D8;0.90 drills with &#x00D8;1.8796 copper. Reproduce centres with ordinary plated pads and right polarity dot. Original kits use custom solder-side openings and tent the top.
- **marking** — Model carries p. 2 curved CEM-1203(42), CUI and positive indicator as geometry. Omit uncertain trailing character. Kit photo shows curved print. Current store photo shows side print, use only as finish reference.
- **model reference** — Drawing p. 2 nominal envelope including leads. Recess depth, port interior, seam depth, letter shapes and ink colour illustrative.
- **orientation** — Rotate p. 2 port view 90&#x00B0; CCW for footprint. Positive lead on right at +3.25 X. Negative on left.
- **package reference** — CUI CEM-1203(42) black PPO, two gold plated wires, 1.4 g.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | CUI Inc. |
| OOMP ID | `electronic_buzzer_magnetic_passive_through_hole_12_mm_2048_hz_cui_cem_1203_42` |
| Type | Buzzer |
| Package / style | magnetic |
| Outline | &#x00D8;12.00 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Coil resistance | 42 &#x00B1;6.3 &#x03A9; |
| Drive | Externally driven, 2048 Hz 50% square wave, 3.5 V zero to peak rated, 3 to 5 V zero to peak operating |
| Mean current | 35 mA max at rated drive |
| Operating temperature | &#x2212;20 to +60 &#x00B0;C |
| Sound pressure | 85 dBA min, 95 dBA typical at 10 cm at rated drive |





## Engineering drawings


[![CUI CEM-1203(42) 12 mm through-hole passive magnetic buzzer, 2048 Hz A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 8.5 mm |
| Height | 14.0 mm |
| Lead Diameter | 0.6 mm |
| Lead Length | 5.5 mm |
| Length | 12.0 mm |
| Pitch | 6.5 mm |
| Port Diameter | 2.3 mm |
| Width | 12.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CEM-1203(42)` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | + | passive |
| 2 | - | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/mini-speaker-pc-mount-12mm-2-048khz.html)



CUI Inc. 8/11/2006 pp. 1&#x2013;3 via SparkFun COM-07950. Both assembly guides link the buzzer to product 7950. Historical drawing variant, exact kit production lot unconfirmed.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_buzzer_magnetic_passive_through_hole_12_mm_2048_hz_cui_cem_1203_42)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `buzzer` |
| 3 | `magnetic` |
| 4 | `passive` |
| 5 | `through_hole` |
| 6 | `12_mm` |
| 7 | `2048_hz` |
| 14 | `cui` |
| 15 | `cem_1203_42` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_buzzer_magnetic_passive_through_hole_12_mm_2048_hz_cui_cem_1203_42.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_buzzer_magnetic_passive_through_hole_12_mm_2048_hz_cui_cem_1203_42.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_buzzer_magnetic_passive_through_hole_12_mm_2048_hz_cui_cem_1203_42)



[Browse this category](../../navigation/electronic/buzzer/magnetic/passive/through_hole/12_mm/2048_hz/cui/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).