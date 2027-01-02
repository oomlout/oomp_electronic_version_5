# ISSI IS31FL3731-QFLS2-TR I&#x00B2;C 144 LED matrix driver QFN-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/led_matrix/qfn_28/issi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8EDUHM`** or the three words **struggle coast feed**.






## Drawing and model handoff

- **assembly** — Confirm QFLS2-TR substitution before ordering. Ground the exposed pad. Check R_EXT, address strapping, LED duty cycle and paste coverage.
- **board evidence** — Rank 54. All four Adafruit sources say IS31FL3731-SALS2 but have seven terminals per side at 0.4 mm pitch, 0.18 &#x00D7; 0.60 lands on 4 mm row centres and a grounded THERMAL pad 2.30 mm square. Pin functions and geometry identify the QFN option. Retain the discrepancy for BOM review.
- **dimensions** — 4.00 &#x00B1;0.05 mm square, 0.75 &#x00B1;0.05 mm height, 2.30 mm nominal square pad. Pitch 0.40 mm, nominal lead 0.20 &#x00D7; 0.40 mm.
- **land pattern** — Official QF footprint. Pin 1 centre (&#x2212;1.9375, &#x2212;1.20) mm, 0.825 &#x00D7; 0.20 mm. Pad 29 2.30 mm square.
- **marking** — 3731 second line on C191206 photograph https://rs.jlcpcb.com/smt-static/inner/image/component/8821391907511861248-C191206/C191206-%E7%99%BD.jpg. Rotate clockwise to put the lower-left dot at upper left. Omit unverified first line.
- **model reference** — Nominal dimensions per p. 21. Pin index and termination finish illustrative. Small exposed-pad corner relief omitted.
- **orientation** — Top view pin 1 CA9 upper left. Pad 29 is the centre ground.
- **package reference** — QFLS2-TR 28-pin QFN with grounded thermal pad, reel. SALS2 is SSOP-28 in tubes and does not fit these boards.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | ISSI |
| OOMP ID | `electronic_ic_driver_led_matrix_qfn_28_issi_is31fl3731_qfls2_tr` |
| Type | IC |
| Package / style | qfn 28 |
| Outline | 4.0 &#x00D7; 4.0 mm |
| Documented pins | 29 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Control | I&#x00B2;C |
| Matrix | Two 72-LED blocks, 1/9 multiplex |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Supply | 2.7&#x2013;5.5 V |





## Engineering drawings


[![ISSI IS31FL3731-QFLS2-TR I&#x00B2;C 144 LED matrix driver QFN-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 2.3 mm |
| Height | 0.75 mm |
| Lead Pitch | 0.4 mm |
| Length | 4.0 mm |
| Maximum Height | 0.8 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `IS31FL3731-QFLS2-TR` |
| JLCPCB | [`C191206`](https://jlcpcb.com/partdetail/C191206) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CA9 | bidirectional |
| 2 | VCC | power_in |
| 3 | SDB | input |
| 4 | INTB | open_collector |
| 5 | GND | power_in |
| 6 | R_EXT | passive |
| 7 | CB1 | bidirectional |
| 8 | CB2 | bidirectional |
| 9 | CB3 | bidirectional |
| 10 | CB4 | bidirectional |
| 11 | CB5 | bidirectional |
| 12 | CB6 | bidirectional |
| 13 | CB7 | bidirectional |
| 14 | CB8 | bidirectional |
| 15 | CB9 | bidirectional |
| 16 | C_FILT | passive |
| 17 | IN | input |
| 18 | AD | input |
| 19 | SDA | bidirectional |
| 20 | SCL | input |
| 21 | CA1 | bidirectional |
| 22 | CA2 | bidirectional |
| 23 | CA3 | bidirectional |
| 24 | CA4 | bidirectional |
| 25 | CA5 | bidirectional |
| 26 | CA6 | bidirectional |
| 27 | CA7 | bidirectional |
| 28 | CA8 | bidirectional |
| 29 | GND_EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ISSI IS31FL3731 Rev D 2013-04-22, pinout pp. 2&#x2013;3, ordering p. 4, electrical p. 5, QFN dimensions p. 21.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_led_matrix_qfn_28_issi_is31fl3731_qfls2_tr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `led_matrix` |
| 5 | `qfn_28` |
| 14 | `issi` |
| 15 | `is31fl3731_qfls2_tr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_led_matrix_qfn_28_issi_is31fl3731_qfls2_tr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_led_matrix_qfn_28_issi_is31fl3731_qfls2_tr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_led_matrix_qfn_28_issi_is31fl3731_qfls2_tr)



[Browse this category](../../navigation/electronic/ic/driver/led_matrix/qfn_28/issi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).