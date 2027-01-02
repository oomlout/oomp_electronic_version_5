# u-blox ZED-X20P-00B all-band RTK GNSS receiver module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/gnss/rtk/u_blox/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`34CJBF`** or the three words **exit sweet walnut**.






## Drawing and model handoff

- **assembly** — Confirm module revision, RF matching, supply ramps and antenna bias. Keep SAFEBOOT_N open normally and reserved pads isolated. Do not drive PIOs in backup.
- **board evidence** — SparkFun U5 IC-26061 uses 55&#x2013;102 individually grounded. 33/34/38 at 3.3V, USB 39/40, 47 JP10-B, 51 EVENT, 53 PPS. Custom X20P symbol follows table 12.
- **dimensions** — 22 &#x00D7; 17 &#x00D7; 2.4 nominal. 22.2 &#x00D7; 17.2 &#x00D7; 2.6 maximum.
- **land pattern** — KiCad ublox_ZED 1.5 &#x00D7; 0.8 on 1.1 pitch. Row 7.50 versus nominal 7.45. Verify stencil and ground vias per UBXDOC-963802114-129 before release.
- **marking** — LCSC C43798048 photo and p. 27. ZED-X20P-00B across white label. Exclude revision, lot, date and QR.
- **model reference** — Reuse ZED-F9P visible shield and 102 terminations per matching p. 22 outline. Windows and thickness split estimated.
- **orientation** — KiCad pad one upper left. Display rotated 90&#x00B0; CCW with label dot lower left and RF_IN second along bottom.
- **package reference** — ZED LGA with 54 perimeter and 48 inner grounds combined at 55 in KiCad.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | u-blox |
| OOMP ID | `electronic_module_gnss_rtk_u_blox_zed_x20p_00b` |
| Type | Module |
| Package / style | gnss |
| Outline | 22.0 &#x00D7; 17.0 mm |
| Documented pins | 55 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | 50 &#x03A9; RF_IN pin 2, VCC_RF output on 7 |
| Interfaces | UART1 and I&#x00B2;C when D_SEL high/open, SPI when low. UART2, USB, time pulse. |
| Supply | VCC 2.7&#x2013;3.6 V, V_BCKP 1.65&#x2013;3.6 V |





## Engineering drawings


[![u-blox ZED-X20P-00B all-band RTK GNSS receiver module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Ground Pitch | 2.1 mm |
| Height | 2.4 mm |
| Length | 22.0 mm |
| Pitch | 1.1 mm |
| Width | 17.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ZED-X20P-00B` |
| JLCPCB | [`C43798048`](https://jlcpcb.com/partdetail/C43798048) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | RF_IN | input |
| 3 | GND | power_in |
| 4 | ANT_DETECT | input |
| 5 | ANT_OFF | output |
| 6 | ANT_SHORT_N | input |
| 7 | VCC_RF | power_out |
| 8 | Reserved | no_connect |
| 9 | Reserved | no_connect |
| 10 | Reserved | no_connect |
| 11 | Reserved | no_connect |
| 12 | GND | power_in |
| 13 | Reserved | no_connect |
| 14 | GND | power_in |
| 15 | Reserved | no_connect |
| 16 | Reserved | no_connect |
| 17 | Reserved | no_connect |
| 18 | Reserved | no_connect |
| 19 | GEOFENCE_STAT | output |
| 20 | RTK_STAT | output |
| 21 | Reserved | no_connect |
| 22 | Reserved | no_connect |
| 23 | Reserved | no_connect |
| 24 | Reserved | no_connect |
| 25 | Reserved | no_connect |
| 26 | RXD2 | input |
| 27 | TXD2 | output |
| 28 | Reserved | no_connect |
| 29 | Reserved | no_connect |
| 30 | Reserved | no_connect |
| 31 | Reserved | no_connect |
| 32 | GND | power_in |
| 33 | VCC | power_in |
| 34 | VCC | power_in |
| 35 | Reserved | no_connect |
| 36 | V_BCKP | power_in |
| 37 | GND | power_in |
| 38 | VDD_USB | power_in |
| 39 | USB_DM | bidirectional |
| 40 | USB_DP | bidirectional |
| 41 | GND | power_in |
| 42 | TXD/SPI_SDO | output |
| 43 | RXD/SPI_SDI | input |
| 44 | SDA/SPI_CS_N | bidirectional |
| 45 | SCL/SPI_CLK | bidirectional |
| 46 | TX_READY | output |
| 47 | D_SEL | input |
| 48 | GND | power_in |
| 49 | RESET_N | input |
| 50 | SAFEBOOT_N | input |
| 51 | EXTINT | input |
| 52 | Reserved | no_connect |
| 53 | TIMEPULSE | output |
| 54 | Reserved | no_connect |
| 55 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



UBXDOC-963802114-12690 R05 pin assignment pp. 12&#x2013;14, ratings pp. 15&#x2013;16, drawing pp. 22&#x2013;23, product marking and order pp. 27&#x2013;28.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_gnss_rtk_u_blox_zed_x20p_00b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `gnss` |
| 4 | `rtk` |
| 14 | `u_blox` |
| 15 | `zed_x20p_00b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_gnss_rtk_u_blox_zed_x20p_00b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_gnss_rtk_u_blox_zed_x20p_00b.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_gnss_rtk_u_blox_zed_x20p_00b)



[Browse this category](../../navigation/electronic/module/gnss/rtk/u_blox/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).