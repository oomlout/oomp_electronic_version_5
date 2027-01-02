# STMicroelectronics LPS25HBTR digital barometric pressure sensor, 2.5 &#x00D7; 2.5 mm HLGA-10

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/pressure/hlga_10/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4OVG1G`** or the three words **join sister easily**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify pressure port clearance, software identity, supply, address, land and stencil geometry. Confirm HB-compatible firmware before substitution.
- **board evidence** — Rank 1014. Adafruit LPS25 U$2 uses HLGA-10 at 0.60 mm pitch. VDDIO/VDD 1/10 at 3.3 V, CS 6, INT 7, SDO/ADR 5, grounds 3/8/9. Same logical pin names as rank 1013 with different contact geometry. Adafruit lands 0.45 &#x00D7; 0.30 mm at transverse 0.92 mm versus KiCad 0.55 &#x00D7; 0.40 mm at 0.925 mm. Official 10-pad PCB land pattern correct. The installed STEP depicts 12 terminations and no sensing area. Reject for display. The board identifies the family only. This is an exact catalogue candidate.
- **dimensions** — 2.5 &#x00D7; 2.5 mm, &#x00B1;0.10 mm per side. Height 0.76 mm typical and 0.80 mm maximum. Pitch 0.60 mm. Top 1.13 &#x00D7; 1.12 mm sensing area with four 0.02 mm openings.
- **land pattern** — Use the KiCad ten-pad HLGA pattern. Pin 1 left upper pair, 2 left below it, 3&#x2013;5 bottom, 6&#x2013;7 right, 8&#x2013;10 top. Keep sensing area clear of contamination.
- **marking** — Fig. 22 shows a pin 1 dot. Production text unverified. Omit lettering, lot codes and logo.
- **model reference** — ST drawing-based illustration with ten terminals and exposed sensing area. Installed STEP has twelve underside contacts and omits the sensing area. Recess depth, material colour, index size and lead thickness illustrative.
- **orientation** — Pin 1 dot upper left viewed from top. Mirror the bottom drawing. Ground reserved pin 3 and pins 8 and 9. Pressure opening faces away from the PCB.
- **package reference** — ST HLGA-10L. Fig. 22 p. 46. 2.5 &#x00D7; 2.5 mm.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_sensor_pressure_hlga_10_stmicroelectronics_lps25hbtr` |
| Type | IC |
| Package / style | hlga 10 |
| Outline | 2.5 &#x00D7; 2.5 mm |
| Documented pins | 10 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I2C or SPI, 24-bit pressure |
| Io voltage | 1.7 V to VDD + 0.1 V |
| Operating temperature | &#x2212;30 to +105 &#x00B0;C |
| Output data rate | 1 to 25 Hz |
| Pressure range | 260 to 1260 hPa absolute |
| Supply voltage | 1.7 to 3.6 V |





## Engineering drawings


[![STMicroelectronics LPS25HBTR digital barometric pressure sensor, 2.5 &#x00D7; 2.5 mm HLGA-10 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Tape and reel. Original fitted order and board revision unconfirmed.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.76 mm |
| Lead Pitch | 0.6 mm |
| Length | 2.5 mm |
| Maximum Height | 0.8 mm |
| Terminal Length | 0.45 mm |
| Terminal Width | 0.3 mm |
| Width | 2.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LPS25HBTR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD_IO | power_in |
| 2 | SCL/SPC | input |
| 3 | RES_GND | power_in |
| 4 | SDA/SDI/SDO | bidirectional |
| 5 | SDO/SA0 | bidirectional |
| 6 | ~{CS} | input |
| 7 | INT_DRDY | output |
| 8 | GND | power_in |
| 9 | GND | power_in |
| 10 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.st.com/resource/en/datasheet/lps25hb.pdf#page=1)



ST DocID027112 Rev 4 (August 2016). Exact order in Table 1 p. 1. Pin definition and limits pp. 7&#x2013;10. Fig. 22 p. 46 package outline.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_pressure_hlga_10_stmicroelectronics_lps25hbtr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `pressure` |
| 5 | `hlga_10` |
| 14 | `stmicroelectronics` |
| 15 | `lps25hbtr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_pressure_hlga_10_stmicroelectronics_lps25hbtr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_pressure_hlga_10_stmicroelectronics_lps25hbtr.kicad_mod) |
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
| **St hlga-10 2.5x2.5mm p0.6mm layoutborder3x2y** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/ST_HLGA-10_2.5x2.5mm_P0.6mm_LayoutBorder3x2y.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_pressure_hlga_10_stmicroelectronics_lps25hbtr)



[Browse this category](../../navigation/electronic/ic/sensor/pressure/hlga_10/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).