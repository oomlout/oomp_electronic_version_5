# AKM AK4618VQ 24-bit 6 ADC 12 DAC audio codec, LQFP-48

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/audio/audio_codec/lqfp_48/asahi_kasei_microdevices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7N01UC`** or the three words **sense day mobile**.






## Drawing and model handoff

- **assembly** — Confirm input coupling and source firmware. Tie AVDD1 and AVDD2 together and keep within 0.1 V of TVDD. Hold PDN low during power up. REGO bypass 1 uF.
- **board evidence** — Original Tsunami U4 IC-13239 SFE-PACKAGE. Schematic STDI/STDO transposes SDTI/SDTO. P. 27 TDM512 receives on 7 and sends on 42. Pad 2 grounded as cascade unused. AIN2L/R on 13 and 15 negative inputs with 14 and 16 open need review. Outputs 25 and 26 open. Incompatible with ADAU1328.
- **dimensions** — P. 58 body 7 square, span 9, 1.70 maximum height. Model 1.50.
- **land pattern** — KiCad 1.475 x 0.30 on 8.325 spacing vs board 1.143 x 0.254 on 8.50. 0.50 pitch after rotation. Review solder clearance.
- **marking** — P. 59 AK4618VQ only. Omit seven digit date code. Placement approximate.
- **model reference** — KiCad LQFP-48 nominal body and lead form with upper left index.
- **orientation** — P. 59 index at lower left viewed with horizontal code. Rotate 90 degrees clockwise to match STEP dot upper left.
- **package reference** — 48 pin LQFP epoxy, lead-free solder plated Cu frame.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Asahi Kasei Microdevices |
| OOMP ID | `electronic_ic_audio_audio_codec_lqfp_48_asahi_kasei_microdevices_ak4618vq` |
| Type | IC |
| Package / style | lqfp 48 |
| Outline | 9.0 &#x00D7; 9.0 mm |
| Documented pins | 48 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Control | I2C |
| Sample rate | up to 192 kHz, mode dependent |
| Supply | 3.0 to 3.6 V |
| Temperature | -40 to +105 C |





## Engineering drawings


[![AKM AK4618VQ 24-bit 6 ADC 12 DAC audio codec, LQFP-48 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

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
| Manufacturer part number | `AK4618VQ` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | LRCK | bidirectional |
| 2 | SDTI6/TDMI | input |
| 3 | SDTI5 | input |
| 4 | SDTI4 | input |
| 5 | SDTI3 | input |
| 6 | SDTI2 | input |
| 7 | SDTI1 | input |
| 8 | ~{PDN} | input |
| 9 | IN1N | input |
| 10 | IN1/IN1P | input |
| 11 | IN2N | input |
| 12 | IN2/IN2P | input |
| 13 | IN3N | input |
| 14 | IN3/IN3P | input |
| 15 | IN4N | input |
| 16 | IN4/IN4P | input |
| 17 | MICBIAS | output |
| 18 | AVDD1 | power_in |
| 19 | VSS1 | power_in |
| 20 | VCOM | output |
| 21 | IN5N | input |
| 22 | IN5/IN5P | input |
| 23 | IN6N | input |
| 24 | IN6/IN6P | input |
| 25 | ROUT6 | output |
| 26 | LOUT6 | output |
| 27 | ROUT5 | output |
| 28 | LOUT5 | output |
| 29 | ROUT4 | output |
| 30 | LOUT4 | output |
| 31 | ROUT3 | output |
| 32 | LOUT3 | output |
| 33 | ROUT2 | output |
| 34 | LOUT2 | output |
| 35 | ROUT1 | output |
| 36 | LOUT1 | output |
| 37 | AVDD2 | power_in |
| 38 | VSS2 | power_in |
| 39 | TVDD | power_in |
| 40 | VSS3 | power_in |
| 41 | REGO | output |
| 42 | SDTO1 | output |
| 43 | SDTO2 | output |
| 44 | SDTO3 | output |
| 45 | SDA | bidirectional |
| 46 | SCL | input |
| 47 | MCLK | input |
| 48 | BICK | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.alldatasheet.com/datasheet-pdf/pdf/869579/AKM/AK4618VQ.html)



AKM 015000617-E-00 Jan 2015 pp. 1, 3&#x2013;6, 27 and 58&#x2013;59. Archived copy from akm-semi.com.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_audio_audio_codec_lqfp_48_asahi_kasei_microdevices_ak4618vq)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `audio` |
| 4 | `audio_codec` |
| 5 | `lqfp_48` |
| 14 | `asahi_kasei_microdevices` |
| 15 | `ak4618vq` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_audio_audio_codec_lqfp_48_asahi_kasei_microdevices_ak4618vq.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_audio_audio_codec_lqfp_48_asahi_kasei_microdevices_ak4618vq.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_audio_audio_codec_lqfp_48_asahi_kasei_microdevices_ak4618vq)



[Browse this category](../../navigation/electronic/ic/audio/audio_codec/lqfp_48/asahi_kasei_microdevices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).