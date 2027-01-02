# Analog Devices ADIN1110BCPZ single-pair 10BASE-T1L Ethernet MAC-PHY, LFCSP-40

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/ethernet_mac_phy/lfcsp_40/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7OQS5N`** or the three words **shallow caution earn**.






## Drawing and model handoff

- **assembly** — Confirm B versus C temperature grade and packing before assignment. Verify straps, line termination, reset and EP grounding.
- **board evidence** — SparkFun MicroMod single pair Ethernet COM-19038 U1 IC-16335 R180. Pads 1&#x2013;40 match by number, EP net GND. 3.3 V analog and I/O rails. R24 and R10 pull 25 and 26 up via 1.5 k&#x03A9;. TEST2 and DNC open. Y1 25 MHz C5/C6 10 pF. C18 0.1 &#x00B5;F on 19, C19 1 &#x00B5;F on 20. Pin 23 feeds 24 at 1.1 V with C11 0.68 &#x00B5;F and C15 0.1 &#x00B5;F.
- **dimensions** — 6.00 &#x00B1;0.10 square &#x00D7; 0.75 &#x00B1;0.05 mm. EP 3.50 &#x00B1;0.10 square. Leads 0.25 &#x00D7; 0.40 on 0.50 pitch, 0.203 thick ref.
- **land pattern** — KiCad 0.85 &#x00D7; 0.25 at &#x00B1;2.95 and EP 3.50. EAGLE 0.80 &#x00D7; 0.2846 at &#x00B1;3.00 and EP 3.60. Ground EP and check 4 &#x00D7; 4 thermal via array and paste.
- **marking** — SparkFun COM-19038 U1 rotated 180 degrees. Only ADIN over 1110 legible with confidence. Omit grade, suffix and production codes.
- **model reference** — Use CP-40-29 Fig. 33 for geometry. Matching KiCad VQFN footprint has no local STEP.
- **orientation** — SDI 1 upper left. Ten pins per side counterclockwise. Ground EP 41. Pin 31 low allows 1.0/2.4 Vpp, high 1.0 only. Pin 33 low enters software powerdown after reset.
- **package reference** — CP-40-29 LFCSP-40 with exposed pad. Table 8 and Fig. 33.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_interface_ethernet_mac_phy_lfcsp_40_analog_devices_adin1110bcpz` |
| Type | IC |
| Package / style | lfcsp 40 |
| Outline | 6.0 &#x00D7; 6.0 mm |
| Documented pins | 41 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Avdd | 1.8 to 3.3 V, use 3.3 V for 2.4 Vpp |
| Interface | SPI, 10BASE-T1L |
| Reset | Hold low for more than 10 &#x00B5;s |
| Temperature | &#x2212;40 to +85 &#x00B0;C |
| Test | Pull TEST1 up to VDDIO via 1.5 k&#x03A9;. Leave TEST2 and all DNC open. |
| Vddio | 1.8, 2.5 or 3.3 V |





## Engineering drawings


[![Analog Devices ADIN1110BCPZ single-pair 10BASE-T1L Ethernet MAC-PHY, LFCSP-40 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.5 mm |
| Exposed Pad Width | 3.5 mm |
| Height | 0.75 mm |
| Length | 6.0 mm |
| Maximum Height | 0.8 mm |
| Pitch | 0.5 mm |
| Standoff | 0.02 mm |
| Terminal Length | 0.4 mm |
| Terminal Width | 0.25 mm |
| Width | 6.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ADIN1110BCPZ` |
| JLCPCB | [`C7453646`](https://jlcpcb.com/partdetail/C7453646) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SDI | input |
| 2 | SDO/SPI_CFG0 | bidirectional |
| 3 | LED_0 | output |
| 4 | LINK_ST | output |
| 5 | ~{RESET} | input |
| 6 | LED_1 | output |
| 7 | CLK25_REF | output |
| 8 | XTAL_I/CLK_IN | input |
| 9 | XTAL_O | output |
| 10 | DNC | no_connect |
| 11 | DNC | no_connect |
| 12 | TXN | output |
| 13 | RXN | input |
| 14 | RXP | input |
| 15 | TXP | output |
| 16 | AVDD_H | power_in |
| 17 | AVDD_H | power_in |
| 18 | DNC | no_connect |
| 19 | CEXT_2 | passive |
| 20 | CEXT_3 | passive |
| 21 | DNC | no_connect |
| 22 | AVDD_L | power_in |
| 23 | DLDO_1P1 | power_out |
| 24 | DVDD_1P1 | power_in |
| 25 | ~{INT} | open_collector |
| 26 | TEST1 | input |
| 27 | TEST2 | no_connect |
| 28 | DNC | no_connect |
| 29 | ~{CS} | input |
| 30 | TS_TIMER/MS_SEL | bidirectional |
| 31 | ~{TX2P4_EN} | input |
| 32 | DNC | no_connect |
| 33 | ~{SWPD_EN} | input |
| 34 | DNC | no_connect |
| 35 | VDDIO | power_in |
| 36 | DNC | no_connect |
| 37 | SPI_CFG1 | input |
| 38 | SCLK | input |
| 39 | DNC | no_connect |
| 40 | TS_CAPT | input |
| 41 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Analog Devices ADIN1110 Rev C pp. 9&#x2013;11 Table 8 and p. 108 Fig. 33. BCPZ order per C7453646. Board photo identifies ADIN1110 only. CCPZ is a different temperature grade.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_ethernet_mac_phy_lfcsp_40_analog_devices_adin1110bcpz)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `ethernet_mac_phy` |
| 5 | `lfcsp_40` |
| 14 | `analog_devices` |
| 15 | `adin1110bcpz` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_ethernet_mac_phy_lfcsp_40_analog_devices_adin1110bcpz.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_ethernet_mac_phy_lfcsp_40_analog_devices_adin1110bcpz.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_ethernet_mac_phy_lfcsp_40_analog_devices_adin1110bcpz)



[Browse this category](../../navigation/electronic/ic/interface/ethernet_mac_phy/lfcsp_40/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).