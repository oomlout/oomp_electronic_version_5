# Renesas IDT 5P49V60A000NLG28 VersaClock 6E programmable clock generator, 24-VFQFPN

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/clock_management/programmable_clock_generator/vfqfpn_24/renesas/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1D9JTB`** or the three words **cart network flower**.






## Drawing and model handoff

- **assembly** — Check factory OTP contents and revision before substituting. Keep VDDA and VDDD equal. Ground EP. Confirm JP2 state, reference, bus address and output loading. Single-ended drive on XIN/REF limited to 1.2 V.
- **board evidence** — SparkFun Clock Generator BOB-15734 U1 IC-14612 R270. Map P1&#x2013;P24 by number and GND to 25. VDD rails 3.3 V, CLKSEL grounded, Y1 16 MHz and C10/C12 12 pF, 8/9 on Qwiic and 24 on JP2.
- **dimensions** — 4 &#x00D7; 4 mm at 0.5 pitch. Height 0.8&#x2013;1.0 mm. EP 2.5&#x2013;2.7 square, C0.35 at 1. Terminal width 0.18&#x2013;0.30 and length 0.4 &#x00B1;0.1.
- **land pattern** — IDT 0.55 &#x00D7; 0.25 lands at &#x00B1;1.875 with 4.3 outer span, EP 2.6. Original EAGLE lands at &#x2212;1.90 and +1.85. KiCad 0.825 &#x00D7; 0.25 at &#x00B1;1.9375 with same pitch and EP size but longer toes. Check clearance and paste.
- **marking** — Page 25 V60A2. Rotate clockwise 90&#x00B0; from lower-left dot to upper-left index. Omit dash code line pending board configuration confirmation and all production fields. BOB-15734 photos lack sufficient detail.
- **model reference** — KiCad 4 &#x00D7; 4 EP2.6 QFN native 0.77 height adapted to nominal 0.90 for display. Wettable steps and pad chamfer illustrative.
- **orientation** — Package top pin 1 upper left. 1&#x2013;6 down left, 7&#x2013;12 across bottom, 13&#x2013;18 up right and 19&#x2013;24 across top right to left. Centre pad 25 GND. 8 returns data on reads. 24 is a strap then reference output.
- **package reference** — NLG24S3 wettable flank. PSC-4192-07 Rev 03 pp. 27&#x2013;28. A silicon, dash 000, NLG28 reel candidate.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Renesas |
| OOMP ID | `electronic_ic_clock_management_programmable_clock_generator_vfqfpn_24_renesas_5p49v60a000nlg28` |
| Type | IC |
| Package / style | vfqfpn 24 |
| Outline | 4 &#x00D7; 4 mm |
| Documented pins | 25 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Configuration | I&#x00B2;C or four banks of OTP |
| Operating temperature | &#x2212;40 to +105 &#x00B0;C |
| Output pairs | 4 |
| Outputs | LVDS, LVPECL, HCSL or LVCMOS plus reference output |
| Status | Obsolete per DigiKey |
| Supply voltage | 1.8, 2.5 or 3.3 V |





## Engineering drawings


[![Renesas IDT 5P49V60A000NLG28 VersaClock 6E programmable clock generator, 24-VFQFPN A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.6 mm |
| Exposed Pad Width | 2.6 mm |
| Height | 0.9 mm |
| Length | 4 mm |
| Pitch | 0.5 mm |
| Terminal Length | 0.4 mm |
| Terminal Width | 0.24 mm |
| Width | 4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `5P49V60A000NLG28` |
| JLCPCB | [`C20350494`](https://jlcpcb.com/partdetail/C20350494) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CLKIN | input |
| 2 | CLKINB | input |
| 3 | XOUT | output |
| 4 | XIN/REF | input |
| 5 | VDDA | power_in |
| 6 | CLKSEL | input |
| 7 | SD/OE | input |
| 8 | SEL1/SDA | bidirectional |
| 9 | SEL0/SCL | input |
| 10 | VDDO4 | power_in |
| 11 | OUT4 | output |
| 12 | OUT4B | output |
| 13 | OUT3B | output |
| 14 | OUT3 | output |
| 15 | VDDO3 | power_in |
| 16 | OUT2B | output |
| 17 | OUT2 | output |
| 18 | VDDO2 | power_in |
| 19 | OUT1B | output |
| 20 | OUT1 | output |
| 21 | VDDO1 | power_in |
| 22 | VDDD | power_in |
| 23 | VDDO0 | power_in |
| 24 | OUT0_SEL_I2CB | bidirectional |
| 25 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



IDT 5P49V60 dated March 8 2019 from SparkFun 15734, pp. 3&#x2013;4, 25, 27&#x2013;28. A000 reel candidate listed obsolete by DigiKey. Confirm factory programming separately.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_clock_management_programmable_clock_generator_vfqfpn_24_renesas_5p49v60a000nlg28)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `clock_management` |
| 4 | `programmable_clock_generator` |
| 5 | `vfqfpn_24` |
| 14 | `renesas` |
| 15 | `5p49v60a000nlg28` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_clock_management_programmable_clock_generator_vfqfpn_24_renesas_5p49v60a000nlg28.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_clock_management_programmable_clock_generator_vfqfpn_24_renesas_5p49v60a000nlg28.kicad_mod) |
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
| **Qfn-24-1ep 4x4mm p0.5mm ep2.6x2.6mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_clock_management_programmable_clock_generator_vfqfpn_24_renesas_5p49v60a000nlg28)



[Browse this category](../../navigation/electronic/ic/clock_management/programmable_clock_generator/vfqfpn_24/renesas/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).