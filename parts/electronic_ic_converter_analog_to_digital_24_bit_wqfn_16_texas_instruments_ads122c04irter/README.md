# Texas Instruments ADS122C04IRTER four-channel 24-bit delta-sigma ADC with I&#x00B2;C, WQFN-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/converter/analog_to_digital_24_bit/wqfn_16/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1FIAAZ`** or the three words **caution fold phone**.






## Drawing and model handoff

- **assembly** — Connect exposed pad 17 to AVSS. Recheck source solder coverage for 0.80 mm pad. Review analog and digital return paths, reference polarity and bypass.
- **board evidence** — Adafruit IC1 WQFN16 references ADS7924. All 16 functions match including REF polarity. THERM AGND maps to 17 AVSS. Perimeter 0.28 &#x00D7; 0.85 at 1.475. Original 1.65 square thermal pad exceeds 0.8 recommendation. No automatic fit approval or reel confirmation.
- **dimensions** — 3.00 &#x00B1;0.15 mm body, 0.70&#x2013;0.80 tall. 0.8 &#x00B1;0.1 exposed pad. 0.24 &#x00D7; 0.4 nominal leads, 0.5 pitch.
- **land pattern** — TI layout p. 2 lands 0.24 &#x00D7; 0.60 at 1.4 from centre. KiCad RTE0016D lands 0.25 &#x00D7; 0.875 at 1.4375, longer toes. Both 0.8 EP. Check stencil.
- **marking** — 122C per package option addendum p. 1 ADS122C04IRTER. Placement illustrative. Omit logos and production codes.
- **model reference** — TI RTE0016D display model, 0.8 mm exposed pad and pin-one chamfer. Rounded contact ends, exposed tips, mould radius and dot illustrative.
- **orientation** — Top with dot upper left and reset on pin 1. Rotate board pattern clockwise by 90 degrees into KiCad orientation. Bottom view reflected.
- **package reference** — RTE0016D WQFN 16 plus pad, 3000 per reel, NiPdAu. Exclude PW and alternate pack counts.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_converter_analog_to_digital_24_bit_wqfn_16_texas_instruments_ads122c04irter` |
| Type | IC |
| Package / style | wqfn 16 |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Inputs | Four single-ended or two differential |
| Interface | I2C, two address inputs |
| Resolution bits | 24 |
| Samples per second | 2000 |
| Supply | 2.3 to 5.5 V |
| Temperature | -40 to +125 &#x00B0;C |





## Engineering drawings


[![Texas Instruments ADS122C04IRTER four-channel 24-bit delta-sigma ADC with I&#x00B2;C, WQFN-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 0.8 mm |
| Exposed Pad Width | 0.8 mm |
| Height | 0.75 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.0 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ADS122C04IRTER` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{RESET} | input |
| 2 | DGND | power_in |
| 3 | AVSS | power_in |
| 4 | AIN3 | input |
| 5 | AIN2 | input |
| 6 | REFN | input |
| 7 | REFP | input |
| 8 | AIN1 | input |
| 9 | AIN0 | input |
| 10 | AVDD | power_in |
| 11 | DVDD | power_in |
| 12 | ~{DRDY} | output |
| 13 | SDA | bidirectional |
| 14 | SCL | input |
| 15 | A0 | input |
| 16 | A1 | input |
| 17 | EP_AVSS | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/es-mx/ADS122C04/part-details/ADS122C04IRTER)



TI ADS122C04 package option addendum 10-Nov-2025 p. 1, marking and order. TI QFND298F 4219118/A RTE0016D pp. 1&#x2013;3 saved as queue/301_600/evidence/411/package.pdf. Device specification SBAS751 section 5 reviewed online at https://www.ti.com/document-viewer/ADS122C04/datasheet#pin-configuration-and-functions-sbas7512461/SBAS7512461 . Device PDF including order table p. 66 in queue/301_600/evidence/411/family.pdf.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_converter_analog_to_digital_24_bit_wqfn_16_texas_instruments_ads122c04irter)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `converter` |
| 4 | `analog_to_digital_24_bit` |
| 5 | `wqfn_16` |
| 14 | `texas_instruments` |
| 15 | `ads122c04irter` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_converter_analog_to_digital_24_bit_wqfn_16_texas_instruments_ads122c04irter.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_converter_analog_to_digital_24_bit_wqfn_16_texas_instruments_ads122c04irter.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_converter_analog_to_digital_24_bit_wqfn_16_texas_instruments_ads122c04irter)



[Browse this category](../../navigation/electronic/ic/converter/analog_to_digital_24_bit/wqfn_16/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).