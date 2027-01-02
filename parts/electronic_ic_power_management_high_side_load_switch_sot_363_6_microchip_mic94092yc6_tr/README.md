# Microchip MIC94092YC6-TR 1.2 A high-side load switch with soft start, SC-70-6

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/high_side_load_switch/sot_363_6/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9VJ1QU`** or the three words **wonder sunny noise**.






## Drawing and model handoff

- **assembly** — Confirm land clearances and GPS antenna bias current. Allow for both turn-on delay and rise time. Keep pin 3 open and both ground connections.
- **board evidence** — SparkFun nRF9160 Thing Plus U4 IC-15422, original board uses numeric pads. 1 feeds L4 68 nH and C19 56 pF. 2 and 5 grounded, 3 unconnected, 4 at 3.3 V, 6 from U1 pin 93 COEX0/LNA_EN with 100 k&#x03A9; R1 to GND.
- **dimensions** — Body 1.80&#x2013;2.25 &#x00D7; 1.15&#x2013;1.35 with 1.80&#x2013;2.40 span. Pitch 0.65, total height 0.80&#x2013;1.10.
- **land pattern** — KiCad pad 1 at &#x2212;0.8375,&#x2212;0.65, 1.025 &#x00D7; 0.35. Board 0.30 &#x00D7; 0.70 on 1.60 rows before clockwise rotation. Pitch 0.65 throughout.
- **marking** — D5D per p. 2. C626243 photo supports orientation with dot on lower left. Underline beneath D5 and secondary trace line omitted from text-only display.
- **model reference** — KiCad SOT-363 model at maximum height. Mark placement approximate.
- **orientation** — Rotate p. 2 clockwise. Pin 1 VOUT upper left, 2 GND, 3 NC. Pin 4 VIN lower right, 5 GND, 6 EN. Both grounds required.
- **package reference** — C6 SC-70-6 six leads, p. 14. No exposed pad.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_power_management_high_side_load_switch_sot_363_6_microchip_mic94092yc6_tr` |
| Type | IC |
| Package / style | sot 363 6 |
| Outline | 2.0 &#x00D7; 1.25 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Continuous current | 1.2 A absolute maximum at 25 &#x00B0;C subject to thermal limits |
| Control | Active high EN with internal 2 M&#x03A9; pull-down, no load discharge |
| Junction temperature | &#x2212;40 to +125 &#x00B0;C |
| Resistance | 130 m&#x03A9; typical at VIN 5 V, 100 mA and VEN 1.5 V |
| Rise time | 790 &#x00B5;s typical at VIN 3.6 V, 100 mA and VEN 1.5 V |
| Supply voltage | 1.7 to 5.5 V |





## Engineering drawings


[![Microchip MIC94092YC6-TR 1.2 A high-side load switch with soft start, SC-70-6 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.1 mm |
| Lead Pitch | 0.65 mm |
| Length | 2.0 mm |
| Maximum Height | 1.1 mm |
| Overall Width Across Leads | 2.1 mm |
| Width | 1.25 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MIC94092YC6-TR` |
| JLCPCB | [`C626243`](https://jlcpcb.com/partdetail/C626243) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VOUT | passive |
| 2 | GND | power_in |
| 3 | NC | no_connect |
| 4 | VIN | passive |
| 5 | GND | passive |
| 6 | EN | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Micrel M9999-033109-A pp. 2&#x2013;4, 14. SparkFun MPN MIC94092YC6-TR and DigiKey 576-3488-1-ND. LCSC C626243 confirms order.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_high_side_load_switch_sot_363_6_microchip_mic94092yc6_tr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `high_side_load_switch` |
| 5 | `sot_363_6` |
| 14 | `microchip` |
| 15 | `mic94092yc6_tr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_high_side_load_switch_sot_363_6_microchip_mic94092yc6_tr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_high_side_load_switch_sot_363_6_microchip_mic94092yc6_tr.kicad_mod) |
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
| **Sot-363 sc-70-6** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-363_SC-70-6.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_high_side_load_switch_sot_363_6_microchip_mic94092yc6_tr)



[Browse this category](../../navigation/electronic/ic/power_management/high_side_load_switch/sot_363_6/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).