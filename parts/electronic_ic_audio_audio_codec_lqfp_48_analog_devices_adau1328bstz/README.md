# Analog Devices ADAU1328BSTZ 24-bit 2 ADC 8 DAC audio codec, LQFP-48

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/audio/audio_codec/lqfp_48/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`Z17NXA`** or the three words **body mandate travel**.






## Drawing and model handoff

- **assembly** — Review analog routing and ADC input selection. Bypass FILTR and CM to AGND. Return LF filter to AVDD. Check shared TDM clock directions.
- **board evidence** — Tsunami Qwiic U7 IC-16007. All 48 pads agree with schematic and Table 9. MCLK2, TDMO16, TDMI20, shared BCLK17/21 and LRCK18/22, SPI and eight analog outputs. 41/42 and 45/46 floating. Confirm ADC configuration. Reel unspecified.
- **dimensions** — 6.8&#x2013;7.2 square, 8.8&#x2013;9.2 span, 1.60 maximum height. Model 1.50.
- **land pattern** — KiCad 1.475 x 0.30 on 8.325 spacing vs board 1.143 x 0.254 on 8.50. Both 0.50 pitch. Review solder clearance.
- **marking** — No marking guide. Lettering visible but unresolved at https://www.sparkfun.com/tsunami-super-wav-trigger-qwiic.html WIG-18159 image 02. Suppress text pending evidence.
- **model reference** — KiCad LQFP-48 nominal body and lead form. Index illustrative.
- **orientation** — Pin 1 upper left, counterclockwise from top, Fig. 2.
- **package reference** — ST-48 MS-026-BBC. Fig. 33.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_audio_audio_codec_lqfp_48_analog_devices_adau1328bstz` |
| Type | IC |
| Package / style | lqfp 48 |
| Outline | 9.0 &#x00D7; 9.0 mm |
| Documented pins | 48 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Control | SPI |
| Sample rate | 8 to 192 kHz |
| Supply | 3.3 V analog and digital |
| Temperature | -40 to +85 C |





## Engineering drawings


[![Analog Devices ADAU1328BSTZ 24-bit 2 ADC 8 DAC audio codec, LQFP-48 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 7.0 mm |
| Height | 1.5 mm |
| Lead Pitch | 0.5 mm |
| Length | 9.0 mm |
| Width | 9.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ADAU1328BSTZ` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | AGND | power_in |
| 2 | MCLKI/XI | input |
| 3 | MCLKO/XO | output |
| 4 | AGND | power_in |
| 5 | AVDD | power_in |
| 6 | OL3 | output |
| 7 | OR3 | output |
| 8 | OL4 | output |
| 9 | OR4 | output |
| 10 | ~{PD/RST} | input |
| 11 | DSDATA4 | bidirectional |
| 12 | DGND | power_in |
| 13 | DVDD | power_in |
| 14 | DSDATA3 | bidirectional |
| 15 | DSDATA2 | bidirectional |
| 16 | DSDATA1 | input |
| 17 | DBCLK | bidirectional |
| 18 | DLRCLK | bidirectional |
| 19 | ASDATA2 | bidirectional |
| 20 | ASDATA1 | output |
| 21 | ABCLK | bidirectional |
| 22 | ALRCLK | bidirectional |
| 23 | CIN/ADR0 | input |
| 24 | COUT/SDA | bidirectional |
| 25 | DGND | power_in |
| 26 | CCLK/SCL | input |
| 27 | CLATCH/ADR1 | input |
| 28 | OL1 | output |
| 29 | OR1 | output |
| 30 | OL2 | output |
| 31 | OR2 | output |
| 32 | AGND | power_in |
| 33 | AVDD | power_in |
| 34 | AGND | power_in |
| 35 | FILTR | output |
| 36 | AGND | power_in |
| 37 | AVDD | power_in |
| 38 | CM | output |
| 39 | ADC1LP | input |
| 40 | ADC1LN | input |
| 41 | ADC1RP | input |
| 42 | ADC1RN | input |
| 43 | ADC2LP | input |
| 44 | ADC2LN | input |
| 45 | ADC2RP | input |
| 46 | ADC2RN | input |
| 47 | LF | output |
| 48 | AVDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.analog.com/en/products/adau1328.html)



Analog Devices ADAU1328 Rev. B pp. 1, 9&#x2013;10, 13 and 31, ST-48 RoHS order. Channel count follows title and ordering guide. P. 13 stereo wording is ambiguous.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_audio_audio_codec_lqfp_48_analog_devices_adau1328bstz)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `audio` |
| 4 | `audio_codec` |
| 5 | `lqfp_48` |
| 14 | `analog_devices` |
| 15 | `adau1328bstz` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_audio_audio_codec_lqfp_48_analog_devices_adau1328bstz.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_audio_audio_codec_lqfp_48_analog_devices_adau1328bstz.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_audio_audio_codec_lqfp_48_analog_devices_adau1328bstz)



[Browse this category](../../navigation/electronic/ic/audio/audio_codec/lqfp_48/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).