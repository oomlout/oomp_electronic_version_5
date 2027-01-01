# SparkFun PRT-09498 24-pin ATX right-angle power header, 4.2 mm pitch

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/atx/4_2_mm/24_pin/through_hole/right_angle/sparkfun/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8UEFRM`** or the three words **tired gorilla waste**.






## Drawing and model handoff

- **assembly** — Confirm keying, posts, pin 1, NC 20 and rail continuity on actual supply. KiCad symbol stacks rails. Do not replace J2 isolated contacts with stacked pins without circuit review.
- **board evidence** — Both give pin 1 at +23.1 and second row 5.5 behind after 180 degree turn. Drill and post positions agree within rounding. Source round 2.9 pads vs KiCad 2.7 x 3.7. J1 uses parallel rails. J2 leaves multiple rail pins separate.
- **dimensions** — A 51.8 B 46.2 depth 20.0 body 10.0 tail 3.5. Latch rise estimated 1.3 from elevation.
- **land pattern** — KiCad A2 matching geometry. 1.8 drills 4.2 pitch, 5.5 rows, 3.0 NPTH posts on 46.2 centres 7.30 toward mating face. Exclude A1 flange.
- **marking** — No fixed lettering identified in drawing or photos 09498-01 and 09498-02. Leave plain.
- **model reference** — 07821 elevation, white nylon per SparkFun photos. Pegged drawing version. Cavity keys, contact section, latch, snap profile and internal details illustrative. No installed STEP.
- **orientation** — PCB top in KiCad with mating face toward -Y on screen. Pin 1 at left in plan, right when facing contacts with latch up. Drawing unnumbered, numbering follows ATX and both boards.
- **package reference** — Right-angle 2 x 12 through-hole. Drawing shows snap posts. Both SparkFun photos appear pegless. Confirm shipped version.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | SparkFun |
| OOMP ID | `electronic_connector_atx_4_2_mm_24_pin_through_hole_right_angle_sparkfun_prt_09498` |
| Type | Connector |
| Package / style | atx |
| Outline | 51.8 &#x00D7; 20.0 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact material | Tin plated brass |
| Contacts | 24 |
| Housing | Nylon 66 |
| Ratings | Drawing gives 9 A per circuit maximum and 600 V RMS. Apply load, wire, thermal and PCB derating. Do not infer an ATX assembly rating. |
| Temperature | -40 to +105 C |





## Engineering drawings


[![SparkFun PRT-09498 24-pin ATX right-angle power header, 4.2 mm pitch A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 10.0 mm |
| Height | 14.8 mm |
| Length | 51.8 mm |
| Pitch | 4.2 mm |
| Row Pitch | 5.5 mm |
| Tail Length | 3.5 mm |
| Width | 20.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PRT-09498` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | +3.3V | passive |
| 2 | +3.3V | passive |
| 3 | GND | passive |
| 4 | +5V | passive |
| 5 | GND | passive |
| 6 | +5V | passive |
| 7 | GND | passive |
| 8 | PWR_OK | passive |
| 9 | +5VSB | passive |
| 10 | +12V | passive |
| 11 | +12V | passive |
| 12 | +3.3V | passive |
| 13 | +3.3V | passive |
| 14 | -12V | passive |
| 15 | GND | passive |
| 16 | PS_ON# | passive |
| 17 | GND | passive |
| 18 | GND | passive |
| 19 | GND | passive |
| 20 | NC | passive |
| 21 | +5V | passive |
| 22 | +5V | passive |
| 23 | +5V | passive |
| 24 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/atx-power-supply-connector-right-angle.html)



SparkFun PRT-09498 retail order. Linked 4UCON 07821 Rev A0, file 272, 24 position row. Do not infer Molex manufacture from series or KiCad footprint.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_atx_4_2_mm_24_pin_through_hole_right_angle_sparkfun_prt_09498)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `atx` |
| 4 | `4_2_mm` |
| 5 | `24_pin` |
| 6 | `through_hole` |
| 7 | `right_angle` |
| 14 | `sparkfun` |
| 15 | `prt_09498` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_atx_4_2_mm_24_pin_through_hole_right_angle_sparkfun_prt_09498.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_atx_4_2_mm_24_pin_through_hole_right_angle_sparkfun_prt_09498.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_atx_4_2_mm_24_pin_through_hole_right_angle_sparkfun_prt_09498)



[Browse this category](../../navigation/electronic/connector/atx/4_2_mm/24_pin/through_hole/right_angle/sparkfun/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).