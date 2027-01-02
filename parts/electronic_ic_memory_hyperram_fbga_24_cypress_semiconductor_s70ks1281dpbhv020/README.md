# Cypress S70KS1281DPBHV020 128 Mbit 1.8 V HyperRAM, FBGA-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/memory/hyperram/fbga_24/cypress_semiconductor/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1OG14S`** or the three words **climb donor distance**.






## Drawing and model handoff

- **assembly** — HOLD ASSEMBLY. KS requires 1.8 V. Verify schematic and BOM. A KL device uses single-ended clock and needs a separate review. Leave RFU open.
- **board evidence** — Rank 266 U1 omits B5, C2 and C5. Its B4, D1 and E4 connect to +3V3 while B1 carries complementary clock.
- **dimensions** — 6 &#x00D7; 8 mm, 1 mm high, 24 solder balls.
- **land pattern** — KiCad 5 &#x00D7; 5 minus A1, 1 mm pitch. Include all reserved lands.
- **marking** — Table 29 fixed 7KS1281DPHV02. Rotation schematic, omit lot fields.
- **model reference** — Nominal package and truncated spherical balls per Fig. 26.
- **orientation** — A1 vacant at upper left. A2 through A5 form the first row.
- **package reference** — Cypress VAA024.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Cypress Semiconductor |
| OOMP ID | `electronic_ic_memory_hyperram_fbga_24_cypress_semiconductor_s70ks1281dpbhv020` |
| Type | IC |
| Package / style | fbga 24 |
| Outline | 6 &#x00D7; 8 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Capacity | 128 Mbit |
| Interface | HyperBus differential clock |
| Supply voltage | 1.8 V nominal |





## Engineering drawings


[![Cypress S70KS1281DPBHV020 128 Mbit 1.8 V HyperRAM, FBGA-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1 mm |
| Lead Pitch | 1 mm |
| Length | 6 mm |
| Width | 8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `S70KS1281DPBHV020` |
| JLCPCB | [`C2950741`](https://jlcpcb.com/partdetail/C2950741) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A2 | RFU | no_connect |
| A3 | CS# | input |
| A4 | RESET# | input |
| A5 | RFU | no_connect |
| B1 | CK# | input |
| B2 | CK | input |
| B3 | VSS | power_in |
| B4 | VCC | power_in |
| B5 | RFU | no_connect |
| C1 | VSSQ | power_in |
| C2 | RFU | no_connect |
| C3 | RWDS | bidirectional |
| C4 | DQ2 | bidirectional |
| C5 | RFU | no_connect |
| D1 | VCCQ | power_in |
| D2 | DQ1 | bidirectional |
| D3 | DQ0 | bidirectional |
| D4 | DQ3 | bidirectional |
| D5 | DQ4 | bidirectional |
| E1 | DQ7 | bidirectional |
| E2 | DQ6 | bidirectional |
| E3 | DQ5 | bidirectional |
| E4 | VCCQ | power_in |
| E5 | VSSQ | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Cypress 001-97964 Rev. *N. VAA024 Fig. 26, Table 29 pp. 40 and 45 printed, PDF pages 41 and 46. NRND. Package drawing carries a confidentiality notice. Check distribution before publication.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_memory_hyperram_fbga_24_cypress_semiconductor_s70ks1281dpbhv020)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `memory` |
| 4 | `hyperram` |
| 5 | `fbga_24` |
| 14 | `cypress_semiconductor` |
| 15 | `s70ks1281dpbhv020` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_memory_hyperram_fbga_24_cypress_semiconductor_s70ks1281dpbhv020.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_memory_hyperram_fbga_24_cypress_semiconductor_s70ks1281dpbhv020.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_memory_hyperram_fbga_24_cypress_semiconductor_s70ks1281dpbhv020)



[Browse this category](../../navigation/electronic/ic/memory/hyperram/fbga_24/cypress_semiconductor/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).