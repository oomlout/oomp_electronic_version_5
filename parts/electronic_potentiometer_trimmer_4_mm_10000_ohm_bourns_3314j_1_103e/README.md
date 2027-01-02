# Bourns 3314J-1-103E 10 k&#x03A9; single-turn cermet trimmer, top adjustment

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/potentiometer/trimmer/4_mm/10000_ohm/bourns/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5KETON`** or the three words **modify half cat**.






## Drawing and model handoff

- **assembly** — Check land overlap, clearance for adjustment, tolerance and the direction of increasing current or contrast on each board. Verify safe motor current before energising. Single-slot E order is a candidate.
- **board evidence** — Six Adafruit RTRIM3314J sites. Original EAGLE files all have pad 1 lower right, pad 3 lower left and wiper 2 above. End centres &#x00B1;1.20 instead of &#x00B1;1.15, wiper Y &#x2212;1.90 instead of &#x2212;2.00. Pin 3 grounded on A4988 and two LCD sites, pin 1 grounded on audio, STSPIN220 and TMC2209.
- **dimensions** — 4.5 mm square housing, 5.0 over J leads, 2.55 tall. Terminal widths 0.80 and 1.30. Adjustment slot 2.45 x 0.51 x 0.51.
- **land pattern** — P. 1 pads centred at (1.15,2), (0,-2), (-1.15,2). Ends 1.30 x 2, wiper 2 square. KiCad Potentiometer_Bourns_3314J_Vertical swaps ends after 180 degree rotation. Use custom.
- **marking** — Bourns p. 2 marking specification and p. 6 resistance table confirm 103 at 10 k&#x03A9;. LCSC C36376 adjustment-side photo shows 103 lower left with wiper above. Exclude brand graphic and changing date characters.
- **model reference** — Drawing pp. 1&#x2013;2. Single slot with circular recesses. KiCad 3314J STEP confirms 4.5 x 5 and single slot, its wiper is at bottom. Formed leads, lid clips, materials and index marks illustrative. Light housing and cream rotor from C36376 photos.
- **orientation** — P. 1 top view. Wiper 2 at top, 3 lower left, 1 lower right. Clockwise moves toward 3 per p. 4.
- **package reference** — 3314J-1 standard top marking. MSL 1.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Bourns |
| OOMP ID | `electronic_potentiometer_trimmer_4_mm_10000_ohm_bourns_3314j_1_103e` |
| Type | Potentiometer |
| Package / style | trimmer |
| Outline | 4.5 &#x00D7; 5.0 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Adjustment | 210&#x00B0; electrical, 240&#x00B0; mechanical |
| Power | 0.25 W at 70 &#x00B0;C derate to zero at 125 &#x00B0;C |
| Resistance ohm | 10000 |
| Temperature | &#x2212;55 to +125 &#x00B0;C |
| Temperature coefficient | &#x00B1;100 ppm/&#x00B0;C |
| Tolerance | &#x00B1;20% |
| Voltage | 300 V family ceiling subject to power rating. At 10 k&#x03A9; nominal and 0.25 W the full-track limit is 50 V. |





## Engineering drawings


[![Bourns 3314J-1-103E 10 k&#x03A9; single-turn cermet trimmer, top adjustment A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 4.5 mm |
| Height | 2.55 mm |
| Lead Pitch | 2.35 mm |
| Length | 4.5 mm |
| Slot Depth | 0.51 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `3314J-1-103E` |
| JLCPCB | [`C36376`](https://jlcpcb.com/partdetail/C36376) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CCW | passive |
| 2 | Wiper | passive |
| 3 | CW | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Bourns 3314 Rev 07/24 pp. 1&#x2013;2, 4, 6. J hooks, -1 single slot, E embossed tape 500 per 7 inch reel. Exclude cross slot -2, reverse markings and gull wing.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_potentiometer_trimmer_4_mm_10000_ohm_bourns_3314j_1_103e)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `potentiometer` |
| 3 | `trimmer` |
| 4 | `4_mm` |
| 5 | `10000_ohm` |
| 14 | `bourns` |
| 15 | `3314j_1_103e` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_potentiometer_trimmer_4_mm_10000_ohm_bourns_3314j_1_103e.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_potentiometer_trimmer_4_mm_10000_ohm_bourns_3314j_1_103e.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_potentiometer_trimmer_4_mm_10000_ohm_bourns_3314j_1_103e)



[Browse this category](../../navigation/electronic/potentiometer/trimmer/4_mm/10000_ohm/bourns/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).