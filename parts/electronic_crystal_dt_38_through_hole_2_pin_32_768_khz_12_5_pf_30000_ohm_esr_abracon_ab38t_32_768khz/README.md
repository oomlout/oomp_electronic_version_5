# Abracon AB38T-32.768KHZ 32.768 kHz 12.5 pF cylindrical watch crystal, horizontal fit

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/crystal/dt_38/through_hole/2_pin/32_768_khz/12_5_pf/30000_ohm_esr/abracon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9AZDRJ`** or the three words **unveil stay vote**.






## Drawing and model handoff

- **assembly** — DS1307 p. 7 calls for 12.5 pF and &#x2264;45 k&#x03A9;. Verify MONOCHRON routing. Exclude TIMESQUARE DS1337, 6 pF per p. 6. Confirm available case envelope and load before fitting. Support leads during forming. Abracon recommends upright dip soldering. Avoid heating the can and limit hand soldering to 380 &#x00B0;C for 3 s.
- **board evidence** — Four Q1 positions have 2.54 pitch, &#x00D8;0.8128 drills. DS1307 breakout and TIMESQUARE XML silk ends 9.906 mm away. DS1307 breakout, Data Logger and MONOCHRON use &#x00D8;1.3208 lands. Both binary boards identify DS1307. MONOCHRON conversion leaves Q1.2 open.
- **dimensions** — Use worst-case &#x00D8;3.2 &#x00D7; 8.3 mm case. Wire length &#x2265;8, &#x00D8;0.34 &#x00B1;0.2, pitch 0.8 &#x00B1;0.3. Display spans 3.20 X &#x00D7; 10.97 Y &#x00D7; 5.70 Z including illustrative formed and trimmed leads.
- **land pattern** — Custom horizontal assembly with 2.54 pitch, &#x00D8;0.81 holes, &#x00D8;1.65 lands. Allow 2.5 mm from hole line to seal, 10.8 mm to far end. KiCad C38-LF uses 1.9 pitch. Check bend tooling and clearance.
- **marking** — No readable text in C194002 photograph. AB38T is shown on the datasheet header icon only. Omit lettering, other face unknown.
- **model reference** — Page 2 maximum outline and stock photograph. Seal and rim details, lead spread, bend and 2.5 mm tails below PCB illustrative. No case solder.
- **orientation** — Nonpolar, hole 1 left and 2 right. Body runs up the page from the holes in the top-view PCB drawing. No case terminal.
- **package reference** — AB38T with standard load, temperature and tolerance. Bare cylindrical two-wire part. Horizontal forming is a board assembly operation.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Abracon |
| OOMP ID | `electronic_crystal_dt_38_through_hole_2_pin_32_768_khz_12_5_pf_30000_ohm_esr_abracon_ab38t_32_768khz` |
| Type | Crystal |
| Package / style | dt 38 |
| Outline | 3.2 &#x00D7; 10.97 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Aging | &#x00B1;3 ppm first year at 25 &#x00B0;C |
| Drive level | 1 &#x00B5;W maximum |
| Equivalent series resistance | 30 k&#x03A9; maximum |
| Frequency | 32.768 kHz |
| Frequency tolerance | &#x00B1;20 ppm at 25 &#x00B0;C |
| Load capacitance | 12.5 pF |
| Operating temperature | &#x2212;10 to +60 &#x00B0;C |
| Shunt capacitance | 1.60 pF typical |





## Engineering drawings


[![Abracon AB38T-32.768KHZ 32.768 kHz 12.5 pF cylindrical watch crystal, horizontal fit A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length Max | 8.3 mm |
| Case Setback | 2.5 mm |
| Diameter Max | 3.2 mm |
| Formed Pitch | 2.54 mm |
| Height | 5.7 mm |
| Lead Length Min | 8.0 mm |
| Lead Pitch | 0.8 mm |
| Length | 3.2 mm |
| Trimmed Tail | 2.5 mm |
| Width | 10.97 mm |
| Wire Diameter | 0.34 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AB38T-32.768KHZ` |
| JLCPCB | [`C194002`](https://jlcpcb.com/partdetail/C194002) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | XTAL1 | passive |
| 2 | XTAL2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Abracon AB38T revised 1.4.2021. Page 1 standard options, p. 2 outline and handling. LCSC C194002 product image. Horizontal formed assembly based on TC38H board holes. No factory bend specified.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_crystal_dt_38_through_hole_2_pin_32_768_khz_12_5_pf_30000_ohm_esr_abracon_ab38t_32_768khz)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `crystal` |
| 3 | `dt_38` |
| 4 | `through_hole` |
| 5 | `2_pin` |
| 6 | `32_768_khz` |
| 7 | `12_5_pf` |
| 8 | `30000_ohm_esr` |
| 14 | `abracon` |
| 15 | `ab38t_32_768khz` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_crystal_dt_38_through_hole_2_pin_32_768_khz_12_5_pf_30000_ohm_esr_abracon_ab38t_32_768khz.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_crystal_dt_38_through_hole_2_pin_32_768_khz_12_5_pf_30000_ohm_esr_abracon_ab38t_32_768khz.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_crystal_dt_38_through_hole_2_pin_32_768_khz_12_5_pf_30000_ohm_esr_abracon_ab38t_32_768khz)



[Browse this category](../../navigation/electronic/crystal/dt_38/through_hole/2_pin/32_768_khz/12_5_pf/30000_ohm_esr/abracon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).