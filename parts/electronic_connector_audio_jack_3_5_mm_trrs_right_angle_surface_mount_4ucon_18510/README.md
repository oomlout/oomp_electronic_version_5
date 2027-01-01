# 4UCON 18510 unswitched 3.5 mm TRRS right-angle surface-mount jack

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/audio_jack/3_5_mm/trrs/right_angle/surface_mount/4ucon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1XSP5L`** or the three words **coyote lounge garage**.






## Drawing and model handoff

- **assembly** — Hold substitution. Use physical land numbers, not the misleading EAGLE TIP name mapped to sleeve 1. Check channel routing, plug standard, actual collar clearance and 1.30 versus recommended 1.50 locator drill.
- **board evidence** — Rank 52. All eight Adafruit original 4UCONN_18510 packages match the four X positions, with &#x00D8;1.30 locator and narrower contact spans. Brain Craft HEADPHONE0 is HEADPHONE in EAGLE. FONA ties 2/3 to HP+ with 1 microphone and 4 return. Music Maker leaves 4 open. NeoTrellis uses 1 MIC_IN and 4 AGND. Brain Craft grounds both 1 and 4.
- **dimensions** — 12 &#x00B1;0.3 &#x00D7; 6.2 &#x00B1;0.3 &#x00D7; 4.1 &#x00B1;0.3 mm housing. &#x00D8;5 collar projects 2 &#x00B1;0.2. &#x00D8;3.6 &#x00B1;0.05 opening. Axis 2 &#x00B1;0.2 above PCB. &#x00D8;1.2 &#x00B1;0.1 post 0.50 &#x00B1;0.2 high. Terminal span 9.1 &#x00B1;0.5.
- **land pattern** — Component side. Origin at PCB edge on jack axis. +X inward, +Y down. 9.8 outer span gives centres Y +3.65 for S and R1, &#x2212;3.65 for T, &#x2212;3.20 for R2. &#x00D8;1.50 NPTH at (10.50, 0). Omit family pads 5/6. Check plug and collar clearance at edge, including 3.30 &#x00D7; 1.20 central edge detail.
- **marking** — No verified fixed text on the black PA10T housing. Omit text. Do not copy drawing callouts.
- **model reference** — B2 sheet 1. Nominal body, bushing, bore, locator and four contact exits. Contact forms, recesses and internal bore depth illustrative.
- **orientation** — Mouth at left. Sleeve S = 1, tip T = 2, ring next to tip R1 = 3 and ring next to sleeve R2 = 4. Recommended plug M/G/R/L from sleeve to tip. No detect switch.
- **package reference** — 4UCON 18510 B2, 439NH24801, 24 August 2023, sheet 1. Use the rightmost circuit, without shunts 5 and 6.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | 4UCON |
| OOMP ID | `electronic_connector_audio_jack_3_5_mm_trrs_right_angle_surface_mount_4ucon_18510` |
| Type | Connector |
| Package / style | audio jack |
| Outline | 14 &#x00D7; 9.1 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact resistance | 30 m&#x03A9; maximum initially, 50 m&#x03A9; maximum after test |
| Insertion extraction | 3&#x2013;30 N |
| Insulation | 100 M&#x03A9; minimum at DC 500 V |
| Operating temperature | &#x2212;20 to +70 &#x00B0;C |
| Rating | DC 30 V, 0.5 A |
| Withstand | AC 500 V |





## Engineering drawings


[![4UCON 18510 unswitched 3.5 mm TRRS right-angle surface-mount jack A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Original manufacturer drawing verified. The current 4UCON keyword search returns zero matches. Verify availability before ordering.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Axis Height | 2 mm |
| Body Height | 4.1 mm |
| Body Length | 12 mm |
| Body Width | 6.2 mm |
| Bore Diameter | 3.6 mm |
| Bushing Diameter | 5 mm |
| Bushing Length | 2 mm |
| Height | 5 mm |
| Length | 14 mm |
| Locator Diameter | 1.2 mm |
| Locator Height | 0.5 mm |
| Width | 9.1 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `18510` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| R1 | First_ring_3 | passive |
| R2 | Second_ring_4 | passive |
| S | Sleeve_1 | passive |
| T | Tip_2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](http://www.4uconnector.com/online/SearchPro.asp?FormName=ProSearch&FormAction=search&s_GroupNo=&sample=0&s_keyword=18510)



4UCON 18510 B2, 439NH24801, 24 August 2023, sheet 1. Use the rightmost circuit, without shunts 5 and 6.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_audio_jack_3_5_mm_trrs_right_angle_surface_mount_4ucon_18510)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `audio_jack` |
| 4 | `3_5_mm` |
| 5 | `trrs` |
| 6 | `right_angle` |
| 7 | `surface_mount` |
| 14 | `4ucon` |
| 15 | `18510` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_audio_jack_3_5_mm_trrs_right_angle_surface_mount_4ucon_18510.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_audio_jack_3_5_mm_trrs_right_angle_surface_mount_4ucon_18510.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_audio_jack_3_5_mm_trrs_right_angle_surface_mount_4ucon_18510)



[Browse this category](../../navigation/electronic/connector/audio_jack/3_5_mm/trrs/right_angle/surface_mount/4ucon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).