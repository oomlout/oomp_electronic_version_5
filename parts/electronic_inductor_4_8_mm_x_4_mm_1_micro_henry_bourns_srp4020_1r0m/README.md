# Bourns SRP4020-1R0M 1 &#x00B5;H shielded flat-wire power inductor, 5 A (obsolete)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/inductor/4_8_mm_x_4_mm/1_micro_henry/bourns/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`74BGAY`** or the three words **reopen sound nice**.






## Drawing and model handoff

- **assembly** — Obsolete. IC1687 names SRP4020TA-1R0M as a suggestion and specifically warns of form, fit and function differences. Qualify separately. Check peak current, rise and switching loop.
- **board evidence** — NDUC-12274 L1. Edison Pi Block pad P$1 to U4.2 TPS62065 via N$19, P$2 to VSYS. Pioneer IoT Shield P$1 to U5.2 TPS62065 via N$32, P$2 to VCC.
- **dimensions** — Core 4.0 &#x00B1;0.2 mm square. Use 4.8 maximum over terminals and 2.0 max height. Terminal width 0.6 &#x00B1;0.3, length 0.8 &#x00B1;0.3 mm.
- **land pattern** — Bourns p. 1 recommended span 6.0 and gap 2.2 imply two 1.9 &#x00D7; 1.5 lands at &#x00B1;2.05. Both EAGLE packages use 1.5 &#x00D7; 1.9 rotated 90&#x00B0;.
- **marking** — SparkFun Pi Block annotated top photo shows 1R0 at L1, consistent with the 1R0 row and family marking format. Low resolution. DigiKey photo and Bourns drawing show 2R2 as a family example only.
- **model reference** — Bourns p. 1 nominal body at maximum terminal span and height. Fold geometry, leg thickness, print density and corners illustrative.
- **orientation** — Nonpolar device. Top read left to right between end contacts, board P$1 left.
- **package reference** — Bourns SRP4020 moulded iron core, enamelled copper flat wire, Cu/Sn terminals. Original version without TA.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Bourns |
| OOMP ID | `electronic_inductor_4_8_mm_x_4_mm_1_micro_henry_bourns_srp4020_1r0m` |
| Type | Inductor |
| Package / style | 4 8 mm x 4 mm |
| Outline | 4.8 &#x00D7; 4.0 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Dcr | 21.6 m&#x03A9; max |
| Inductance | 1 &#x00B5;H &#x00B1;20% at 100 kHz, 0.25 V |
| Lifecycle | Obsolete, last shipment deadline 2019-06-30 |
| Operating temperature | &#x2212;55 to +125 &#x00B0;C including rise |
| Rms current | 5 A for 40 &#x00B0;C rise |
| Saturation current | 6 A at 20% inductance drop |





## Engineering drawings


[![Bourns SRP4020-1R0M 1 &#x00B5;H shielded flat-wire power inductor, 5 A (obsolete) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 4.0 mm |
| Height | 2.0 mm |
| Length | 4.8 mm |
| Terminal Length | 0.8 mm |
| Terminal Width | 0.6 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SRP4020-1R0M` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~ | passive |
| 2 | ~ | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/bourns-inc/SRP4020-1R0M/2424828)



Bourns SRP4020 rev 04/10 pp. 1&#x2013;3 and discontinuation IC1687 December 2016 via DigiKey. Original variant for NDUC-12274.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_inductor_4_8_mm_x_4_mm_1_micro_henry_bourns_srp4020_1r0m)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `inductor` |
| 3 | `4_8_mm_x_4_mm` |
| 4 | `1_micro_henry` |
| 14 | `bourns` |
| 15 | `srp4020_1r0m` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_inductor_4_8_mm_x_4_mm_1_micro_henry_bourns_srp4020_1r0m.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_inductor_4_8_mm_x_4_mm_1_micro_henry_bourns_srp4020_1r0m.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_inductor_4_8_mm_x_4_mm_1_micro_henry_bourns_srp4020_1r0m)



[Browse this category](../../navigation/electronic/inductor/4_8_mm_x_4_mm/1_micro_henry/bourns/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).