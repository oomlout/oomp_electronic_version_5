# Murata CSTCR4M00G53-R0 4 MHz ceramic resonator with 15 pF load capacitors

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/crystal/4520/surface_mount/3_pin/ceramic_resonator/4_mhz/15_pf/murata_electronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1U7TJE`** or the three words **connect camera swift**.






## Drawing and model handoff

- **assembly** — Proposed manufacturer and load value for the generic 4 MHz entry. Verify startup margin, MCU fuse selection, frequency and 15 pF load across supply and temperature before substitution.
- **board evidence** — SparkFun BadgerStick Y1 R90 XTAL-12492. Pad 1 to ATmega328P U2 pin 7 on N$5, 2 grounded and 3 to U2 pin 8 on N$6. No external load capacitors on these nets.
- **dimensions** — Sheet p. 1. 4.5 &#x00B1;0.1 &#x00D7; 2 &#x00B1;0.1, height 1.15 &#x00B1;0.05. Cap width 1.4 maximum. Substrate 0.4 &#x00B1;0.05. End metallisation 0.8 &#x00B1;0.1 on 1.5 &#x00B1;0.1 pitch.
- **land pattern** — KiCad CSTCR master. Two outer lands and a narrow bridge per terminal. SparkFun uses 0.4 &#x00D7; 1.6 centre strips plus six outer copper rectangles. Compare complete pattern, not only imported pad extents.
- **marking** — C22122 top photo shows 400 at left. Retain only the frequency digits. Omit the following EIAJ monthly code and dot. Do not use the code to infer polarity.
- **model reference** — Cap, pale substrate and wrap contacts from p. 1 and exact product photograph. Lid radii and plating thickness illustrative.
- **orientation** — Top view as printed on p. 1 has terminal 1 at right and ground at centre. KiCad footprint has 1 at the top. Rotate footprint to place 1 on the correct oscillator net.
- **package reference** — Murata CERALOCK CSTCR series. Surface mount ceramic resonator with two integral capacitors and three terminals.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Murata Electronics |
| OOMP ID | `electronic_crystal_4520_surface_mount_3_pin_ceramic_resonator_4_mhz_15_pf_murata_electronics_cstcr4m00g53_r0` |
| Type | Crystal |
| Package / style | 4520 |
| Outline | 4.5 &#x00D7; 2 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Aging | &#x00B1;0.1% |
| Built in load capacitance pf | 15 |
| Frequency | 4.000 MHz |
| Initial tolerance | &#x00B1;0.5% |
| Operating temperature | &#x2212;20 to +80 &#x00B0;C |
| Resonant impedance ohm | 60 |
| Temperature stability | &#x00B1;0.2% |
| Washing | Not allowed |





## Engineering drawings


[![Murata CSTCR4M00G53-R0 4 MHz ceramic resonator with 15 pF load capacitors A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.15 mm |
| Length | 4.5 mm |
| Substrate Thickness | 0.4 mm |
| Terminal Pitch | 1.5 mm |
| Terminal Width | 0.8 mm |
| Width | 2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CSTCR4M00G53-R0` |
| JLCPCB | [`C22122`](https://jlcpcb.com/partdetail/C22122) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OSC1 | passive |
| 2 | GND | passive |
| 3 | OSC2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Murata product sheet dated 2016-12-21, outline on p. 1 and electrical specification on p. 2. Candidate for SparkFun XTAL-12492. Check current approval specification and oscillator matching.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_crystal_4520_surface_mount_3_pin_ceramic_resonator_4_mhz_15_pf_murata_electronics_cstcr4m00g53_r0)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `crystal` |
| 3 | `4520` |
| 4 | `surface_mount` |
| 5 | `3_pin` |
| 6 | `ceramic_resonator` |
| 7 | `4_mhz` |
| 8 | `15_pf` |
| 14 | `murata_electronics` |
| 15 | `cstcr4m00g53_r0` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_crystal_4520_surface_mount_3_pin_ceramic_resonator_4_mhz_15_pf_murata_electronics_cstcr4m00g53_r0.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_crystal_4520_surface_mount_3_pin_ceramic_resonator_4_mhz_15_pf_murata_electronics_cstcr4m00g53_r0.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_crystal_4520_surface_mount_3_pin_ceramic_resonator_4_mhz_15_pf_murata_electronics_cstcr4m00g53_r0)



[Browse this category](../../navigation/electronic/crystal/4520/surface_mount/3_pin/ceramic_resonator/4_mhz/15_pf/murata_electronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).