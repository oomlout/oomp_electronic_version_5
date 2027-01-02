# Zhejiang Dongya JZC-11F-05VDC-1Z miniature SPDT power relay, 5 V coil

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/relay/power/spdt/non_latching/5_volt/through_hole/zhejiang_dongya/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`79EJVV`** or the three words **ring shrug web**.






## Drawing and model handoff

- **assembly** — Verify actual relay and drill fit. Check driver current and flyback. Independently check contact load, clearances, creepage, enclosure and fusing.
- **board evidence** — K1&#x2013;K4 explicitly COM-00100, COMP-09533. All 5 to 5V, 1 switched, 2 NC, 3 NO, 4 COM. Existing NC offset 1.778 vs 1.5, outside drawing tolerance. Review fit.
- **dimensions** — Maximum 18.5 x 10.4 x 15.5, terminals 3.8 &#x00B1;0.1 below seating face. Lead section 0.3 x 0.8.
- **land pattern** — Five 1.3 drills. 7.6 between rows. Coil to COM 12.7, to NO 15.24, to NC 11.2. Drawing gives 1.5 &#x00B1;0.1 between NC and COM along length.
- **marking** — Side only, solid ink from SparkFun 00100-01c.jpg. JZC-11F, 005-1Z, 5VDC and T:85&#x00B0;C 220/250V AC5A. No logos or approvals. Top left plain.
- **model reference** — Drawing p. 3 and SparkFun COM-00100 photographs. Black cap with white side print, approximate seam, terminal centring and lettering.
- **orientation** — Mirrored bottom drawing to PCB top. Coil left, common near lower edge. Numbering follows SparkFun with NO 3 farthest from coil and NC 2 nearest.
- **package reference** — Five through-hole blades. SPDT, nonpolarized coil. No suppression diode shown.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Zhejiang Dongya |
| OOMP ID | `electronic_relay_power_spdt_non_latching_5_volt_through_hole_zhejiang_dongya_jzc_11f_05vdc_1z` |
| Type | Relay |
| Package / style | power |
| Outline | 18.5 &#x00D7; 10.4 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Coil | 5 VDC, 90 mA, 450 mW, 56 ohms &#x00B1;10% at 20 C |
| Contacts | 1Z, SPDT silver alloy |
| Rating | Resistive 5 A at 250 VAC or 30 VDC. Contact rating only. |
| Temperature | -40 to +85 C |





## Engineering drawings


[![Zhejiang Dongya JZC-11F-05VDC-1Z miniature SPDT power relay, 5 V coil A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 15.5 mm |
| Height | 19.3 mm |
| Length | 18.5 mm |
| Row Pitch | 7.6 mm |
| Terminal Length | 3.8 mm |
| Width | 10.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `JZC-11F-05VDC-1Z` |
| SparkFun | [`COM-00100`](https://www.sparkfun.com/catalogsearch/result/?q=COM-00100) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | COIL2 | passive |
| 2 | NC | passive |
| 3 | NO | passive |
| 4 | COM | passive |
| 5 | COIL1 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Zhejiang Dongya Electronic Dec 20 2010. Order p. 1, specifications p. 2, bottom views p. 3. Use the linked JZC sheet, not the archived Omron G5SB family PDF under the same SparkFun SKU.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_relay_power_spdt_non_latching_5_volt_through_hole_zhejiang_dongya_jzc_11f_05vdc_1z)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `relay` |
| 3 | `power` |
| 4 | `spdt` |
| 5 | `non_latching` |
| 6 | `5_volt` |
| 7 | `through_hole` |
| 14 | `zhejiang_dongya` |
| 15 | `jzc_11f_05vdc_1z` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_relay_power_spdt_non_latching_5_volt_through_hole_zhejiang_dongya_jzc_11f_05vdc_1z.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_relay_power_spdt_non_latching_5_volt_through_hole_zhejiang_dongya_jzc_11f_05vdc_1z.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_relay_power_spdt_non_latching_5_volt_through_hole_zhejiang_dongya_jzc_11f_05vdc_1z)



[Browse this category](../../navigation/electronic/relay/power/spdt/non_latching/5_volt/through_hole/zhejiang_dongya/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).