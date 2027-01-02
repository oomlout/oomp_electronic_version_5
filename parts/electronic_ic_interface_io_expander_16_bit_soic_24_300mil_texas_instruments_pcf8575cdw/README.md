# Texas Instruments PCF8575CDW 16-bit I&#x00B2;C port expander wide SOIC-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/io_expander_16_bit/soic_24_300mil/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1CIV9Q`** or the three words **card found identify**.






## Drawing and model handoff

- **assembly** — HOLD ASSEMBLY. Confirm C variant, 5 V rail, logic levels and external pull-ups for high port levels before fitting. The photographed PCF8575 has different port behaviour.
- **board evidence** — BOB-08130 U1 schematic specifies C. Photo 08130-01 reads PCF8575 without C. Address jumpers to 21/2/3, INT 1, SDA 23, SCL 22. Host PO0&#x2013;PO7 denote P00&#x2013;P07.
- **dimensions** — Body 15.20&#x2013;15.60 &#x00D7; 7.40&#x2013;7.60. Height 2.65 max. Span 9.97&#x2013;10.63.
- **land pattern** — KiCad 2.05 &#x00D7; 0.60 on 9.30 row centres. Host 2.032 &#x00D7; 0.5842 on 10.16 centres, origin offset by 0.635. Check toe and heel.
- **marking** — TI p. 25 specifies PCF8575C. Text placement illustrative. Exclude G4 and production codes from the non-C photo.
- **model reference** — KiCad SOIC-24W stock body, display height 2.35 illustrative within the maximum. Pin index and lettering approximate.
- **orientation** — Pin 1 at upper left in the vertical footprint, lower left for the illustrated horizontal text.
- **package reference** — DW 24 leads, NiPdAu, tube of 25 per TI addendum. Carrier selection for catalogue only.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_interface_io_expander_16_bit_soic_24_300mil_texas_instruments_pcf8575cdw` |
| Type | IC |
| Package / style | soic 24 300mil |
| Outline | 15.4 &#x00D7; 7.5 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C up to 400 kHz |
| Ports | 16 open-drain I/O, high impedance at power-on |
| Supply voltage | 4.5&#x2013;5.5 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Texas Instruments PCF8575CDW 16-bit I&#x00B2;C port expander wide SOIC-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.35 mm |
| Lead Pitch | 1.27 mm |
| Length | 15.4 mm |
| Maximum Height | 2.65 mm |
| Overall Width Across Leads | 10.3 mm |
| Width | 7.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PCF8575CDW` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{INT} | open_collector |
| 2 | A1 | input |
| 3 | A2 | input |
| 4 | P00 | bidirectional |
| 5 | P01 | bidirectional |
| 6 | P02 | bidirectional |
| 7 | P03 | bidirectional |
| 8 | P04 | bidirectional |
| 9 | P05 | bidirectional |
| 10 | P06 | bidirectional |
| 11 | P07 | bidirectional |
| 12 | GND | power_in |
| 13 | P10 | bidirectional |
| 14 | P11 | bidirectional |
| 15 | P12 | bidirectional |
| 16 | P13 | bidirectional |
| 17 | P14 | bidirectional |
| 18 | P15 | bidirectional |
| 19 | P16 | bidirectional |
| 20 | P17 | bidirectional |
| 21 | A0 | input |
| 22 | SCL | input |
| 23 | SDA | bidirectional |
| 24 | VCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/PCF8575C)



TI PCF8575C SCPS123F pp. 1, 3&#x2013;5, 25, 38. SparkFun BOB-08130 photo queue/301_600/evidence/563/photo.jpg shows the other device.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_io_expander_16_bit_soic_24_300mil_texas_instruments_pcf8575cdw)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `io_expander_16_bit` |
| 5 | `soic_24_300mil` |
| 14 | `texas_instruments` |
| 15 | `pcf8575cdw` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_io_expander_16_bit_soic_24_300mil_texas_instruments_pcf8575cdw.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_io_expander_16_bit_soic_24_300mil_texas_instruments_pcf8575cdw.kicad_mod) |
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
| **Soic-24w 7.5x15.4mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-24W_7.5x15.4mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_io_expander_16_bit_soic_24_300mil_texas_instruments_pcf8575cdw)



[Browse this category](../../navigation/electronic/ic/interface/io_expander_16_bit/soic_24_300mil/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).