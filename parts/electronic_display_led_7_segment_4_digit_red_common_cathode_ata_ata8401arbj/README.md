# ATA8401ARBJ 20.4 mm red four-digit common-cathode 7-segment LED display

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/led_7_segment/4_digit/red/common_cathode/ata/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6NL1JG`** or the three words **pride lion small**.






## Drawing and model handoff

- **assembly** — Confirm order, colour and cathode drive before fitting. OpenSegment centres each row 0.205 mm inward, exceeding nominal 0.20 radial play. Test fit or adjust drilling. Verify multiplex current and firmware polarity for Serial 7 Segment.
- **board evidence** — OpenSegment U3 MR0 underneath, Q9&#x2013;12 low-side MMBT2222 select cathodes, rows 21.59. Serial 7 Segment U$1 standard orientation rows 21.9964, direct MCU DIG lines and 100 &#x03A9; segment resistors. Both pin sequences match.
- **dimensions** — 71.60 &#x00D7; 25.70 &#x00D7; 8.50 body with &#x00D8;0.50 leads projecting 13.00. 20.4 mm digits on 17.96 pitch with 8&#x00B0; lean.
- **land pattern** — 2 &#x00D7; 6 on 2.54 pitch, nominal row spacing 22.00 per p.3. 1.88 land and 0.90 drill based on both SparkFun board files.
- **marking** — Four slanted digits with four decimal points. No colon. COM-11405 photos show a side stamp reading ATA8041AB, different from ATA8401ARBJ on the drawing. Omit unresolved side print.
- **model reference** — Use p.3 dimensions. SparkFun photos for black face, diffusers and white shell only. Standoffs, lens profiles, face thickness and edge breaks illustrative.
- **orientation** — Pin 1 lower left facing digits. Cathodes DIG1&#x2013;4 on 12,9,8,6. A to G anodes at 11,7,4,2,1,10,5 and DP at 3.
- **package reference** — ATA8401ARBJ 12-pin through-hole LED display. Mechanical outline and circuit p.3.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Shenzhen Aiteai Technology (&#x6DF1;&#x5733;&#x5E02;&#x827E;&#x7279;&#x827E;&#x79D1;&#x6280;&#x6709;&#x9650;&#x516C;&#x53F8;) |
| OOMP ID | `electronic_display_led_7_segment_4_digit_red_common_cathode_ata_ata8401arbj` |
| Type | Display |
| Package / style | led 7 segment |
| Outline | 71.6 &#x00D7; 25.7 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Colour | Red |
| Configuration | 4 multiplexed common cathodes, shared A&#x2013;G and decimal anodes |
| Derating | Observe 60% working current guidance and derate above 25 &#x00B0;C per p.2 |
| Max continuous forward current ma | 20 |
| Operating temperature | &#x2212;20 to +65 &#x00B0;C |
| Typical forward voltage v at 10ma | 1.9 |
| Typical peak wavelength nm | 638 |





## Engineering drawings


[![ATA8401ARBJ 20.4 mm red four-digit common-cathode 7-segment LED display A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 8.5 mm |
| Digit Height | 20.4 mm |
| Digit Pitch | 17.96 mm |
| Height | 21.5 mm |
| Lead Diameter | 0.5 mm |
| Lead Extension | 13.0 mm |
| Length | 71.6 mm |
| Pitch | 2.54 mm |
| Row Spacing | 22.0 mm |
| Width | 25.7 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ATA8401ARBJ` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | E_A | passive |
| 2 | D_A | passive |
| 3 | DP_A | passive |
| 4 | C_A | passive |
| 5 | G_A | passive |
| 6 | DIG4_K | passive |
| 7 | B_A | passive |
| 8 | DIG3_K | passive |
| 9 | DIG2_K | passive |
| 10 | F_A | passive |
| 11 | A_A | passive |
| 12 | DIG1_K | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/7-segment-display-20mm-red.html)



ATA sample specification dated 2009-09-10 via SparkFun COM-11405. Rendered PDF pp.1&#x2013;2 show ATA8401ARBJ despite hidden trailing characters in text extraction. Ratings p.2 and outline and circuit p.3. Exact drawing candidate for generic board references.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_led_7_segment_4_digit_red_common_cathode_ata_ata8401arbj)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `led_7_segment` |
| 4 | `4_digit` |
| 5 | `red` |
| 6 | `common_cathode` |
| 14 | `ata` |
| 15 | `ata8401arbj` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_led_7_segment_4_digit_red_common_cathode_ata_ata8401arbj.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_led_7_segment_4_digit_red_common_cathode_ata_ata8401arbj.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_led_7_segment_4_digit_red_common_cathode_ata_ata8401arbj)



[Browse this category](../../navigation/electronic/display/led_7_segment/4_digit/red/common_cathode/ata/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).