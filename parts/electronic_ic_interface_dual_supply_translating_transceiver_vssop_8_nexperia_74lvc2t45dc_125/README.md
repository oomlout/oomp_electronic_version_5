# Nexperia 74LVC2T45DC,125 two-bit dual-supply translating transceiver, VSSOP8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/dual_supply_translating_transceiver/vssop_8/nexperia/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3NTFDV`** or the three words **fruit saddle fancy**.






## Drawing and model handoff

- **assembly** — Review longer KiCad lands and nearby clearances before substitution. Direction fixed A to B. Keep TP3 free of other drivers.
- **board evidence** — SparkFun GNSS Mosaic-T U2 IC-19989. Pins 1 and 5 at 1.8 V. 2 and 3 share PPS_1V8. 4 GND, 6 to TP3, 7 PPS, 8 at 3.3 V. Original KiCad board confirms both outputs.
- **dimensions** — Body 1.9&#x2013;2.1 &#x00D7; 2.2&#x2013;2.4, span 3.0&#x2013;3.2, pitch 0.5 and maximum height 0.85.
- **land pattern** — KiCad pad 1 at &#x2212;1.4,&#x2212;0.75, 1.25 &#x00D7; 0.35. Board at &#x2212;1.475,&#x2212;0.75, 0.55 &#x00D7; 0.30. Both 0.50 pitch.
- **marking** — V45 per p. 2 and photo. Dot lower left below text when leads run along top and bottom. Rotate clockwise for KiCad. Omit trace codes.
- **model reference** — KiCad VSSOP-8 nominal width and length, maximum height. Text size approximate.
- **orientation** — Top view pin 1 upper left with leads at left and right. Pins 1&#x2013;4 VCCA, 1A, 2A, GND. Pins 5&#x2013;8 DIR, 2B, 1B, VCCB.
- **package reference** — DC SOT765-1 VSSOP8 per p. 26. Use LVC without H bus hold.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Nexperia |
| OOMP ID | `electronic_ic_interface_dual_supply_translating_transceiver_vssop_8_nexperia_74lvc2t45dc_125` |
| Type | IC |
| Package / style | vssop 8 |
| Outline | 2.0 &#x00D7; 2.3 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Function | DIR high A to B, low B to A. Either supply at GND places both ports in high impedance. |
| Inputs | DIR referenced to VCCA. At 1.8 V, VIH &#x2265;1.17 V and VIL &#x2264;0.63 V. At 3.3 V, VIH &#x2265;2 V and VIL &#x2264;0.8 V. |
| Supply voltage | Each rail 1.2 to 5.5 V |
| Temperature | &#x2212;40 to +125 &#x00B0;C |





## Engineering drawings


[![Nexperia 74LVC2T45DC,125 two-bit dual-supply translating transceiver, VSSOP8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.85 mm |
| Lead Pitch | 0.5 mm |
| Length | 2.0 mm |
| Overall Width Across Leads | 3.1 mm |
| Width | 2.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `74LVC2T45DC,125` |
| JLCPCB | [`C730237`](https://jlcpcb.com/partdetail/C730237) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VCCA | power_in |
| 2 | 1A | bidirectional |
| 3 | 2A | bidirectional |
| 4 | GND | power_in |
| 5 | DIR | input |
| 6 | 2B | bidirectional |
| 7 | 1B | bidirectional |
| 8 | VCCB | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Nexperia 74LVC_LVCH2T45 rev 14 pp. 2&#x2013;6 and 26. Board identifies the LVC DC type. LCSC C730237 confirms the ,125 order and V45.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_dual_supply_translating_transceiver_vssop_8_nexperia_74lvc2t45dc_125)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `dual_supply_translating_transceiver` |
| 5 | `vssop_8` |
| 14 | `nexperia` |
| 15 | `74lvc2t45dc_125` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_dual_supply_translating_transceiver_vssop_8_nexperia_74lvc2t45dc_125.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_dual_supply_translating_transceiver_vssop_8_nexperia_74lvc2t45dc_125.kicad_mod) |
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
| **Vssop-8 2.3x2mm p0.5mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/VSSOP-8_2.3x2mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_dual_supply_translating_transceiver_vssop_8_nexperia_74lvc2t45dc_125)



[Browse this category](../../navigation/electronic/ic/interface/dual_supply_translating_transceiver/vssop_8/nexperia/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).