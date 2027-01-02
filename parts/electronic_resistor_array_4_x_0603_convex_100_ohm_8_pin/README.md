# YAGEO YC164-JR-07100RL 4x 100 ohm isolated convex resistor network

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/resistor_array/4_x_0603_convex/100_ohm/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`45MVIR`** or the three words **hedgehog debris rude**.



![YAGEO YC164-JR-07100RL 4x 100 ohm isolated convex resistor network pinout](data/working_svg_square_pins.svg)




## Drawing and model handoff

- **board evidence** — The audit identifies 2 references on 2 projects for 100 ohm arrays. Individual board footprints were not inspected here.
- **dimensions** — Body length L 3.20 mm +-0.15 mm, width W2 1.60 mm +-0.15 mm, and thickness T 0.60 mm +-0.10 mm, per datasheet page 6.
- **model reference** — Device:R_Pack04 and Resistor_SMD:R_Array_Convex_4x0603 are derived from KiCad masters with a documented matching symbol-pin and footprint-pad remapping. The footprint references the KiCad STEP model.
- **open questions** — The physical package has no pin-1 indicator. Marking follows YAGEO YC/TC V.11 p. 3; font and placement are illustrative.
- **orientation** — YAGEO YC/TC V.11 p. 5 Fig. 11 numbers resistor pairs 1&#x2013;5, 2&#x2013;6, 3&#x2013;7 and 4&#x2013;8. The symmetric physical package has no pin-1 indicator. Both KiCad assets are renumbered together to the illustrated convention.
- **package reference** — YAGEO YC/TC datasheet V.11 (Sep 25, 2025). YC164 convex surface-mount array with four isolated resistors. Page 6 gives dimensions: L 3.20+-0.15 mm, W2 1.60+-0.15 mm, thickness T 0.60+-0.10 mm, termination widths H 0.65+-0.05 and H1 0.50+-0.15 mm, pitch P 0.80+-0.05 mm. Page 3 confirms YC164 uses E-24 series 3-digit marking code. The -JR- suffix denotes +-5% tolerance; for +-1% use -FR-.
- **terminals** — Eight convex chip terminations, four on each long side. Pitch P 0.80 mm +-0.05 mm, widths H 0.65 mm +-0.05 mm and H1 0.50 mm +-0.15 mm, and band depth B 0.30 mm +-0.15 mm, per datasheet pages 5&#x2013;6.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | YAGEO |
| OOMP ID | `electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin` |
| Type | Resistor Array |
| Package / style | 4 x 0603 convex |
| Outline | 3.20 &#x00B1;0.15 &#x00D7; 1.60 &#x00B1;0.15 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Maximum working voltage | 50 V |
| Operating temperature | -55 to +155 &#x00B0;C |
| Power per element | 1/16 W at 70 &#x00B0;C |
| Resistance per element | 100 &#x03A9; |
| Resistance tolerance | &#x00B1;5% |
| Resistor count | 4 |
| Temperature coefficient | &#x00B1;200 ppm/&#x00B0;C |





## Engineering drawings


[![YAGEO YC164-JR-07100RL 4x 100 ohm isolated convex resistor network A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.6 mm |
| Length | 3.2 mm |
| Width | 1.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `YC164-JR-07100RL` |
| LCSC | [`C424283`](https://www.lcsc.com/product-detail/C424283.html) |
| Mouser | [`603-YC164-JR-07100RL`](https://www.mouser.com/c/?q=603-YC164-JR-07100RL) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | R1.1 | passive |
| 2 | R2.1 | passive |
| 3 | R3.1 | passive |
| 4 | R4.1 | passive |
| 5 | R1.2 | passive |
| 6 | R2.2 | passive |
| 7 | R3.2 | passive |
| 8 | R4.2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



YAGEO YC/TC Array Chip Resistors datasheet V.11 (Sep 25, 2025), local datsheet.pdf. Page 2 gives ordering code structure and convex termination style for YC164; page 3 gives marking rules &#x2014; YC164 uses E-24 series 3-digit code with first two digits as significant figure and 3rd digit as number of zeros. For 100 ohm the code is "101". Page 5 gives equivalent circuit for isolated arrays. Page 6 gives YC164 dimensions: L 3.20+-0.15, W 1.60+-0.15, H 0.65+-0.05 / H1 0.50+-0.15 mm, pad pitch P 0.80+-0.05 mm. Page 7 gives YC164 electrical ratings: 1/16 W per element, -55 to +155 deg C, 50 V MWV, E24 +-5%, +-200 ppm/C. Mouser listing confirms 100 ohm, +-5%, isolated, 4 resistor, 8 pin, 3.2 x 1.6 x 0.6 mm. LCSC C424283 confirms same part.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `resistor_array` |
| 3 | `4_x_0603_convex` |
| 4 | `100_ohm` |
| 5 | `8_pin` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Assembly**<br>Component placement drawing. | <img src="data/working_svg_assembly.png" alt="Assembly" width="160"> | [SVG](data/working_svg_assembly.svg) · [PNG](data/working_svg_assembly.png) |
| **Assembly pinout**<br>Placement drawing with the pins marked. | <img src="data/working_svg_assembly_pins.png" alt="Assembly pinout" width="160"> | [SVG](data/working_svg_assembly_pins.svg) · [PNG](data/working_svg_assembly_pins.png) |
| **Outline**<br>External shape of the part. | <img src="data/working_svg_outline.png" alt="Outline" width="160"> | [SVG](data/working_svg_outline.svg) · [PNG](data/working_svg_outline.png) |
| **Square summary**<br>Component identification card. | <img src="data/working_svg_square.png" alt="Square summary" width="160"> | [SVG](data/working_svg_square.svg) · [PNG](data/working_svg_square.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **Part ID**<br>Drawing labelled with the OOMP catalogue ID. | <img src="data/working_svg_part_id.png" alt="Part ID" width="160"> | [SVG](data/working_svg_part_id.svg) · [PNG](data/working_svg_part_id.png) |
| **MD5 alpha**<br>Drawing labelled with the short OOMP code. | <img src="data/working_svg_md5_6_alpha.png" alt="MD5 alpha" width="160"> | [SVG](data/working_svg_md5_6_alpha.svg) · [PNG](data/working_svg_md5_6_alpha.png) |
| **BIP 39 words**<br>Drawing labelled with the three-word identifier. | <img src="data/working_svg_bip_39_3_word.png" alt="BIP 39 words" width="160"> | [SVG](data/working_svg_bip_39_3_word.svg) · [PNG](data/working_svg_bip_39_3_word.png) |
| **Schematic**<br>Electrical symbol for the part. | <img src="data/working_svg_schematic.png" alt="Schematic" width="160"> | [SVG](data/working_svg_schematic.svg) · [PNG](data/working_svg_schematic.png) |
| **Schematic pinout**<br>Electrical symbol with pin labels. | <img src="data/working_svg_schematic_pins.png" alt="Schematic pinout" width="160"> | [SVG](data/working_svg_schematic_pins.svg) · [PNG](data/working_svg_schematic_pins.png) |
| **Schematic with part ID**<br>Symbol labelled with the OOMP catalogue ID. | <img src="data/working_svg_schematic_part_id.png" alt="Schematic with part ID" width="160"> | [SVG](data/working_svg_schematic_part_id.svg) · [PNG](data/working_svg_schematic_part_id.png) |
| **Schematic with MD5 alpha**<br>Symbol labelled with the short OOMP code. | <img src="data/working_svg_schematic_md5_6_alpha.png" alt="Schematic with MD5 alpha" width="160"> | [SVG](data/working_svg_schematic_md5_6_alpha.svg) · [PNG](data/working_svg_schematic_md5_6_alpha.png) |
| **Schematic with BIP 39 words**<br>Symbol labelled with the three-word identifier. | <img src="data/working_svg_schematic_bip_39_3_word.png" alt="Schematic with BIP 39 words" width="160"> | [SVG](data/working_svg_schematic_bip_39_3_word.svg) · [PNG](data/working_svg_schematic_bip_39_3_word.png) |
| **Diagram contact sheet**<br>Component drawings together in one image. | <img src="data/working_svg_contact_sheet.png" alt="Diagram contact sheet" width="160"> | [PNG](data/working_svg_contact_sheet.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin.kicad_mod) |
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
| **R array convex 4x0603** | — | [STEP](data/kicad_models/Resistor_SMD.3dshapes/R_Array_Convex_4x0603.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin)



[Browse this category](../../navigation/electronic/resistor_array/4_x_0603_convex/100_ohm/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).