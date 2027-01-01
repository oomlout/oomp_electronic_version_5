# Kycon STX-3100-5N 3.5 mm right-angle TRS jack with switched tip and ring

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/audio_jack/3_5_mm/trs/dual_switch/right_angle/kycon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5IFCZG`** or the three words **minute borrow tooth**.






## Drawing and model handoff

- **assembly** — Check post fit before assembly. All three boards use 1.5 mm holes for terminals and posts and rear offsets &#x00B1;2.4 and &#x00B1;5.1 from axis. Confirm edge overhang, mounting side, tip/ring and MIDI polarity with inserted plug.
- **board evidence** — Adafruit Brain Machine X1 grounds sleeve, MIDI FeatherWing X1 floats it and X2 grounds it. All bridge 2&#x2013;3 and 4&#x2013;5. MIDI boards mount mirrored. Library names Kycon STX3100 among possible sources. Exact fitted order unconfirmed.
- **dimensions** — 10.6 &#x00D7; 12 &#x00D7; 9.5 mm body. Nose &#x00D8;6 &#x00D7; 3.5 mm, bore &#x00D8;3.6. Axis 5 above seating plane and 4.5 below top. Terminals project 3.5 mm.
- **land pattern** — Kycon bottom pattern transformed to top. Sleeve at (3,0), four contacts at X8, Y &#x00B1;2.5 and &#x00B1;5. Five 1.30 mm plated drills and three 1.60 mm NPTH. Match by function to legacy numbers.
- **marking** — DigiKey front thumbnail shows no readable legend. Drawing specifies none. Leave blank, other faces unverified.
- **model reference** — Drawing p1 front and side views with DigiKey reference image. Kinked tails, reliefs, three posts and top recesses approximate. No internal spring detail.
- **orientation** — Mirror bottom layout across plug axis for top view. Opening faces left. S=1. Rear row from top to bottom R=2, RN=3, TN=4, T=5. Normally closed pairs 2&#x2013;3 and 5&#x2013;4.
- **package reference** — STX-3100-5N horizontal 3.5 mm stereo jack, nickel brass bushing, black 30% glass-filled PBT, tin switching contacts.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Kycon |
| OOMP ID | `electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_kycon_stx_3100_5n` |
| Type | Connector |
| Package / style | audio jack |
| Outline | 14.1 &#x00D7; 12.0 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact resistance | 30 m&#x03A9; max before test, 60 m&#x03A9; max after durability test |
| Current rating a | 0.3 |
| Durability cycles | 5000 |
| Insulation | Over 100 M&#x03A9; at 250 V DC |
| Operating temperature | &#x2212;25 to +80 &#x00B0;C |
| Voltage rating | 16 V DC |





## Engineering drawings


[![Kycon STX-3100-5N 3.5 mm right-angle TRS jack with switched tip and ring A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Axis Height | 5.0 mm |
| Body Height | 9.5 mm |
| Body Length | 10.6 mm |
| Bore Diameter | 3.6 mm |
| Bushing Diameter | 6.0 mm |
| Bushing Length | 3.5 mm |
| Height | 13.0 mm |
| Length | 14.1 mm |
| Tail Length | 3.5 mm |
| Width | 12.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `STX-3100-5N` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| R | Ring_2 | passive |
| RN | Ring_NC_3 | passive |
| S | Sleeve_1 | passive |
| T | Tip_5 | passive |
| TN | Tip_NC_4 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/kycon-inc/STX-3100-5N/9990112)



Kycon drawing STX-3100-5N rev A5 dated 2011-07-14 via Adafruit. DigiKey 9990112 photo in queue/601_1100/evidence/670/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_kycon_stx_3100_5n)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `audio_jack` |
| 4 | `3_5_mm` |
| 5 | `trs` |
| 6 | `dual_switch` |
| 7 | `right_angle` |
| 14 | `kycon` |
| 15 | `stx_3100_5n` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_kycon_stx_3100_5n.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_kycon_stx_3100_5n.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_kycon_stx_3100_5n)



[Browse this category](../../navigation/electronic/connector/audio_jack/3_5_mm/trs/dual_switch/right_angle/kycon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).