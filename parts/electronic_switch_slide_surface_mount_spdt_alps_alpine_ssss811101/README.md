# Alps Alpine SSSS811101 side-actuated SPDT slide switch

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/slide/surface_mount/spdt/alps_alpine/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`69RI1Y`** or the three words **pass slim file**.






## Drawing and model handoff

- **dimensions** — 6.7 &#x00D7; 2.6 mm body, height 1.4 mm. Actuator projects 1.5 mm toward the edge. Two 0.8 mm locating pegs on 3 mm centres project 0.5 mm.
- **land pattern** — Two &#x00D8;0.9 mm non-plated holes on 3.0 mm centres. Three 0.7 &#x00D7; 1.5 mm contacts and four 1.0 &#x00D7; 0.8 mm ground lands. See view A on p. 3.
- **open questions** — Switch symbol represents only the three switched contacts. Provide explicit shell grounding for the four other lands in a custom footprint and symbol before board use. No official matching footprint selected.
- **orientation** — Looking down as arrow A with slider at bottom, terminals 1, 2 (C), 3 are at X = &#x2212;2.25, +0.75, +2.25 mm. Slider moves left and right by 1.5 mm between positions.
- **package reference** — Horizontal side-actuated reflow switch, with ground terminals. ALPS drawing p. 2.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Alps Alpine |
| OOMP ID | `electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101` |
| Type | Switch |
| Package / style | slide |
| Outline | 6.7 &#x00D7; 2.6 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact form | SPDT, two positions, changeover timing unspecified |
| Contact resistance | 70 m&#x03A9; maximum initial, 130 m&#x03A9; maximum after lifetime |
| Ground terminal | Yes |
| Operating force | 1.5 N |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Rating | 50 &#x00B5;A at 3 V DC minimum to 0.3 A at 5 V DC maximum, resistive |





## Engineering drawings


[![Alps Alpine SSSS811101 side-actuated SPDT slide switch A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Do not substitute the variant without ground terminals. The project footprint name identifies the with-ground-terminal order code.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Actuator Projection | 1.5 mm |
| Actuator Thickness | 1.1 mm |
| Height | 1.4 mm |
| Length | 6.7 mm |
| Peg Diameter | 0.8 mm |
| Peg Pitch | 3 mm |
| Travel | 1.5 mm |
| Width | 2.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SSSS811101` |
| JLCPCB | [`C109335`](https://jlcpcb.com/partdetail/C109335) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Throw 1 | passive |
| 2 | Common | passive |
| 3 | Throw 2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ALPS SSSS8 series basic information, 19 June 2017. Page 1 gives SSSS811101 and ratings. Pages 2&#x2013;3 show the with-ground-terminal variant, view A, land pattern and contact circuit.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `slide` |
| 4 | `surface_mount` |
| 5 | `spdt` |
| 6 | `alps_alpine` |
| 7 | `ssss811101` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101.kicad_sym) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101)



[Browse this category](../../navigation/electronic/switch/slide/surface_mount/spdt/alps_alpine/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).