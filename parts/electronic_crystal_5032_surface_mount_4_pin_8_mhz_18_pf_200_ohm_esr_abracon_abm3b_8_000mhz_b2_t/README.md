# Abracon ABM3B-8.000MHZ-B2-T 8 MHz 18 pF 5032 quartz crystal

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/crystal/5032/surface_mount/4_pin/8_mhz/18_pf/200_ohm_esr/abracon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8SRDLS`** or the three words **thunder art dose**.






## Drawing and model handoff

- **assembly** — Hold assembly. Review case grounds and copper fit. Effective load before parasitics is 11 pF on Fio and 9 pF on UBW32. Confirm load target, startup margin at 200 &#x03A9; and drive before substitution.
- **board evidence** — Rank 654. Fio V3 Y2 ATmega32U4 pins 16/17 with 22 pF each. Both UBW32 versions Q1 OSC1/2 with 18 pF each on C14/C15, verified in original EAGLE and KiCad PCBs. Active 1 and 3, floating 2 and 4. Exact order unknown.
- **dimensions** — 5.0 &#x00B1;0.1 &#x00D7; 3.2 &#x00B1;0.1 mm, maximum 1.1 high, pad size 1.2 &#x00D7; 0.8 nominal.
- **land pattern** — Use p.2 KiCad pattern, 1.80 &#x00D7; 1.20 lands on 4.00 &#x00D7; 2.40 centres. All three legacy boards use 1.90 &#x00D7; 1.10 on 3.70 &#x00D7; 2.30 instead.
- **marking** — C83312 exact order photograph in queue/601_1100/evidence/654/photo.jpg shows 8.000 above ABM3B, corresponding to p.2. Omit variable trailing code. Typeface and spacing illustrative.
- **model reference** — Same reviewed KiCad ABM3B STEP as rank 47. Colour boundaries at 0.02 and 0.80 mm. Standard height only.
- **orientation** — Top view 1 lower left, 3 upper right. Pads 2 and 4 case ground. Bevel at 1 or 4.
- **package reference** — ABM3B standard height and load, B temperature, 2 tolerance, T reel.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Abracon |
| OOMP ID | `electronic_crystal_5032_surface_mount_4_pin_8_mhz_18_pf_200_ohm_esr_abracon_abm3b_8_000mhz_b2_t` |
| Type | Crystal |
| Package / style | 5032 |
| Outline | 5.0 &#x00D7; 3.2 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Drive level | 10 &#x00B5;W typical, 100 &#x00B5;W maximum |
| Esr | 200 &#x03A9; maximum |
| Frequency | 8 MHz fundamental |
| Load capacitance | 18 pF |
| Operating temperature | &#x2212;20 to +70 &#x00B0;C |
| Shunt capacitance | 7 pF max |
| Tolerance | &#x00B1;20 ppm at 25 &#x00B0;C, &#x00B1;50 ppm stability |





## Engineering drawings


[![Abracon ABM3B-8.000MHZ-B2-T 8 MHz 18 pF 5032 quartz crystal A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.1 mm |
| Length | 5.0 mm |
| Pad Length | 1.2 mm |
| Pad Width | 0.8 mm |
| Width | 3.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ABM3B-8.000MHZ-B2-T` |
| JLCPCB | [`C83312`](https://jlcpcb.com/partdetail/C83312) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | XTAL1 | passive |
| 2 | GND | passive |
| 3 | XTAL2 | passive |
| 4 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Abracon ABM3B rev 2015-08-25 via C83312. Page 1 Table 1 ESR, p.2 options, dimensions and case connections. See queue/601_1100/evidence/654/photo.jpg for lid marking.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_crystal_5032_surface_mount_4_pin_8_mhz_18_pf_200_ohm_esr_abracon_abm3b_8_000mhz_b2_t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `crystal` |
| 3 | `5032` |
| 4 | `surface_mount` |
| 5 | `4_pin` |
| 6 | `8_mhz` |
| 7 | `18_pf` |
| 8 | `200_ohm_esr` |
| 14 | `abracon` |
| 15 | `abm3b_8_000mhz_b2_t` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_crystal_5032_surface_mount_4_pin_8_mhz_18_pf_200_ohm_esr_abracon_abm3b_8_000mhz_b2_t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_crystal_5032_surface_mount_4_pin_8_mhz_18_pf_200_ohm_esr_abracon_abm3b_8_000mhz_b2_t.kicad_mod) |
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
| **Crystal smd abracon abm3b-4pin 5.0x3.2mm** | — | [STEP](data/kicad_models/Crystal.3dshapes/Crystal_SMD_Abracon_ABM3B-4Pin_5.0x3.2mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_crystal_5032_surface_mount_4_pin_8_mhz_18_pf_200_ohm_esr_abracon_abm3b_8_000mhz_b2_t)



[Browse this category](../../navigation/electronic/crystal/5032/surface_mount/4_pin/8_mhz/18_pf/200_ohm_esr/abracon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).