# STMicroelectronics L3GD20HTR three-axis digital MEMS gyroscope, LGA-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/gyroscope/lga_16/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5C1KEL`** or the three words **master satoshi market**.






## Drawing and model handoff

- **assembly** — Hold assembly. Resolve C1 at pin 14 before fitting. EAGLE calls for 100 nF with unspecified voltage rating. ST Table 2 requires 10 nF &#x00B1;10%, 25 V, retaining at least 1 nF at 12 V. Check separate VDD_IO decoupling, 3 &#x00D7; 3 H package, axis alignment, stencil, device ID and initialization.
- **board evidence** — Adafruit IC2 LGD20H abbreviated. Original GYRO_L3GD20H device in L3GD20H_LGA16L. Pin 4 SA0 has SAO typo. DEN 8 unused. 8&#x2013;13 grounded and 1,15,16 high on +3V3 per Table 2. Pin 14 N$3 to C1 0.1 &#x00B5;F to ground conflicts with Table 2 footnote 3. C3 10 &#x00B5;F and C4 100 nF share +3V3.
- **dimensions** — 3 &#x00D7; 3 &#x00B1;0.15, maximum height 1.00, pitch 0.5, nominal terminal 0.35 &#x00D7; 0.25. Five terminals each side and three top and bottom.
- **land pattern** — EAGLE 0.40 &#x00D7; 0.25 lands at &#x00B1;1.225 and 0.50 pitch. KiCad centres match, lands are 0.55 &#x00D7; 0.35. Verify stencil and mask bridges before use.
- **marking** — Index dot at pin 1 per Figure 26. No fixed text verified. Leave text blank pending a reliable marking reference.
- **model reference** — KiCad LGA-16 3&#x00D7;3 3x5 layout. Scale Z from 1.025 to 1.00 mm upper limit. Terminal tips and dot illustrative.
- **orientation** — Pin 1 VDD_IO upper left in top view. Mirror bottom diagram about vertical axis to obtain the footprint. Count down left edge then right along bottom. EAGLE IC2 R90.
- **package reference** — ST DocID023469 Table 64, Figure 26, drawing 7983231_M.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_sensor_gyroscope_lga_16_stmicroelectronics_l3gd20htr` |
| Type | IC |
| Package / style | lga 16 |
| Outline | 3 &#x00D7; 3 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Full scale dps | &#x00B1;245, &#x00B1;500 or &#x00B1;2000 |
| Interfaces | I&#x00B2;C and SPI, 16-bit output per axis. CS high for I&#x00B2;C. |
| Io supply v | 1.71 to VDD + 0.1 |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Pin notes | Ground 8 when DEN unused, ground pins 9&#x2013;10, tie 11 and 15 to ground or VDD. CAP 14 to GND via 10 nF &#x00B1;10%, 25 V ceramic retaining at least 1 nF at 12 V bias. Bypass 1 with 100 nF and 16 with 100 nF plus 10 &#x00B5;F. |
| Supply current ma typ | 5 |
| Supply voltage v | 2.2&#x2013;3.6 |





## Engineering drawings


[![STMicroelectronics L3GD20HTR three-axis digital MEMS gyroscope, LGA-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Obsolete order listed by DigiKey. Propose TR packaging. Board specifies H, with no pack code. The L3GD20TR 4 &#x00D7; 4 is incompatible.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1 mm |
| Length | 3 mm |
| Max Height | 1 mm |
| Pitch | 0.5 mm |
| Terminal Length | 0.35 mm |
| Terminal Width | 0.25 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `L3GD20HTR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD_IO | power_in |
| 2 | SCL/SPC | input |
| 3 | SDA/SDI/SDO | bidirectional |
| 4 | SDO/SA0 | bidirectional |
| 5 | ~{CS} | input |
| 6 | DRDY/INT2 | output |
| 7 | INT1 | output |
| 8 | DEN | input |
| 9 | RES_GND | passive |
| 10 | RES_GND | passive |
| 11 | RES_GND_OR_VDD | passive |
| 12 | GND | power_in |
| 13 | GND | power_in |
| 14 | CAP | passive |
| 15 | RES_GND_OR_VDD | passive |
| 16 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/stmicroelectronics/L3GD20HTR/4357643)



ST DocID023469 Rev 2 via Pololu, pp. 1, 8&#x2013;9, 11 and 49&#x2013;50. Table 1 identifies the L3GD20HTR tape and reel order. Table 2 defines DEN and reserved pins. Figure 26 is the H-specific package.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_gyroscope_lga_16_stmicroelectronics_l3gd20htr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `gyroscope` |
| 5 | `lga_16` |
| 14 | `stmicroelectronics` |
| 15 | `l3gd20htr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_gyroscope_lga_16_stmicroelectronics_l3gd20htr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_gyroscope_lga_16_stmicroelectronics_l3gd20htr.kicad_mod) |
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
| **Lga-16 3x3mm p0.5mm layoutborder3x5y** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/LGA-16_3x3mm_P0.5mm_LayoutBorder3x5y.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_gyroscope_lga_16_stmicroelectronics_l3gd20htr)



[Browse this category](../../navigation/electronic/ic/sensor/gyroscope/lga_16/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).