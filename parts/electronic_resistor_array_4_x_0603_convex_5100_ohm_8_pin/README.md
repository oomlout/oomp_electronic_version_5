# YAGEO YC164-JR-075K1L 4x 5.1 k&#x03A9; isolated convex resistor network

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/resistor_array/4_x_0603_convex/5100_ohm/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4NMR6`** or the three words **jar resource limb**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![YAGEO YC164-JR-075K1L 4x 5.1 k&#x03A9; isolated convex resistor network on the millimetre mat](data/display_render/mat.png) | ![YAGEO YC164-JR-075K1L 4x 5.1 k&#x03A9; isolated convex resistor network studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad array model scaled to the YC164 nominal 0.60 mm thickness; body colour, terminal finish and marking placement are illustrative. Marking text is documented; font, ink and placement are illustrative.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Resistor_SMD.3dshapes/R_Array_Convex_4x0603.step)

Model credit: 2017 kicad StepUp. GPL-3.0-or-later with exception in source STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body length L 3.20 mm +-0.15 mm, width W2 1.60 mm +-0.15 mm, and thickness T 0.60 mm +-0.10 mm, per datasheet page 6.
- **model reference** — Device:R_Pack04 and Resistor_SMD:R_Array_Convex_4x0603 are derived from KiCad masters with a documented matching symbol-pin and footprint-pad remapping. The footprint references the KiCad STEP model.
- **open questions** — The physical package has no pin-1 indicator. Font and placement of the datasheet-derived marking are illustrative.
- **orientation** — YAGEO YC/TC V.11 p. 5 Fig. 11 numbers resistor pairs 1&#x2013;5, 2&#x2013;6, 3&#x2013;7 and 4&#x2013;8. The symmetric physical package has no pin-1 indicator. Both KiCad assets are renumbered together to the illustrated convention.
- **package reference** — YAGEO YC/TC datasheet V.11 (Sep 25, 2025). YC164 convex surface-mount array with four isolated resistors. Page 6 gives dimensions: L 3.20+-0.15 mm, W2 1.60+-0.15 mm, thickness T 0.60+-0.10 mm, termination widths H 0.65+-0.05 and H1 0.50+-0.15 mm, pitch P 0.80+-0.05 mm. Page 3 confirms YC164 uses E-24 series 3-digit marking code. The -JR- suffix denotes +-5% tolerance; for +-1% use -FR-.
- **terminals** — Eight convex chip terminations, four on each long side. Pitch P 0.80 mm +-0.05 mm, widths H 0.65 mm +-0.05 mm and H1 0.50 mm +-0.15 mm, and band depth B 0.30 mm +-0.15 mm, per datasheet pages 5&#x2013;6.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | YAGEO |
| OOMP ID | `electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin` |
| Type | Resistor Array |
| Package / style | 4 x 0603 convex |
| Length &#x00D7; width | 3.2 &#x00D7; 1.6 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Maximum working voltage | 50 V maximum; rated voltage is the lower of 50 V and &#x221A;(P &#x00D7; R) |
| Operating temperature | -55 to +155 &#x00B0;C |
| Power per element | 1/16 W at 70 &#x00B0;C |
| Resistance per element | 5.1 k&#x03A9; |
| Resistance tolerance | &#x00B1;5% |
| Resistor count | 4 |
| Temperature coefficient | &#x00B1;200 ppm/&#x00B0;C |













## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.6 mm |
| Length | 3.2 mm |
| Width | 1.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `YC164-JR-075K1L` |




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



YAGEO YC/TC array chip resistors datasheet V.11 (25 Sep 2025), local datsheet.pdf: p. 2 gives ordering code, paper tape and 7-inch reel; p. 3 specifies 5% YC164 three-digit marking 512; p. 5 Fig. 11 shows numbered isolated resistor pairs; p. 6 gives YC164 package dimensions; p. 7 gives 1/16 W per resistor, 50 V maximum working voltage, &#x00B1;5%, &#x00B1;200 ppm/&#x00B0;C and -55 to +155 &#x00B0;C. Findchips lists YC164-JR-075K1L as a 5.1 k&#x03A9; four-element 5% convex array. Previously selected FH RC-ML08W5101FT lacked numbered-terminal evidence; this generic request now selects the documented YAGEO part.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `resistor_array` |
| 3 | `4_x_0603_convex` |
| 4 | `5100_ohm` |
| 5 | `8_pin` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin names and positions on the part. | <img src="data/working_svg_square_pins.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) |
| **Assembly**<br>Component placement drawing. | <img src="data/working_svg_assembly.png" alt="Assembly" width="160"> | [SVG](data/working_svg_assembly.svg) · [PNG](data/working_svg_assembly.png) |
| **Assembly pinout**<br>Placement drawing with the pins marked. | <img src="data/working_svg_assembly_pins.png" alt="Assembly pinout" width="160"> | [SVG](data/working_svg_assembly_pins.svg) · [PNG](data/working_svg_assembly_pins.png) |
| **Outline**<br>External shape of the part. | <img src="data/working_svg_outline.png" alt="Outline" width="160"> | [SVG](data/working_svg_outline.svg) · [PNG](data/working_svg_outline.png) |
| **Dimensions**<br>Package outline with dimension arrows. | <img src="data/working_svg_dimensioned.png" alt="Dimensions" width="160"> | [SVG](data/working_svg_dimensioned.svg) · [PNG](data/working_svg_dimensioned.png) |
| **Dimensions with labels**<br>Labelled package measurements. | <img src="data/working_svg_dimensioned_titles.png" alt="Dimensions with labels" width="160"> | [SVG](data/working_svg_dimensioned_titles.svg) · [PNG](data/working_svg_dimensioned_titles.png) |
| **Square summary**<br>Component identification card. | <img src="data/working_svg_square.png" alt="Square summary" width="160"> | [SVG](data/working_svg_square.svg) · [PNG](data/working_svg_square.png) |
| **Square schematic**<br>Schematic symbol on an identification card. | <img src="data/working_svg_square_schematic.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) |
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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Intake contact sheet** | <img src="data/intake_contact_sheet.png" alt="Intake contact sheet" width="160"> | [PNG](data/intake_contact_sheet.png) |
| **Manifest** | — | [JSON](data/intake_render/manifest.json) |
| **Preview** | <img src="data/intake_render/preview.webp" alt="Preview" width="160"> | [WEBP](data/intake_render/preview.webp) |
| **Render** | <img src="data/intake_render/render.png" alt="Render" width="160"> | [PNG](data/intake_render/render.png) |
| **Scene** | — | [BLEND](data/intake_render/scene.blend) |
| **R array convex 4x0603** | — | [STEP](data/kicad_models/Resistor_SMD.3dshapes/R_Array_Convex_4x0603.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin)



[Browse this category](../../navigation/electronic/resistor_array/4_x_0603_convex/5100_ohm/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).