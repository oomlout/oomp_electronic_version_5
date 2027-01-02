# Texas Instruments PCM5122PWR stereo audio DAC, 2 V RMS line output, TSSOP-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/audio/stereo_dac/tssop_28/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6L1LKC`** or the three words **potato approve cannon**.






## Drawing and model handoff

- **assembly** — Verify straps on MODE1 and MODE2, clock source, LDOO bypass and charge pump loop.
- **board evidence** — Adafruit U1. Pins 6/7 feed R4/R6, 10 DEMP via R8 and C3, C2 on 2/4, 3.3 V on 1 and 28 with AVDD after FB1. Pin functions mode dependent. Reel unconfirmed.
- **dimensions** — Body 4.3-4.5 x 9.6-9.8 mm, lead span 6.2-6.6, height 1.20 maximum.
- **land pattern** — KiCad 1.475 x 0.4 at 5.725 spacing. Source SSOP-28N 1.57 x 0.41 at 5.74. Verify toe and paste.
- **marking** — PCM5122 per p. 115 and photo. Omit logo and two trace lines.
- **model reference** — KiCad TSSOP-28 4.4 x 9.7 mm at 1.10 mm height, dot style approximate.
- **orientation** — Rotate Adafruit photo 180 degrees for pin 1 upper left. Text runs down the right side.
- **package reference** — PW 28-pin TSSOP per order table and mechanical drawing 4040064-7/G. Ignore inconsistent RHB headings on p. 5.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_audio_stereo_dac_tssop_28_texas_instruments_pcm5122pwr` |
| Type | IC |
| Package / style | tssop 28 |
| Outline | 6.4 &#x00D7; 9.7 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Finish | NiPdAu |
| Interface | I2S, hardware straps or I2C or SPI control |
| Packaging | 2000 per reel |
| Supply | CPVDD 3.1-3.46 V, AVDD 3.0-3.46 V in VCOM or 3.2-3.46 V in VREF, DVDD 1.65-1.95 or 3.1-3.46 V |
| Temperature | -25 to +85 C |





## Engineering drawings


[![Texas Instruments PCM5122PWR stereo audio DAC, 2 V RMS line output, TSSOP-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 4.4 mm |
| Height | 1.1 mm |
| Lead Pitch | 0.65 mm |
| Length | 6.4 mm |
| Width | 9.7 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PCM5122PWR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CPVDD | power_in |
| 2 | CAPP | passive |
| 3 | CPGND | power_in |
| 4 | CAPM | passive |
| 5 | VNEG | power_out |
| 6 | OUTL | output |
| 7 | OUTR | output |
| 8 | AVDD | power_in |
| 9 | AGND | power_in |
| 10 | VCOM/DEMP | bidirectional |
| 11 | SDA/MOSI/ATT2 | bidirectional |
| 12 | SCL/MC/ATT1 | bidirectional |
| 13 | GPIO5/ATT0 | bidirectional |
| 14 | GPIO4/MAST | bidirectional |
| 15 | GPIO3/AGNS | bidirectional |
| 16 | ADR2/GPIO2/DOUT | bidirectional |
| 17 | MODE1 | input |
| 18 | MODE2/MS | input |
| 19 | GPIO6/FLT | bidirectional |
| 20 | SCK | input |
| 21 | BCK | input |
| 22 | DIN | input |
| 23 | LRCK | input |
| 24 | ADR1/MISO/FMT | bidirectional |
| 25 | XSMT | input |
| 26 | LDOO | power_out |
| 27 | DGND | power_in |
| 28 | DVDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/PCM5122)



TI SLAS763C pp. 5-7, package addendum 10-Nov-2025 p. 115 and mechanical data p. 120. Adafruit 6421-04 overhead image in queue/301_600/evidence/474/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_audio_stereo_dac_tssop_28_texas_instruments_pcm5122pwr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `audio` |
| 4 | `stereo_dac` |
| 5 | `tssop_28` |
| 14 | `texas_instruments` |
| 15 | `pcm5122pwr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_audio_stereo_dac_tssop_28_texas_instruments_pcm5122pwr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_audio_stereo_dac_tssop_28_texas_instruments_pcm5122pwr.kicad_mod) |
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
| **Tssop-28 4.4x9.7mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/TSSOP-28_4.4x9.7mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_audio_stereo_dac_tssop_28_texas_instruments_pcm5122pwr)



[Browse this category](../../navigation/electronic/ic/audio/stereo_dac/tssop_28/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).