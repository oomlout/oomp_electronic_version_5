# Nordic Semiconductor nRF9160-SICA-R cellular LTE-M, NB-IoT and GPS SiP, LGA127

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/cellular/lte_m_nb_iot_gps/nordic_semiconductor/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2NHC0I`** or the three words **dumb slot caught**.






## Drawing and model handoff

- **assembly** — Board revision conflict. C9 matches later B1A, while schematic MPN omits that code. Confirm fitted build and DEC0 value, RF matching, rail sequencing and 3.3 V droop. Do not assume original order is a drop-in.
- **board evidence** — nRF9160 Thing Plus U1. 12/22/102 +3V3, ENABLE via R9 1 M&#x03A9;. 45 and 57 single-contact nets. 61 via C1 to ANT_FILT, 67 via C12 to GPS_ANT. 93 controls LNA. Flash on 4,15,16,18,19,86. SDA/SCL 83/84. DEC0 pin 13 to C9 4.7 &#x00B5;F.
- **dimensions** — 16.0 &#x00B1;0.1 &#x00D7; 10.5 &#x00B1;0.1 &#x00D7; 1.04 &#x00B1;0.06. Edge pitch 0.50, corner interval 0.65. VSS array 7 &#x00D7; 5 at 2.0 &#x00D7; 1.6 pitch.
- **land pattern** — All 161 sites compared. 59 inside match exactly. KiCad edge lands shifted out by 0.025 per affected axis, sizes unchanged. 103_1 through 103_35 grounded, 104&#x2013;127 open. Review paste, RF layout and return paths per Nordic references.
- **marking** — PCN p. 4 figure 1 and PS pp. 519&#x2013;522. Fixed nRF9160 SICA, manufacturer and pin dot only. Omit build, factory, date, matrix, serial and certification marks. SparkFun photo does not resolve build conclusively.
- **model reference** — Display follows Fig. 123. Metal coating and index from board image. Shield thickness, text sizes and substrate split illustrative.
- **orientation** — Figure 122 top view. Pin 1 upper left, 21 lower left, 52 lower right, 72 upper right. Reserve 104&#x2013;127. Pad 103 appears 35 times.
- **package reference** — Nordic LGA127. Figure 123 plus PCN 134 confirms same dimensions and pinout after revision change. Retain exact original reel order.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Nordic Semiconductor |
| OOMP ID | `electronic_module_cellular_lte_m_nb_iot_gps_nordic_semiconductor_nrf9160_sica_r` |
| Type | Module |
| Package / style | cellular |
| Outline | 16.0 &#x00D7; 10.5 mm |
| Documented pins | 127 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Decoupling | PCN 134 p. 3. DEC0 47 &#x00B5;F on prior B0A, changed to 4.7 &#x00B5;F on B1A. |
| Enable | 101 high to start. Leave SIM_DET floating. All 35 VSS sites and shield contacts to ground. |
| Memory | 1024 kB flash, 256 kB RAM |
| Radio | LTE-M, NB-IoT, GPS. 50 &#x03A9; ANT 61, AUX 64 and GPS 67. |
| Supply | PS 2.2 family reference VDD 3.0 to 5.5 V, &#x2265;3.3 V for full RF over &#x2212;40 to +85 &#x00B0;C including ripple. VDD_GPIO 1.7 to 3.6 V. Check legacy build limits. |
| Variant | Original SICA-R ordering code. 13 inch reel. Check build code before assembly. |





## Engineering drawings


[![Nordic Semiconductor nRF9160-SICA-R cellular LTE-M, NB-IoT and GPS SiP, LGA127 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Ground Land Width | 0.8 mm |
| Height | 1.04 mm |
| Lead Pitch | 0.5 mm |
| Length | 16.0 mm |
| Maximum Height | 1.1 mm |
| Outer Contact Width | 0.3 mm |
| Width | 10.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NRF9160-SICA-R` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND_Shield | passive |
| 2 | P0.05 | bidirectional |
| 3 | P0.06 | bidirectional |
| 4 | P0.07 | bidirectional |
| 5 | GND_Shield | passive |
| 6 | GND_Shield | passive |
| 7 | GND_Shield | passive |
| 8 | GND_Shield | passive |
| 9 | GND_Shield | passive |
| 10 | NC | no_connect |
| 11 | GND_Shield | passive |
| 12 | VDD_GPIO | power_in |
| 13 | DEC0 | passive |
| 14 | GND_Shield | passive |
| 15 | P0.08 | bidirectional |
| 16 | P0.09 | bidirectional |
| 17 | GND_Shield | passive |
| 18 | P0.10 | bidirectional |
| 19 | P0.11 | bidirectional |
| 20 | P0.12 | bidirectional |
| 21 | GND_Shield | passive |
| 22 | VDD2 | power_in |
| 23 | AIN0/P0.13 | bidirectional |
| 24 | AIN1/P0.14 | bidirectional |
| 25 | AIN2/P0.15 | bidirectional |
| 26 | AIN3/P0.16 | bidirectional |
| 27 | GND_Shield | passive |
| 28 | AIN4/P0.17 | bidirectional |
| 29 | AIN5/P0.18 | bidirectional |
| 30 | AIN6/P0.19 | bidirectional |
| 31 | GND_Shield | passive |
| 32 | ~{RESET} | input |
| 33 | SWDCLK | input |
| 34 | SWDIO | bidirectional |
| 35 | AIN7/P0.20 | bidirectional |
| 36 | GND_Shield | passive |
| 37 | TRACECLK/P0.21 | bidirectional |
| 38 | TRACEDATA0/P0.22 | bidirectional |
| 39 | TRACEDATA1/P0.23 | bidirectional |
| 40 | TRACEDATA2/P0.24 | bidirectional |
| 41 | GND_Shield | passive |
| 42 | TRACEDATA3/P0.25 | bidirectional |
| 43 | SIM_RST | output |
| 44 | GND_Shield | passive |
| 45 | SIM_DET | no_connect |
| 46 | SIM_CLK | output |
| 47 | GND_Shield | passive |
| 48 | SIM_IO | bidirectional |
| 49 | SIM_1V8 | power_out |
| 50 | GND_Shield | passive |
| 51 | NC | no_connect |
| 52 | GND_Shield | passive |
| 53 | MAGPIO2 | bidirectional |
| 54 | MAGPIO1 | bidirectional |
| 55 | MAGPIO0 | bidirectional |
| 56 | GND_Shield | passive |
| 57 | VIO | power_out |
| 58 | SCLK | output |
| 59 | SDATA | bidirectional |
| 60 | GND_Shield | passive |
| 61 | ANT | passive |
| 62 | GND_Shield | passive |
| 63 | GND_Shield | passive |
| 64 | AUX | passive |
| 65 | GND_Shield | passive |
| 66 | GND_Shield | passive |
| 67 | GPS | passive |
| 68 | GND_Shield | passive |
| 69 | GND_Shield | passive |
| 70 | NC | no_connect |
| 71 | NC | no_connect |
| 72 | GND_Shield | passive |
| 73 | NC | no_connect |
| 74 | GND_Shield | passive |
| 75 | GND_Shield | passive |
| 76 | GND_Shield | passive |
| 77 | GND_Shield | passive |
| 78 | GND_Shield | passive |
| 79 | GND_Shield | passive |
| 80 | GND_Shield | passive |
| 81 | GND_Shield | passive |
| 82 | GND_Shield | passive |
| 83 | P0.26 | bidirectional |
| 84 | P0.27 | bidirectional |
| 85 | GND_Shield | passive |
| 86 | P0.28 | bidirectional |
| 87 | P0.29 | bidirectional |
| 88 | P0.30 | bidirectional |
| 89 | P0.31 | bidirectional |
| 90 | GND_Shield | passive |
| 91 | COEX2 | bidirectional |
| 92 | COEX1 | bidirectional |
| 93 | COEX0 | bidirectional |
| 94 | GND_Shield | passive |
| 95 | P0.00 | bidirectional |
| 96 | P0.01 | bidirectional |
| 97 | P0.02 | bidirectional |
| 98 | GND_Shield | passive |
| 99 | P0.03 | bidirectional |
| 100 | P0.04 | bidirectional |
| 101 | ENABLE | input |
| 102 | VDD1 | power_in |
| 103 | VSS | power_in |
| 104 | NC | no_connect |
| 105 | NC | no_connect |
| 106 | NC | no_connect |
| 107 | NC | no_connect |
| 108 | NC | no_connect |
| 109 | NC | no_connect |
| 110 | NC | no_connect |
| 111 | NC | no_connect |
| 112 | NC | no_connect |
| 113 | NC | no_connect |
| 114 | NC | no_connect |
| 115 | NC | no_connect |
| 116 | NC | no_connect |
| 117 | NC | no_connect |
| 118 | NC | no_connect |
| 119 | NC | no_connect |
| 120 | NC | no_connect |
| 121 | NC | no_connect |
| 122 | NC | no_connect |
| 123 | NC | no_connect |
| 124 | NC | no_connect |
| 125 | NC | no_connect |
| 126 | NC | no_connect |
| 127 | NC | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/nordic-semiconductor-asa/NRF9160-SICA-R/12339212)



Nordic PS 2.2 pp. 511&#x2013;517, 519&#x2013;523 for shared pinout, geometry and family limits. PCN 134 rev 1.0.1 pp. 1, 3&#x2013;4 in queue/601_1100/evidence/867/pcn.pdf identifies legacy SICA-R and change from B0A to B1A. Exact board MPN, DigiKey listing and SparkFun photo.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_cellular_lte_m_nb_iot_gps_nordic_semiconductor_nrf9160_sica_r)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `cellular` |
| 4 | `lte_m_nb_iot_gps` |
| 14 | `nordic_semiconductor` |
| 15 | `nrf9160_sica_r` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_cellular_lte_m_nb_iot_gps_nordic_semiconductor_nrf9160_sica_r.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_cellular_lte_m_nb_iot_gps_nordic_semiconductor_nrf9160_sica_r.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_cellular_lte_m_nb_iot_gps_nordic_semiconductor_nrf9160_sica_r)



[Browse this category](../../navigation/electronic/module/cellular/lte_m_nb_iot_gps/nordic_semiconductor/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).