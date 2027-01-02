# Nuvoton ISD1932SYI ChipCorder PWM voice recorder and playback IC, SOP-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/audio/voice_recorder/soic_28_wide/nuvoton/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`EIXOBL`** or the three words **apart road axis**.






## Drawing and model handoff

- **assembly** — Check VCCA, VCCD and VCCP decoupling and return routing, 8-ohm speaker load, AGC capacitor, ROSC and mode straps. U1.13 SP- drives the U3 jack sleeve and JP5.2, U1.15 SP+ drives tip/ring and JP5.1. These are differential PWM speaker outputs. Never ground the sleeve or attach an earth-referenced input. Pin 20 reaches JP9.3 without an onboard resistor. Provide a resistor to VSSA or supported clock wiring per pp. 9-10. Check C7 10 uF vs the nominal AGC value of 4.7 uF. Confirm suffix before fitting. The 01 version has AUXOUT on pin 15 and is unsuitable.
- **board evidence** — SparkFun ISD1932 breakout U1 SO-28W. All 28 connections match the PWM variant, including SP- 13, SP+ 15, 5V pins 14, 21, 28, ground 1, 8, 12, 16, differential MIC 18&#x2013;19, ROSC 20 and MODE 27. Asymmetric board row centres at 4.953 and 4.826 mm. Non-reel candidate chosen, original suffix unspecified.
- **dimensions** — Section 10.1. SOP-28 body nominal 17.93 &#x00D7; 7.52 mm, 10.31 mm across leads, height 2.56 mm, maximum 2.64 mm. KiCad nominal 17.9 &#x00D7; 10.3 span within limits.
- **land pattern** — KiCad 28W 1.27 pitch on 9.30 mm row centres, 2.05 &#x00D7; 0.60 lands. Confirm solder fillets and courtyard for existing 9.779 mm board rows with 1.524 &#x00D7; 0.762 lands.
- **marking** — Pin-one dot in Figure 4-1 only. No certified package legend in this datasheet. Omit unverified text.
- **model reference** — KiCad SOIC-28W 7.5 &#x00D7; 17.9 mm, height adjusted to 2.56 mm nominal. Indicator and fillets schematic.
- **orientation** — Figure 4-1 top view. Pin 1 VSSD upper left, 14 VCCP lower left, 15 SP+ lower right, 28 VCCD upper right.
- **package reference** — Nuvoton ISD1900 Series datasheet Rev. 1.2, 1 February 2023. PDF pp. 6&#x2013;10 pins and modes, p. 21 oscillator, pp. 23&#x2013;25 limits, p. 28 300-mil SOP-28, p. 29 part ISD1932SYI, ordering number I1932SYI. Obsolete per DigiKey.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Nuvoton |
| OOMP ID | `electronic_ic_audio_voice_recorder_soic_28_wide_nuvoton_isd1932syi` |
| Type | IC |
| Package / style | soic 28 wide |
| Outline | 17.93 &#x00D7; 10.31 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | Address mode or direct mode with up to eight messages. Active low record, playback and feed-through. |
| Operating temperature | Section 7.1 specifies 0 to +50 &#x00B0;C. Check before using the wider &#x2212;40 to +85 &#x00B0;C ordering grade on p. 29. |
| Output | Differential PWM speaker driver for 8 ohms. No AUXOUT suffix. |
| Recording time | 21.3 to 64 s at 12 to 4 kHz respectively |
| Supply voltage | 2.4 to 5.5 V |





## Engineering drawings


[![Nuvoton ISD1932SYI ChipCorder PWM voice recorder and playback IC, SOP-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 7.52 mm |
| Height | 2.56 mm |
| Lead Pitch | 1.27 mm |
| Lead Thickness | 0.22 mm |
| Lead Width | 0.41 mm |
| Length | 17.9 mm |
| Maximum Height | 2.64 mm |
| Overall Width Across Leads | 10.3 mm |
| Width | 7.52 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ISD1932SYI` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VSSD | power_in |
| 2 | S0/nM1 | input |
| 3 | S1/nM2 | input |
| 4 | S2/nM3 | input |
| 5 | S3/nM4 | input |
| 6 | nPLAYL/FMC1 | input |
| 7 | E0/nM5 | input |
| 8 | VSSA | power_in |
| 9 | E1/nM6 | input |
| 10 | E2/nM7 | input |
| 11 | E3/nM8 | input |
| 12 | VSSP2 | power_in |
| 13 | SP- | output |
| 14 | VCCP | power_in |
| 15 | SP+ | output |
| 16 | VSSP1 | power_in |
| 17 | AGC | input |
| 18 | MIC+/AnaIn | input |
| 19 | MIC-/NC | input |
| 20 | ROSC | input |
| 21 | VCCA | power_in |
| 22 | nLED | output |
| 23 | nPLAYE/FMC2 | input |
| 24 | nREC/nR/P | input |
| 25 | nXCLK/FMC3 | input |
| 26 | nFT | input |
| 27 | ADDR/nDRCT | input |
| 28 | VCCD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/nuvoton-technology-corporation/ISD1932SYI/1964911)



Nuvoton ISD1900 Series datasheet Rev. 1.2, 1 February 2023. PDF pp. 6&#x2013;10 pins and modes, p. 21 oscillator, pp. 23&#x2013;25 limits, p. 28 300-mil SOP-28, p. 29 part ISD1932SYI, ordering number I1932SYI. Obsolete per DigiKey.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_audio_voice_recorder_soic_28_wide_nuvoton_isd1932syi)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `audio` |
| 4 | `voice_recorder` |
| 5 | `soic_28_wide` |
| 14 | `nuvoton` |
| 15 | `isd1932syi` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_audio_voice_recorder_soic_28_wide_nuvoton_isd1932syi.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_audio_voice_recorder_soic_28_wide_nuvoton_isd1932syi.kicad_mod) |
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
| **Soic-28w 7.5x17.9mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-28W_7.5x17.9mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_audio_voice_recorder_soic_28_wide_nuvoton_isd1932syi)



[Browse this category](../../navigation/electronic/ic/audio/voice_recorder/soic_28_wide/nuvoton/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).