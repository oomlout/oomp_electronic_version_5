# OSRAM MULTILED LTRB GFSF-ABCB-QKYO independent RGB LED, PLCC-6

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/led/plcc_6/rgb/independent/osram/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1OZWFU`** or the three words **clock grass toast**.






## Drawing and model handoff

- **assembly** — Family confirmed by SparkFun footprint note. Check exact stock and headroom against 2 mm max height as its library says 1.39 mm. Verify thermal spreading, drive and polarity. Do not substitute ASMT-YTB7 with swapped green and red.
- **board evidence** — Interactive Badge U$1 and LED3 both DIO-12113. CB/CR/CG map to 1/2/3 and AG/AR/AB to 4/5/6. U$1 anodes BLUE, RED, GREEN independent. LED3 links all anodes to 3.3V on board.
- **dimensions** — Use p. 24 over library comments. X 3.1&#x2013;3.5, Y mould 2.8&#x2013;3.2, overall Y 3.2&#x2013;3.6, height 1.60&#x2013;2.00 mm. Outer lead centres 2.1&#x2013;2.3 apart.
- **land pattern** — Source board PLCC-6-LED. Two rows separated by 2.95 on 1.10 pitch. 0.70 &#x00D7; 1.30 lands. Pin 1 marks CB. Different from the larger thermal copper on p. 26.
- **marking** — OSRAM p. 24 corner indicator by C1, dark rim per black color callout. No fixed text on drawing or Farnell illustration.
- **model reference** — White body, six wrap-under leads, recessed optical window. Internal die positions, tone, lead folds and cavity illustrative. No claim of an exact bin photo.
- **orientation** — Top view per OSRAM. Local numeric pins 1&#x2013;6 correspond to C1, C2, C3, A3, A2, A1. Blue cathode C1 adjacent to marked lower left corner. Blue, red, true green from left to right.
- **package reference** — OSRAM MULTILED PLCC-6 RGB, separate anodes and cathodes. Type LTRB GFSF-ABCB-QKYO, order Q65110A9484.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | OSRAM |
| OOMP ID | `electronic_led_plcc_6_rgb_independent_osram_ltrb_gfsf_abcb_qkyo` |
| Type | LED |
| Package / style | plcc 6 |
| Outline | 3.3 &#x00D7; 3.4 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Dominant wavelength | 625, 530, 460 nm typical R/G/B |
| Forward voltage | At 20 mA typical red 2.05 V, green and blue 3.2 V |
| Interface | Three independent emitters. Six terminals, no controller. |
| Junction max c | 125 |
| Typical intensity | Red 700 and green 1350 mcd at 20 mA, blue 160 mcd at 10 mA |
| Viewing angle degrees | 120 |





## Engineering drawings


[![OSRAM MULTILED LTRB GFSF-ABCB-QKYO independent RGB LED, PLCC-6 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 3.0 mm |
| Height | 1.8 mm |
| Lead Depth | 0.75 mm |
| Lead Pitch | 1.1 mm |
| Lead Width | 0.5 mm |
| Length | 3.3 mm |
| Width | 3.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LTRB GFSF-ABCB-QKYO` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | C1_B | passive |
| 2 | C2_R | passive |
| 3 | C3_G | passive |
| 4 | A3_G | passive |
| 5 | A2_R | passive |
| 6 | A1_B | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://uk.farnell.com/ams-osram-group/ltrb-gfsf-abcb-qkyo/led-rgb-700mcd-1-35cd-160mcd-plcc/dp/2894709)



OSRAM v1.1 2017-06-23 pp. 2&#x2013;4, 24 and 26. Q65110A9484. SparkFun-LED.lbr cites LTRB GFSF for the PLCC-6-LED footprint, see queue/601_1100/evidence/681/library.json. Original order unconfirmed.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_plcc_6_rgb_independent_osram_ltrb_gfsf_abcb_qkyo)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `plcc_6` |
| 4 | `rgb` |
| 5 | `independent` |
| 14 | `osram` |
| 15 | `ltrb_gfsf_abcb_qkyo` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_led_plcc_6_rgb_independent_osram_ltrb_gfsf_abcb_qkyo.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_led_plcc_6_rgb_independent_osram_ltrb_gfsf_abcb_qkyo.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_plcc_6_rgb_independent_osram_ltrb_gfsf_abcb_qkyo)



[Browse this category](../../navigation/electronic/led/plcc_6/rgb/independent/osram/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).