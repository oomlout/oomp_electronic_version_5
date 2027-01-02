# ST LIS3MDL three-axis digital magnetometer, LGA-12

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/magnetometer_3_axis/lga_12/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`10Z32D`** or the three words **bottom neutral obtain**.






## Drawing and model handoff

- **assembly** — Fit 100 nF between pin 4 and ground plus 100 nF ceramic and 1 &#x00B5;F nearby at Vdd per p. 14. Keep away from magnets and high-current traces.
- **board evidence** — Rank 36. Eight matching 12-pin maps, 3.3 V both rails, pins 2, 3 and 12 grounded. Six have CS high, two route CS_M or CS_3V. The CLUE IC3 source reports F.Cu alone for pads. Check separate mask and paste openings. Legacy 0.275 &#x00D7; 0.250 pads are smaller than KiCad.
- **dimensions** — Typical height 0.785 + 0.200 mm. Maximum 1.00 mm. Terminal 0.275 &#x00D7; 0.250, pitch 0.50 mm.
- **land pattern** — KiCad 0.375 &#x00D7; 0.35 lands on 0.5 pitch. Package terminal size is not a PCB stencil recommendation. Check paste and mask process.
- **marking** — M, D, L vertically down the left per Peter Bensch, accepted answer https://community.st.com/mems-sensors-48/lis3mdltr-part-marking-126320. Figure 12 p. 31 fixes pin 1. Photo https://assets.lcsc.com/images/lcsc/900x900/20230703_STMicroelectronics-LIS3MDLTR_C478483_blank.jpg shows several lines but is insufficient to transcribe production characters. Omit those.
- **model reference** — Table 42 and figure 12. Use drawing geometry as generic STEP measures 1.025 mm high, above the 1.00 mm limit. Colours, finish, dot and code size illustrative.
- **orientation** — Top view. Pin 1 top left, 2 below it. Orient sensor axes using figure 5 p. 14. Pins 2 and 12 reserved, tie to GND.
- **package reference** — 2 &#x00D7; 2 mm VFLGA-12, tape and reel. LIS3MDLTR is the order specified in table 1.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_sensor_magnetometer_3_axis_lga_12_stmicroelectronics_lis3mdltr` |
| Type | IC |
| Package / style | lga 12 |
| Outline | 2.0 &#x00D7; 2.0 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C with CS high and SA1 address strap, or 3-wire / 4-wire SPI with CS low. |
| Range | &#x00B1;4, &#x00B1;8, &#x00B1;12 or &#x00B1;16 gauss, 16 bit |
| Supply | 1.9&#x2013;3.6 V Vdd, 1.71 V to Vdd + 0.1 V Vdd_IO. Apply supplies together. |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![ST LIS3MDL three-axis digital magnetometer, LGA-12 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.985 mm |
| Lead Pitch | 0.5 mm |
| Length | 2.0 mm |
| Maximum Height | 1.0 mm |
| Width | 2.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LIS3MDLTR` |
| JLCPCB | [`C478483`](https://jlcpcb.com/partdetail/C478483) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SCL/SPC | input |
| 2 | Reserved (GND) | passive |
| 3 | GND | power_in |
| 4 | C1 | power_out |
| 5 | Vdd | power_in |
| 6 | Vdd_IO | power_in |
| 7 | INT | output |
| 8 | DRDY | output |
| 9 | SDO/SA1 | bidirectional |
| 10 | CS | input |
| 11 | SDA/SDI/SDO | bidirectional |
| 12 | Reserved (GND) | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ST DocID024204 Rev 6, order on p. 1, pins p. 7, ranges and electrical pp. 8&#x2013;9, application p. 14, VFLGA-12 package and index p. 31. Fixed text from ST Community as cited in the marking note.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_magnetometer_3_axis_lga_12_stmicroelectronics_lis3mdltr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `magnetometer_3_axis` |
| 5 | `lga_12` |
| 14 | `stmicroelectronics` |
| 15 | `lis3mdltr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_magnetometer_3_axis_lga_12_stmicroelectronics_lis3mdltr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_magnetometer_3_axis_lga_12_stmicroelectronics_lis3mdltr.kicad_mod) |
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
| **Lga-12 2x2mm p0.5mm** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/LGA-12_2x2mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_magnetometer_3_axis_lga_12_stmicroelectronics_lis3mdltr)



[Browse this category](../../navigation/electronic/ic/sensor/magnetometer_3_axis/lga_12/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).