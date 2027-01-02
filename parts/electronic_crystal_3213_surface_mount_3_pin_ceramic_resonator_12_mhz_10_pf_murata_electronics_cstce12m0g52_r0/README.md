# Murata CSTCE12M0G52-R0 12 MHz ceramic resonator with 10 pF load capacitors

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/crystal/3213/surface_mount/3_pin/ceramic_resonator/12_mhz/10_pf/murata_electronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6I0JAX`** or the three words **pledge situate ritual**.






## Drawing and model handoff

- **assembly** — Do not wash. Check load, startup margin and ground net on the target oscillator.
- **board evidence** — Guide rank 23. All 12 layouts have 1.2 mm spacing and centre ground or AGND. One explicitly mentions CSTCR, so do not substitute CSTCE for it without a BOM check.
- **dimensions** — 3.20 &#x00B1;0.15 &#x00D7; 1.30 &#x00B1;0.15 &#x00D7; 0.70 &#x00B1;0.10 mm. Terminal width 0.40 &#x00B1;0.10 mm.
- **land pattern** — Murata P17E-18 PDF p. 7, G-series 0.40 &#x00D7; 1.90 to 2.10 mm lands on 1.20 mm centres. KiCad uses 0.40 &#x00D7; 1.90 mm.
- **marking** — Illustrative prefix Z0 on the left of the cap. The exact listing photograph C91580 reads Z0E followed by a dot. Omit trailing characters and any dot, whose roles are undocumented. Murata does not guarantee a fixed code in the saved specification.
- **model reference** — KiCad CSTxExxV STEP has 1.20 mm contact centres despite the filename. Scale 3.20 &#x00D7; 1.35 &#x00D7; 0.90 mm to the G-series nominal envelope. Cap finish, wrap and typeface approximate.
- **orientation** — Centre terminal 2 is ground. Oscillator connections 1 and 3 are at opposite ends. Drawing underside reads 3, 2, 1 left to right.
- **package reference** — CSTCE G-series with internal capacitors, 180 mm reel. Not the V-series land pattern.
- **photo reference** — https://rs.jlcpcb.com/smt-static/inner/image/component/8822082994694131712-C91580/C91580-%E6%AD%A3%E9%9D%A2.jpg


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Murata Electronics |
| OOMP ID | `electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_12_mhz_10_pf_murata_electronics_cstce12m0g52_r0` |
| Type | Crystal |
| Package / style | 3213 |
| Outline | 3.20 &#x00D7; 1.30 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Aging | &#x00B1;0.1% |
| Built in load capacitance | 10 pF |
| Frequency | 12 MHz |
| Frequency tolerance | &#x00B1;0.5% |
| Operating temperature | -20 to +80 &#x00B0;C |
| Resonant impedance | 30 &#x03A9; |
| Temperature characteristic | &#x00B1;0.2% |





## Engineering drawings


[![Murata CSTCE12M0G52-R0 12 MHz ceramic resonator with 10 pF load capacitors A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.7 mm |
| Length | 3.2 mm |
| Terminal Pitch | 1.2 mm |
| Terminal Width | 0.4 mm |
| Width | 1.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CSTCE12M0G52-R0` |
| JLCPCB | [`C91580`](https://jlcpcb.com/partdetail/C91580) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OSC1 | passive |
| 2 | GND | passive |
| 3 | OSC2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Murata CSTCE12M0G52-R0 product sheet. Outline, terminal arrangement and reel p. 1, ratings p. 2. Confirm current approval specification before ordering.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_12_mhz_10_pf_murata_electronics_cstce12m0g52_r0)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `crystal` |
| 3 | `3213` |
| 4 | `surface_mount` |
| 5 | `3_pin` |
| 6 | `ceramic_resonator` |
| 7 | `12_mhz` |
| 8 | `10_pf` |
| 14 | `murata_electronics` |
| 15 | `cstce12m0g52_r0` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_12_mhz_10_pf_murata_electronics_cstce12m0g52_r0.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_12_mhz_10_pf_murata_electronics_cstce12m0g52_r0.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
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
| **Resonator smd murata cstxexxv-3pin 3.0x1.1mm** | — | [STEP](data/kicad_models/Crystal.3dshapes/Resonator_SMD_Murata_CSTxExxV-3Pin_3.0x1.1mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_12_mhz_10_pf_murata_electronics_cstce12m0g52_r0)



[Browse this category](../../navigation/electronic/crystal/3213/surface_mount/3_pin/ceramic_resonator/12_mhz/10_pf/murata_electronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).