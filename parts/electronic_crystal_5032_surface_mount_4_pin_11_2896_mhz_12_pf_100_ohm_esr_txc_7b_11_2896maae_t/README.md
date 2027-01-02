# TXC 7B-11.2896MAAE-T 11.2896 MHz 12 pF 5032 quartz crystal

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/crystal/5032/surface_mount/4_pin/11_2896_mhz/12_pf/100_ohm_esr/txc/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4VZBGK`** or the three words **later dutch castle**.






## Drawing and model handoff

- **assembly** — Confirm startup and drive. C7 and C9 each 12 pF yield 6 pF before stray capacitance. Verify 12 pF effective load. Series ESR table leaves 11&#x2013;12 MHz gap. Confirm 100 &#x03A9; order spec, temperature range and availability before assembly.
- **board evidence** — Tsunami and Qwiic Tsunami Y1 both specify this order and XTAL-13463. U3 pins 98/99 connect to 1/3, 2 and 4 grounded. Existing pads 1.90 &#x00D7; 1.10 on 3.70 &#x00D7; 2.30.
- **dimensions** — 5.0 &#x00D7; 3.2 &#x00D7; 0.9 mm, each &#x00B1;0.15 mm. Underside gaps 2.6 &#x00D7; 1.4, nominal pads 1.2 &#x00D7; 0.9.
- **land pattern** — TXC suggested layout. Four 2.00 &#x00D7; 1.20 pads on 3.70 &#x00D7; 2.20 centres. KiCad generic 5032 has different centres.
- **marking** — No exact lid legend verified. DigiKey shows generic blank 7B5 series and TXC shows an unrelated 24.0 example. Omit text and square.
- **model reference** — TXC PDF p. 1 case, inset lid, castellations, gold seam and four pads. Lid inset, seal thickness and bevel approximate.
- **orientation** — Top view pin 1 lower left, 3 upper right active. Pins 2 and 4 to local ground. Underside drawing shows clipped corner on pad 4.
- **package reference** — TXC 7B passive seam-sealed crystal. Ignore oscillator wording in legacy package label.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | TXC |
| OOMP ID | `electronic_crystal_5032_surface_mount_4_pin_11_2896_mhz_12_pf_100_ohm_esr_txc_7b_11_2896maae_t` |
| Type | Crystal |
| Package / style | 5032 |
| Outline | 5.0 &#x00D7; 3.2 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Drive level | 1 to 200 &#x00B5;W, 100 &#x00B5;W typical per series |
| Esr | 100 &#x03A9; per DigiKey exact order |
| Frequency | 11.2896 MHz fundamental |
| Load capacitance | 12 pF |
| Operating temperature | &#x2212;20 to +70 &#x00B0;C per order |
| Shunt capacitance | 5 pF maximum |
| Tolerance | &#x00B1;30 ppm at 25 &#x00B0;C, &#x00B1;30 ppm stability |





## Engineering drawings


[![TXC 7B-11.2896MAAE-T 11.2896 MHz 12 pF 5032 quartz crystal A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.9 mm |
| Length | 5.0 mm |
| Pad Length | 1.2 mm |
| Pad Width | 0.9 mm |
| Width | 3.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `7B-11.2896MAAE-T` |
| JLCPCB | [`C19335161`](https://jlcpcb.com/partdetail/C19335161) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | XTAL1 | passive |
| 2 | GND | passive |
| 3 | XTAL2 | passive |
| 4 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TXC 7B series p. 7 (PDF p. 1), DigiKey 887-2353-1 listed in both Tsunami board files. See queue/601_1100/evidence/683/reference.jpg for exact order data.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_crystal_5032_surface_mount_4_pin_11_2896_mhz_12_pf_100_ohm_esr_txc_7b_11_2896maae_t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `crystal` |
| 3 | `5032` |
| 4 | `surface_mount` |
| 5 | `4_pin` |
| 6 | `11_2896_mhz` |
| 7 | `12_pf` |
| 8 | `100_ohm_esr` |
| 14 | `txc` |
| 15 | `7b_11_2896maae_t` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_crystal_5032_surface_mount_4_pin_11_2896_mhz_12_pf_100_ohm_esr_txc_7b_11_2896maae_t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_crystal_5032_surface_mount_4_pin_11_2896_mhz_12_pf_100_ohm_esr_txc_7b_11_2896maae_t.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_crystal_5032_surface_mount_4_pin_11_2896_mhz_12_pf_100_ohm_esr_txc_7b_11_2896maae_t)



[Browse this category](../../navigation/electronic/crystal/5032/surface_mount/4_pin/11_2896_mhz/12_pf/100_ohm_esr/txc/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).