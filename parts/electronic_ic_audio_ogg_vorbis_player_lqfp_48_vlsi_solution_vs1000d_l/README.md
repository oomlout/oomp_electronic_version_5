# VLSI Solution VS1000D-L Ogg Vorbis player with USB and NAND flash interface, LQFP-48

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/audio/ogg_vorbis_player/lqfp_48/vlsi_solution/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`785F2L`** or the three words **rice pet reflect**.






## Drawing and model handoff

- **assembly** — Ground TEST. Keep CBUF separate from ground. Follow regulator startup sequencing. Check clock and verify the firmware and die revision against the intended flash image.
- **board evidence** — Rank 43. Three Adafruit rows have 4.20 mm row offsets, three SparkFun rows 4.25 mm. All six ground TEST and place USBP/N on 35/36 and RIGHT/LEFT on 40/47. CBUF is open in three and GBUF in three. Generic VS1000 value and LPA-12743 alone do not identify silicon revision.
- **dimensions** — JLC C486305 specifies 7 &#x00D7; 7 mm. Pitch 0.5 mm from the six layouts. Span 9 mm and height 1.50 mm from KiCad, confirm against vendor drawing before clearance signoff.
- **land pattern** — 12 gull-wing terminals per side at 0.5 pitch. Use standard KiCad footprint. Confirm toe and heel allowances before production.
- **marking** — VS1000D under VLSI Solution branding in C486305 photo https://rs.jlcpcb.com/smt-static/inner/image/component/8821925510662041600-C486305/C486305-%E7%99%BD.jpg. Retain device text only. Omit logo and production data. Figure 4 in the datasheet shows the generic family name.
- **model reference** — KiCad LQFP-48, 7 &#x00D7; 7 mm body, 9 &#x00D7; 9 &#x00D7; 1.50 mm display envelope. The datasheet refers dimension queries to the manufacturer. Lead shape and finish illustrative.
- **orientation** — Top view, pin 1 XRESET at upper left. Page 12 figures 3 and 4. No exposed pad.
- **package reference** — 48-lead LQFP, lead free. Order D revision explicitly. B also appears in the manufacturer table.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | VLSI Solution |
| OOMP ID | `electronic_ic_audio_ogg_vorbis_player_lqfp_48_vlsi_solution_vs1000d_l` |
| Type | IC |
| Package / style | lqfp 48 |
| Outline | 7.0 &#x00D7; 7.0 mm |
| Documented pins | 48 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Analog supply | 2.75&#x2013;3.6 V |
| Core supply | 2.2&#x2013;2.65 V, 2.5&#x2013;2.65 V with USB |
| Io supply | 1.8&#x2013;3.6 V |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Regulator input | VHIGH from AVDD + 0.3 V to 5.25 V. At least 4 V for compliant USB levels. |





## Engineering drawings


[![VLSI Solution VS1000D-L Ogg Vorbis player with USB and NAND flash interface, LQFP-48 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.5 mm |
| Lead Pitch | 0.5 mm |
| Lead Span | 9.0 mm |
| Length | 7.0 mm |
| Width | 7.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `VS1000D-L` |
| JLCPCB | [`C486305`](https://jlcpcb.com/partdetail/C486305) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | XRESET | input |
| 2 | NFDIO0/GPIO0_0 | bidirectional |
| 3 | NFDIO1/GPIO0_1 | bidirectional |
| 4 | NFDIO2/GPIO0_2 | bidirectional |
| 5 | NFDIO3/GPIO0_3 | bidirectional |
| 6 | DGND0 | power_in |
| 7 | IOVDD1 | power_in |
| 8 | TEST | input |
| 9 | NFDIO4/GPIO0_4 | bidirectional |
| 10 | NFDIO5/GPIO0_5 | bidirectional |
| 11 | NFDIO6/GPIO0_6 | bidirectional |
| 12 | NFDIO7/GPIO0_7 | bidirectional |
| 13 | NFRDY/GPIO0_8 | bidirectional |
| 14 | NFRD/GPIO0_9 | bidirectional |
| 15 | NFCE/GPIO0_10 | bidirectional |
| 16 | NFCLE/GPIO0_12 | bidirectional |
| 17 | NFALE/GPIO0_13 | bidirectional |
| 18 | DGND1 | power_in |
| 19 | IOVDD2 | power_in |
| 20 | NFWR/GPIO0_11 | bidirectional |
| 21 | CS2/GPIO0_14 | bidirectional |
| 22 | XCS/GPIO1_0 | bidirectional |
| 23 | SCLK/GPIO1_1 | bidirectional |
| 24 | SI/GPIO1_2 | bidirectional |
| 25 | SO/GPIO1_3 | bidirectional |
| 26 | TX/GPIO1_4 | bidirectional |
| 27 | RX/GPIO1_5 | bidirectional |
| 28 | XTALI | input |
| 29 | XTALO | output |
| 30 | IOVDD | power_out |
| 31 | DGND2 | power_in |
| 32 | CVDD | power_out |
| 33 | VHIGH | power_in |
| 34 | AVDD | power_out |
| 35 | USBP | bidirectional |
| 36 | USBN | bidirectional |
| 37 | PWRBTN | input |
| 38 | AGND0 | power_in |
| 39 | AVDD1 | power_in |
| 40 | RIGHT | output |
| 41 | AGND1 | power_in |
| 42 | AGND2 | power_in |
| 43 | CBUF | output |
| 44 | AVDD2 | power_in |
| 45 | RCAP | passive |
| 46 | AVDD3 | power_in |
| 47 | LEFT | output |
| 48 | AGND3 | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



VLSI Solution VS1000 v1.51 March 2019, recommended operation p. 5, regulator startup pp. 9&#x2013;10, package and pinout pp. 12&#x2013;14. VS1000D-L confirmed in device ID table at https://www.vlsi.fi/en/products/vs1000.html and JLC C486305.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_audio_ogg_vorbis_player_lqfp_48_vlsi_solution_vs1000d_l)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `audio` |
| 4 | `ogg_vorbis_player` |
| 5 | `lqfp_48` |
| 14 | `vlsi_solution` |
| 15 | `vs1000d_l` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout and scale reference** | <img src="data/display_render/pinout_preview.webp" alt="Pinout and scale reference" width="160"> | [BLEND](data/display_render/pinout.blend) · [PNG](data/display_render/pinout.png) · [Preview](data/display_render/pinout_preview.webp) |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_audio_ogg_vorbis_player_lqfp_48_vlsi_solution_vs1000d_l.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_audio_ogg_vorbis_player_lqfp_48_vlsi_solution_vs1000d_l.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Pinout sources and scene settings** | — | [JSON](data/display_render/pinout_manifest.json) |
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
| **Lqfp-48 7x7mm p0.5mm** | — | [STEP](data/kicad_models/Package_QFP.3dshapes/LQFP-48_7x7mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_audio_ogg_vorbis_player_lqfp_48_vlsi_solution_vs1000d_l)



[Browse this category](../../navigation/electronic/ic/audio/ogg_vorbis_player/lqfp_48/vlsi_solution/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).