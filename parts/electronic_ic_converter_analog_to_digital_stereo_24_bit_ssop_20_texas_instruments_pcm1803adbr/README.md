# Texas Instruments PCM1803ADBR 24-bit 96 kHz stereo audio ADC SSOP-20

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/converter/analog_to_digital_stereo_24_bit/ssop_20/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`716JXF`** or the three words **reflect vibrant large**.






## Drawing and model handoff

- **assembly** — Tie TEST to DGND, verify SJ3 joins grounds within &#x00B1;0.1 V. Check MODE and FMT straps, clock and power-down state. Decouple both reference pins to AGND.
- **board evidence** — BOB-09365 U3 matches VINL/R, VREF1 C13/14, VREF2 C11/12, 5 V and analog GND, PDWN and BPAS, TEST to DGND, LRCK/BCK/DOUT, DGND and 3V3, SCKI U4.3, OSR GND, FMT0/1 and MD0/1. Carrier unconfirmed.
- **dimensions** — Body 6.9&#x2013;7.5 &#x00D7; 5.0&#x2013;5.6, 7.4&#x2013;8.2 lead span, 2 maximum height. Lead width 0.22&#x2013;0.38.
- **land pattern** — DB example 1.85 &#x00D7; 0.45 at 7.0 centres. KiCad 1.90 &#x00D7; 0.40 at 7.0. SparkFun rotated 90&#x00B0; clockwise relative to KiCad, 1.50 &#x00D7; 0.40 at 7.25. Review toe and heel.
- **marking** — PCM1803A per TI p. 22. Photo supports direction and line layout. Omit Burr-Brown logo and trace row.
- **model reference** — KiCad SSOP-20 with height scaled from 2.1 to 2.0 to stay within DB maximum. Index and lettering approximate.
- **orientation** — Pin one VINL is upper left in vertical footprint and lower left with text upright, as on SparkFun photo.
- **package reference** — DB0020A NiPdAu reel 2000 selected. PCM1803ADB tube also listed. README specifies A revision despite PCM1803SMD board library.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_converter_analog_to_digital_stereo_24_bit_ssop_20_texas_instruments_pcm1803adbr` |
| Type | IC |
| Package / style | ssop 20 |
| Outline | 7.2 &#x00D7; 5.3 mm |
| Documented pins | 20 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | 8.192&#x2013;49.152 MHz |
| Inputs | Stereo single-ended, 3 Vpp full scale |
| Sample rate | 32&#x2013;96 kHz |
| Supply | 4.5&#x2013;5.5 V analog, 2.7&#x2013;3.6 V digital |
| Temperature | Recommended &#x2212;25 to +85 &#x00B0;C, order addendum &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Texas Instruments PCM1803ADBR 24-bit 96 kHz stereo audio ADC SSOP-20 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.0 mm |
| Lead Pitch | 0.65 mm |
| Length | 7.2 mm |
| Maximum Height | 2.0 mm |
| Overall Width Across Leads | 7.8 mm |
| Width | 5.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PCM1803ADBR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VINL | input |
| 2 | VINR | input |
| 3 | VREF1 | passive |
| 4 | VREF2 | passive |
| 5 | VCC | power_in |
| 6 | AGND | power_in |
| 7 | ~{PDWN} | input |
| 8 | BYPAS | input |
| 9 | TEST | input |
| 10 | LRCK | bidirectional |
| 11 | BCK | bidirectional |
| 12 | DOUT | output |
| 13 | DGND | power_in |
| 14 | VDD | power_in |
| 15 | SCKI | input |
| 16 | OSR | input |
| 17 | FMT0 | input |
| 18 | FMT1 | input |
| 19 | MODE0 | input |
| 20 | MODE1 | input |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/PCM1803A/part-details/PCM1803ADBR)



TI SLES142B pp. 1, 3&#x2013;4, 19&#x2013;20, 22, 27&#x2013;29 and SparkFun BOB-09365 README with image 09365-01 saved at queue/301_600/evidence/533/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_converter_analog_to_digital_stereo_24_bit_ssop_20_texas_instruments_pcm1803adbr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `converter` |
| 4 | `analog_to_digital_stereo_24_bit` |
| 5 | `ssop_20` |
| 14 | `texas_instruments` |
| 15 | `pcm1803adbr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_converter_analog_to_digital_stereo_24_bit_ssop_20_texas_instruments_pcm1803adbr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_converter_analog_to_digital_stereo_24_bit_ssop_20_texas_instruments_pcm1803adbr.kicad_mod) |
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
| **Ssop-20 5.3x7.2mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SSOP-20_5.3x7.2mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_converter_analog_to_digital_stereo_24_bit_ssop_20_texas_instruments_pcm1803adbr)



[Browse this category](../../navigation/electronic/ic/converter/analog_to_digital_stereo_24_bit/ssop_20/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).