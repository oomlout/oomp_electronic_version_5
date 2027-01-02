# Top-Up EC12PL red and green illuminated rotary encoder with push switch and 6 mm knurled shaft

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/rotary_encoder/red_green/push_button/through_hole/top_up/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3X6ZYC`** or the three words **goose century sail**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify a sample for cathode polarity, isolated encoder common, LED voltages and current limits, encoder pulses and detents, contact and push-switch ratings. Check the mirrored face, retaining slots, board thickness, panel and switch travel. Do not populate both encoder options.
- **board evidence** — SparkFun BOB-11722 U1 ENCODER_2LEDKIT, underside MR0, alternative to the RGB population on the opposite face. The mounting-side drawing maps 4/3/2/1 to SW/+R/+G/GND and SWITCH/RED/GREEN/COMMON, with A/C/B on independent nets A/C/B. The original README calls COM-15140 common anode, conflicting with the schematic and this drawing. Verify actual polarity and fitted order.
- **dimensions** — Case 12.4 &#x00D7; 13.2 &#x00D7; 7.3, 14 across retaining ears. Shaft tip 25 above PCB. Lead projections 2.8 and 2.9. Display envelope 14 &#x00D7; 14.8 &#x00D7; 28.2 including estimated spring reach.
- **land pattern** — Viewed from mounting side with Y up, four holes at X -3/-1/1/3, Y 7 (&#x00D8;1.0 +0.2/0) and three at X -2.5/0/2.5, Y -7.5 (&#x00D8;1.1 +0.2/0). U1 uses &#x00D8;1.1 for all seven. Drawing calls for 2.0 &#x00D7; 2.1 mm rectangular openings (+0.1/0) at X &#x00B1;5.6 (13.2 outside), Y 0 in 1.5 mm PCB. U1 has &#x00D8;2.1 round holes at &#x00B1;5.55. No footprint selected. Check spring clearance and rout corner radii before layout.
- **marking** — No fixed product legend visible on the drawing. Omit markings from this illustration pending an exact photograph. A/C/B and terminal numbers are drawing callouts.
- **model reference** — EC12PSD-010-2 sheet 1, LED off. Approximate spring bends and 3.2 mm clip projection, formed leads, case folds, collar, shaft taper, 18-tooth profile and frosted shaft appearance. No panel hardware shown.
- **orientation** — Shaft toward viewer, mounting side. Upper row 4 3 2 1 from left to right. Lower row A C B from left to right.
- **package reference** — Top-Up EC12PSD-010-2 A, mounting-side view. 6 mm 18-tooth shaft. Tooth count describes the grip only.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Top-Up Industry |
| OOMP ID | `electronic_switch_rotary_encoder_red_green_push_button_through_hole_top_up_ec12plgrsdvf_d_25k_24_32_07_6h_h` |
| Type | Switch |
| Package / style | rotary encoder |
| Outline | 14.0 &#x00D7; 14.8 mm |
| Documented pins | 7 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Encoder | A and B share encoder common C, separate from 1. Pulse count, detents and phase sequence unverified. |
| Illumination | GR variant. Common cathode 1, green anode 2 and red anode 3. Verify current limits and forward voltages before selecting resistors. |
| Switch | Normally open push contact 4 to 1. Nominal 0.5 mm travel (+0/-0.3). Contact rating unverified. |





## Engineering drawings


[![Top-Up EC12PL red and green illuminated rotary encoder with push switch and 6 mm knurled shaft A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Above Pcb | 25.0 mm |
| Body Depth | 13.2 mm |
| Body Height | 7.3 mm |
| Body Width | 12.4 mm |
| Bushing Diameter | 7.0 mm |
| Bushing Height | 5.0 mm |
| Encoder Pin Projection | 2.8 mm |
| Height | 28.2 mm |
| Length | 14.0 mm |
| Shaft Diameter | 6.0 mm |
| Shaft Projection | 17.7 mm |
| Switch Pin Projection | 2.9 mm |
| Switch Stroke | 0.5 mm |
| Terminal Thickness | 0.3 mm |
| Width | 14.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `EC12PLGRSDVF-D-25K-24-32/07-6H(H)` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | K_COMMON/SW | passive |
| 2 | A_GREEN | passive |
| 3 | A_RED | passive |
| 4 | SW_NO | passive |
| A | A | passive |
| B | B | passive |
| C | ENC_COM | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.electronics123.com/shop/components-light-display-269/com-15140-rotary-encoder-illuminated-red-green-11139)



Top-Up Industry Corp. EC12PSD-010-2 version A, 25 May 2017, sheet 1. Model EC12PLGRSDVF-D-25K-24-32/07-6H(H). SW02, GR colour table and mounting-side PWB detail. Only the mechanical drawing and terminal circuit apply. The separate electrical sheet linked by the retailer covers a different order.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_rotary_encoder_red_green_push_button_through_hole_top_up_ec12plgrsdvf_d_25k_24_32_07_6h_h)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `rotary_encoder` |
| 4 | `red_green` |
| 5 | `push_button` |
| 6 | `through_hole` |
| 14 | `top_up` |
| 15 | `ec12plgrsdvf_d_25k_24_32_07_6h_h` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_switch_rotary_encoder_red_green_push_button_through_hole_top_up_ec12plgrsdvf_d_25k_24_32_07_6h_h.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **A4 engineering sheet** | <img src="data/drawings/a4_300.png" alt="A4 engineering sheet" width="160"> | [SVG](data/drawings/a4.svg) · [PDF](data/drawings/a4.pdf) · [PNG](data/drawings/a4.png) · [Preview](data/drawings/a4_300.png) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Package envelope dimensions** | <img src="data/drawings/dimensions_300.png" alt="Package envelope dimensions" width="160"> | [SVG](data/drawings/dimensions.svg) · [PNG](data/drawings/dimensions.png) · [Preview](data/drawings/dimensions_300.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_rotary_encoder_red_green_push_button_through_hole_top_up_ec12plgrsdvf_d_25k_24_32_07_6h_h)



[Browse this category](../../navigation/electronic/switch/rotary_encoder/red_green/push_button/through_hole/top_up/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).