# VLSI Solution VS1063A-L stereo audio encoder, decoder and codec

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/audio/stereo_codec/lqfp_48/vlsi_solution/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9SNOAM`** or the three words **wild learn pig**.






## Drawing and model handoff

- **assembly** — Hold for RX 26 left open instead of tied to IOVDD when unused. Check SPI boot straps. Never ground GBUF.
- **board evidence** — SparkFun MP3 Trigger U7 IC-10870 Q1 12.288 MHz. CVDD from U5 1.8V, IOVDD/AVDD and XTEST 3.3V. GBUF to SJ4/R10. Actual I&#x00B2;S functions on 11/12, not source GPIO0/1 names.
- **dimensions** — 7 &#x00D7; 7 body, 9 &#x00D7; 9 span, 1.5 high per nominal KiCad geometry. Check exact outline separately.
- **land pattern** — KiCad 1.475 &#x00D7; 0.3 at 4.1625 vs source 1.143 &#x00D7; 0.254 at 4.25, both 0.5 pitch.
- **marking** — Fig. 2 and C486306 photo show VS1063A under logo, upper left dot. Omit tracking lines and mould numeral.
- **model reference** — KiCad LQFP48 matches package and pitch. Height and lead span estimates.
- **orientation** — KiCad pin 1 MICP upper left. Source rotated 90&#x00B0; CCW.
- **package reference** — LQFP-48 per p. 12.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | VLSI Solution |
| OOMP ID | `electronic_ic_audio_stereo_codec_lqfp_48_vlsi_solution_vs1063a_l` |
| Type | IC |
| Package / style | lqfp 48 |
| Outline | 9.0 &#x00D7; 9.0 mm |
| Documented pins | 48 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Analog | AVDD 2.6&#x2013;3.6 V at REF 1.23 V, 3.3&#x2013;3.6 V at REF 1.65 V |
| Clock | XTALI 12&#x2013;13 MHz |
| Core | CVDD 1.7&#x2013;1.85 V |
| Interface | SPI SCI/SDI, UART, I&#x00B2;S alternate functions |
| Io | IOVDD 1.8&#x2013;3.6 V |





## Engineering drawings


[![VLSI Solution VS1063A-L stereo audio encoder, decoder and codec A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 7.0 mm |
| Body Width | 7.0 mm |
| Height | 1.5 mm |
| Length | 9.0 mm |
| Overall Width Across Leads | 9.0 mm |
| Pitch | 0.5 mm |
| Width | 9.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `VS1063A-L` |
| JLCPCB | [`C486306`](https://jlcpcb.com/partdetail/C486306) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | MICP/LINE1 | input |
| 2 | MICN | input |
| 3 | XRESET | input |
| 4 | DGND0 | power_in |
| 5 | CVDD0 | power_in |
| 6 | IOVDD0 | power_in |
| 7 | CVDD1 | power_in |
| 8 | DREQ | output |
| 9 | GPIO2/DCLK | bidirectional |
| 10 | GPIO3/SDATA | bidirectional |
| 11 | GPIO6/I2S_SCLK | bidirectional |
| 12 | GPIO7/I2S_SDATA | bidirectional |
| 13 | XDCS/BSYNC | input |
| 14 | IOVDD1 | power_in |
| 15 | VCO | output |
| 16 | DGND1 | power_in |
| 17 | XTALO | output |
| 18 | XTALI | input |
| 19 | IOVDD2 | power_in |
| 20 | DGND2 | power_in |
| 21 | DGND3 | power_in |
| 22 | DGND4 | power_in |
| 23 | XCS | input |
| 24 | CVDD2 | power_in |
| 25 | GPIO5/I2S_MCLK | bidirectional |
| 26 | RX | input |
| 27 | TX | output |
| 28 | SCLK | input |
| 29 | SI | input |
| 30 | SO | tri_state |
| 31 | CVDD3 | power_in |
| 32 | XTEST | input |
| 33 | GPIO0 | bidirectional |
| 34 | GPIO1 | bidirectional |
| 35 | GND | power_in |
| 36 | GPIO4/I2S_LROUT | bidirectional |
| 37 | AGND0 | power_in |
| 38 | AVDD0 | power_in |
| 39 | RIGHT | output |
| 40 | AGND1 | power_in |
| 41 | AGND2 | power_in |
| 42 | GBUF | output |
| 43 | AVDD1 | power_in |
| 44 | RCAP | passive |
| 45 | AVDD2 | power_in |
| 46 | LEFT | output |
| 47 | AGND3 | power_in |
| 48 | LINE2 | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



VLSI Solution VS1063a v1.33 pp. 9, 12&#x2013;16 and LCSC C486306. Board calls VS1063 without package suffix.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_audio_stereo_codec_lqfp_48_vlsi_solution_vs1063a_l)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `audio` |
| 4 | `stereo_codec` |
| 5 | `lqfp_48` |
| 14 | `vlsi_solution` |
| 15 | `vs1063a_l` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_audio_stereo_codec_lqfp_48_vlsi_solution_vs1063a_l.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_audio_stereo_codec_lqfp_48_vlsi_solution_vs1063a_l.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_audio_stereo_codec_lqfp_48_vlsi_solution_vs1063a_l)



[Browse this category](../../navigation/electronic/ic/audio/stereo_codec/lqfp_48/vlsi_solution/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).