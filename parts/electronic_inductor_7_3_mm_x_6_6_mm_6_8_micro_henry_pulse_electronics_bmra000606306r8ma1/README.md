# Pulse BMRA000606306R8MA1 6.8 &#x00B5;H shielded moulded power inductor, 4.5 A

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/inductor/7_3_mm_x_6_6_mm/6_8_micro_henry/pulse_electronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3CQH9I`** or the three words **field parrot glass**.






## Drawing and model handoff

- **assembly** — Both existing layouts keep 3.70 gap but use 1.85 wide pads on 5.55 centres, reducing outer reach by 0.50 each. Check fillets, hot saturation margin, self-heating and actual voltage across L at maximum input.
- **board evidence** — NDUC-17223. L3 to VDD and L2 to 5V. Both pad 1 nets include C22, AP63357DV-7 SW 9 and NC 7 on U5/U4. Diodes DS41949 rev 3-2 p. 3 explicitly permits tying 7 to another pin.
- **dimensions** — B 6.95 &#x00B1;0.35 &#x00D7; A 6.60 &#x00B1;0.2 mm. Height C 3.0 max, terminal D 3.0 &#x00B1;0.3, wrap F 1.6 &#x00B1;0.5 mm.
- **land pattern** — Pulse &#x00A7;12 p. 8 recommends 8.40 outside span and 3.70 gap giving 2.35 &#x00D7; 3.50 pads on 6.05 pitch. No pin-one marker on a nonpolar pair.
- **marking** — Pulse p. 3 table &#x00A7;7 explicitly gives 6R8. Use &#x00A7;4 orientation. Distributor photo is BMRA000404121R0MA1, a smaller 1R0 example, finish reference only.
- **model reference** — Use p. 3 nominal plan and maximum height. Follow &#x00A7;8 magnetic powder body and two copper based folded terminals. Corner radius, terminal thickness and surface finish illustrative.
- **orientation** — Top marking upright with terminations left and right. Nonpolar component. Assign left pad 1, right pad 2 as in both layouts.
- **package reference** — Pulse BMRA00060630 shielded metal powder moulded inductor. Source package name uses maximum length.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Pulse Electronics |
| OOMP ID | `electronic_inductor_7_3_mm_x_6_6_mm_6_8_micro_henry_pulse_electronics_bmra000606306r8ma1` |
| Type | Inductor |
| Package / style | 7 3 mm x 6 6 mm |
| Outline | 6.95 &#x00D7; 6.6 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Dcr | 54 m&#x03A9; typical, 60 m&#x03A9; max |
| Inductance | 6.8 &#x00B5;H &#x00B1;20% at 100 kHz, 0.5 V |
| Operating temperature | &#x2212;55 to +125 &#x00B0;C including self-heating |
| Rms current | 4.5 A typical for 40 &#x00B0;C rise from 25 &#x00B0;C |
| Saturation current | 8 A typical at 30% inductance drop |
| Voltage | 30 V DC absolute maximum |





## Engineering drawings


[![Pulse BMRA000606306R8MA1 6.8 &#x00B5;H shielded moulded power inductor, 4.5 A A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 3.0 mm |
| Length | 6.95 mm |
| Length Max | 7.3 mm |
| Terminal Width | 3.0 mm |
| Terminal Wrap | 1.6 mm |
| Width | 6.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BMRA000606306R8MA1` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~ | passive |
| 2 | ~ | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/pulse-electronics/BMRA000606306R8MA1/12141069)



YAGEO Pulse BMRA00060630 series pp. 2&#x2013;4 and 8, exact row p. 3. Both SparkFun KiCad board files point to this order in the inductor Datasheet property.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_inductor_7_3_mm_x_6_6_mm_6_8_micro_henry_pulse_electronics_bmra000606306r8ma1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `inductor` |
| 3 | `7_3_mm_x_6_6_mm` |
| 4 | `6_8_micro_henry` |
| 14 | `pulse_electronics` |
| 15 | `bmra000606306r8ma1` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_inductor_7_3_mm_x_6_6_mm_6_8_micro_henry_pulse_electronics_bmra000606306r8ma1.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_inductor_7_3_mm_x_6_6_mm_6_8_micro_henry_pulse_electronics_bmra000606306r8ma1.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_inductor_7_3_mm_x_6_6_mm_6_8_micro_henry_pulse_electronics_bmra000606306r8ma1)



[Browse this category](../../navigation/electronic/inductor/7_3_mm_x_6_6_mm/6_8_micro_henry/pulse_electronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).