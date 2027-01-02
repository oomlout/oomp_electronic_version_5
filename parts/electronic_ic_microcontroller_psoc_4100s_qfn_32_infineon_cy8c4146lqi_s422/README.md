# Infineon CY8C4146LQI-S422 PSoC 4100S Cortex-M0+ 64 KB microcontroller, 32-pin QFN

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/psoc_4100s/qfn_32/infineon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9VGSPN`** or the three words **wonder layer enrich**.






## Drawing and model handoff

- **assembly** — Confirm exposed-pad ground connection and stencil. Check VCCD bypass, SWD pins, programming and firmware before substitution. Do not drive VCCD from 3.3 V.
- **board evidence** — Rank 53. Four Spectacle U1 pin maps match after rotating pin 1 to bottom left. All have 3.15 mm square grounded EP, 0.2846 &#x00D7; 0.80 lands and 5.00 mm row spacing. VDD is 3.3V, VCCD uses a separate net labelled VCC. Verify it is only locally decoupled. The original EP label maps to pad 33.
- **dimensions** — 5.00 &#x00B1;0.10 mm square, 0.55 &#x00B1;0.05 mm tall. EP 3.50 &#x00B1;0.10 mm square. Terminals 0.25 &#x00D7; 0.40 mm nominal, pitch 0.50 mm.
- **land pattern** — KiCad VQFN 5 &#x00D7; 5 mm, 0.25 &#x00D7; 0.80 mm pads on 4.90 mm row centres. EP 3.50 mm square. Check paste coverage before fabrication.
- **marking** — CY8C414 / 6LQI-S42 / 2 on three lines at https://rs.jlcpcb.com/smt-static/inner/image/component/8822586601860505600-C2948688-white.jpg. Keep just the last digit of the order on line 3. Omit date, location, trace and logo. Alignment illustrative.
- **model reference** — Figure 10 thin QFN, custom height rather than the thicker generic VQFN model. Index dot and plating illustrative.
- **orientation** — Top view. Pin 1 P1.7/VREF under the index at upper left. Number counterclockwise.
- **package reference** — Sawn 32-pin QFN. LQI-S422 industrial temperature option. Pad 33 denotes the centre exposed pad.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Infineon |
| OOMP ID | `electronic_ic_microcontroller_psoc_4100s_qfn_32_infineon_cy8c4146lqi_s422` |
| Type | IC |
| Package / style | qfn 32 |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 33 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | 48 MHz maximum |
| Gpio count | 27 |
| Memory | 64 KB flash, 8 KB SRAM |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Supply | 1.8&#x2013;5.5 V with internal regulator, 1.71&#x2013;1.89 V when externally regulated |





## Engineering drawings


[![Infineon CY8C4146LQI-S422 PSoC 4100S Cortex-M0+ 64 KB microcontroller, 32-pin QFN A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 3.5 mm |
| Height | 0.55 mm |
| Lead Pitch | 0.5 mm |
| Length | 5.0 mm |
| Maximum Height | 0.6 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CY8C4146LQI-S422` |
| JLCPCB | [`C2948688`](https://jlcpcb.com/partdetail/C2948688) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | P1.7/VREF | bidirectional |
| 2 | P2.0 | bidirectional |
| 3 | P2.1 | bidirectional |
| 4 | P2.2 | bidirectional |
| 5 | P2.3 | bidirectional |
| 6 | P2.5 | bidirectional |
| 7 | P2.6 | bidirectional |
| 8 | P2.7 | bidirectional |
| 9 | P3.0 | bidirectional |
| 10 | P3.1 | bidirectional |
| 11 | P3.2/SWDIO | bidirectional |
| 12 | P3.3/SWDCLK | bidirectional |
| 13 | P4.0 | bidirectional |
| 14 | P4.1 | bidirectional |
| 15 | P4.2 | bidirectional |
| 16 | P4.3 | bidirectional |
| 17 | P0.0 | bidirectional |
| 18 | P0.1 | bidirectional |
| 19 | P0.2 | bidirectional |
| 20 | P0.3 | bidirectional |
| 21 | P0.4 | bidirectional |
| 22 | P0.5 | bidirectional |
| 23 | P0.6 | bidirectional |
| 24 | XRES | input |
| 25 | VCCD | passive |
| 26 | VSSD | power_in |
| 27 | VDD | power_in |
| 28 | VSSA | power_in |
| 29 | P1.0 | bidirectional |
| 30 | P1.1 | bidirectional |
| 31 | P1.2 | bidirectional |
| 32 | P1.3 | bidirectional |
| 33 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Infineon 002-00122 Rev. *P 2023-01-23, pin list pp. 15&#x2013;16, power modes section 4, ordering table p. 47, drawing 001-42168 figure 10 p. 52.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_psoc_4100s_qfn_32_infineon_cy8c4146lqi_s422)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `psoc_4100s` |
| 5 | `qfn_32` |
| 14 | `infineon` |
| 15 | `cy8c4146lqi_s422` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_psoc_4100s_qfn_32_infineon_cy8c4146lqi_s422.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_psoc_4100s_qfn_32_infineon_cy8c4146lqi_s422.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_psoc_4100s_qfn_32_infineon_cy8c4146lqi_s422)



[Browse this category](../../navigation/electronic/ic/microcontroller/psoc_4100s/qfn_32/infineon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).