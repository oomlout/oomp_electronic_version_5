# Toptek MTS-102-C3 right-angle SPDT toggle switch, maintained ON-ON, short lever

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/toggle/spdt/through_hole/right_angle/on_on/toptek/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3BU5II`** or the three words **fetch lobster length**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm the DC switching and inrush ratings for VIN, continuity from 2 to each throw, lever direction, support isolation, panel fit and full travel on a sample. Toptek lists AC loads only.
- **board evidence** — Rank 1007. SparkFun RedBoard Edge DEV-14525 original KiCad RedBoard_Edge.sch S2 field 4 specifies PRT-13888. RedBoard_Edge-cache.lib SWITCH_TOGGLE_SPST_RIGHT_ANGLE shows SPDT wired as SPST. S2 pad 1 unused, 2 to J20 VIN0, 3 to D1 anode. TOGGLE_SWITCH-102-C3 has the same five-hole pattern. Nominal centred tip Y 28.42 versus 27.97 mm on source F.Fab, an extra 0.45 mm.
- **dimensions** — 13.2 mm across, 7.9 mm above PCB and 2.7 mm tails. Lever diameter 3 x 6.9 mm, bushing diameter 6 x 7.3 mm. Centred depth 27.75 mm includes half the 1.2 mm formed terminal thickness, 12.95 mm from contact centre to flange face, bushing and lever.
- **land pattern** — Five diameter 1.90 mm PTH. Contacts at X -4.70, 0, +4.70 and Y +1.27. Anchors X -2.50 and +2.50 at Y +13.97. Toptek p. 3 gives the drills, pitches and 12.70 mm row separation. Original S2 supplies the numbering, origin and 3 mm copper. Rectangular fabrication envelope includes the centred handle.
- **marking** — No legible fixed case legend in the p. 3 photo. Omit catalogue captions, terminal numbers and variable codes.
- **model reference** — Photo and dimensioned view p. 3. Blue body, formed terminals, metal cover and rounded lever. Handle centred for scale only. Rear moulding depth, terminal bends, clip profiles, colours and finish are illustrative.
- **orientation** — Looking down on F.Cu, handle toward positive KiCad Y. Pins 1, 2 and 3 left to right. Contact 2 is common per SparkFun symbol. Tabs 4 and 5 are mechanical and left unwired. Manufacturer gives no pin numbers or throw direction.
- **package reference** — Toptek MTS-102-C3 p. 3, horizontal PC-H mounting with two front supports and three rear terminals.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Toptek |
| OOMP ID | `electronic_switch_toggle_spdt_through_hole_right_angle_on_on_toptek_mts_102_c3` |
| Type | Switch |
| Package / style | toggle |
| Outline | 13.2 &#x00D7; 27.75 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Configuration | SPDT maintained ON-ON, short C handle and PC-H terminal 3 |
| Contact resistance | 20 milliohm maximum |
| Dielectric strength | 1000 VAC for one minute |
| Electrical life cycles | 10000 |
| Insulation resistance | 1000 megohm minimum at 500 VDC |
| Operating temperature | -25 to +85 C |
| Rating | 3 A at 125 VAC or 1.5 A at 250 VAC. DC switching rating unspecified. |





## Engineering drawings


[![Toptek MTS-102-C3 right-angle SPDT toggle switch, maintained ON-ON, short lever A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Toptek MTS-102-C3 is a compatible-pattern selection. The original manufacturer behind SparkFun PRT-13888 remains unconfirmed.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Anchor Pitch | 5.0 mm |
| Body Height | 7.9 mm |
| Bushing Diameter | 6 mm |
| Bushing Length | 7.3 mm |
| Flange Thickness | 0.5 mm |
| Height | 10.6 mm |
| Hole Diameter | 1.9 mm |
| Lead Pitch | 4.7 mm |
| Length | 13.2 mm |
| Lever Diameter | 3 mm |
| Lever Length | 6.9 mm |
| Row Spacing | 12.7 mm |
| Tail Length | 2.7 mm |
| Width | 27.75 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MTS-102-C3` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | T1 | passive |
| 2 | COM | passive |
| 3 | T2 | passive |
| 4 | TAB1 | no_connect |
| 5 | TAB2 | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.toptek-co.com/public/toggle_switch.pdf)



Toptek Toggle Switch pp. 2-3. MTS ordering key and AC ratings p. 2. Exact MTS-102-C3 ON-ON, photo and five-hole PCB drawing p. 3 upper left. The MTS-103-C3 pictured alongside has a centre-off position.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_toggle_spdt_through_hole_right_angle_on_on_toptek_mts_102_c3)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `toggle` |
| 4 | `spdt` |
| 5 | `through_hole` |
| 6 | `right_angle` |
| 7 | `on_on` |
| 14 | `toptek` |
| 15 | `mts_102_c3` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_switch_toggle_spdt_through_hole_right_angle_on_on_toptek_mts_102_c3.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_switch_toggle_spdt_through_hole_right_angle_on_on_toptek_mts_102_c3.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_toggle_spdt_through_hole_right_angle_on_on_toptek_mts_102_c3)



[Browse this category](../../navigation/electronic/switch/toggle/spdt/through_hole/right_angle/on_on/toptek/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).