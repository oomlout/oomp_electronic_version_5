# Quectel LG580P03AAMD-SH dual antenna GNSS RTK heading module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/gnss/rtk/quectel/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`35DYCA`** or the three words **expose shrimp display**.






## Drawing and model handoff

- **assembly** — Confirm suffix against purchase record, status polarity and firmware. Verify backup startup, antenna bias and impedance, keep reserved pins floating.
- **board evidence** — SparkFun GPS-25039 U3, 23/24 at 3.3 V and 5 V_BCKP. Two antennas, shared pad 49. Schematic ERR_STAT bar conflicts with released table 6 high on failure.
- **dimensions** — 16 &#x00D7; 21 &#x00D7; 2.7 mm nominal &#x00B1;0.2. Substrate 1 mm.
- **land pattern** — Fig. 19 with 1.50 &#x00D7; 0.80 perimeter lands. Square 1 mm inner lands like SparkFun including round contact position. Correct source x=4.1 to nominal 4.2. Keep 3 mm to adjacent parts.
- **marking** — LG580P upright above centre per SparkFun guide photo and fig. 27. Omit smaller order, traceability and matrix fields.
- **model reference** — Fig. 20 dimensions with estimated shield margin and edge radii. Round inner corner pad near pin 1.
- **orientation** — Dot upper left, RF_IN1 on left at 2. RF_IN2 on right at 36.
- **package reference** — 83 land LGA. Ground array 49&#x2013;83 represented by shared 49 as on source.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Quectel |
| OOMP ID | `electronic_module_gnss_rtk_quectel_lg580p03aamd_sh` |
| Type | Module |
| Package / style | gnss |
| Outline | 16.0 &#x00D7; 21.0 mm |
| Documented pins | 49 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | Master RF_IN1 and secondary RF_IN2 both 50 &#x03A9; |
| Interface | Three UARTs and 1PPS. Verify starred SPI, I&#x00B2;C and EVENT support in fitted firmware. |
| Supply | VCC 3.0&#x2013;3.6 V. V_BCKP 2.0&#x2013;3.6 V required for startup. |





## Engineering drawings


[![Quectel LG580P03AAMD-SH dual antenna GNSS RTK heading module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Ground Pitch | 2.1 mm |
| Height | 2.7 mm |
| Length | 16.0 mm |
| Pitch | 1.27 mm |
| Width | 21.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LG580P03AAMD-SH` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | RF_IN1 | input |
| 3 | GND | power_in |
| 4 | GND | power_in |
| 5 | V_BCKP | power_in |
| 6 | SPI_CS | input |
| 7 | SPI_MOSI | input |
| 8 | SPI_CLK | input |
| 9 | SPI_MISO | output |
| 10 | SPI_SDRY | output |
| 11 | HEADING_STAT | output |
| 12 | RESERVED | no_connect |
| 13 | RESERVED | no_connect |
| 14 | ERR_STAT | output |
| 15 | PVT_STAT | output |
| 16 | RTK_STAT | output |
| 17 | RXD1 | input |
| 18 | TXD1 | output |
| 19 | RXD2 | input |
| 20 | TXD2 | output |
| 21 | I2C_SCL | input |
| 22 | I2C_SDA | bidirectional |
| 23 | VCC | power_in |
| 24 | VCC | power_in |
| 25 | RESERVED | no_connect |
| 26 | RESERVED | no_connect |
| 27 | TXD3 | output |
| 28 | RXD3 | input |
| 29 | RESERVED | no_connect |
| 30 | 1PPS | output |
| 31 | RESERVED | no_connect |
| 32 | EVENT | input |
| 33 | RESET_N | input |
| 34 | GND | power_in |
| 35 | GND | power_in |
| 36 | RF_IN2 | input |
| 37 | GND | power_in |
| 38 | RESERVED | no_connect |
| 39 | RESERVED | no_connect |
| 40 | RESERVED | no_connect |
| 41 | GND | power_in |
| 42 | RESERVED | no_connect |
| 43 | GND | power_in |
| 44 | RESERVED | no_connect |
| 45 | GND | power_in |
| 46 | RESERVED | no_connect |
| 47 | RESERVED | no_connect |
| 48 | RESERVED | no_connect |
| 49 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-quadband-gnss-rtk-with-heading-breakout-lg580p-qwiic.html)



Quectel LG580P (03) released Hardware Design v1.0 PDF pp. 19&#x2013;24, 40, 43&#x2013;44, 51. Order read from SparkFun GPS-28019 guide https://docs.sparkfun.com/SparkFun_GNSS_LG580P/assets/img/hookup_guide/LG580P.png rather than rev 03 family identifier.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_gnss_rtk_quectel_lg580p03aamd_sh)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `gnss` |
| 4 | `rtk` |
| 14 | `quectel` |
| 15 | `lg580p03aamd_sh` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_gnss_rtk_quectel_lg580p03aamd_sh.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_gnss_rtk_quectel_lg580p03aamd_sh.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_gnss_rtk_quectel_lg580p03aamd_sh)



[Browse this category](../../navigation/electronic/module/gnss/rtk/quectel/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).