# Texas Instruments DP83825IRMQR 10/100 Ethernet RMII PHY, WQFN-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/ethernet_phy_10_100/wqfn_24/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8576FH`** or the three words **spawn syrup village**.






## Drawing and model handoff

- **assembly** — Confirm 50 MHz follower strap and IO32 clock, RBIAS, PHY address, reset, differential routing and ground/thermal layout. Verify carrier before ordering.
- **board evidence** — SparkFun ESP32-P4 PoE power_and_network U6 IC-25004. 6/19 on 3.3 V, DAP GND. 13 MAC_CLK IO32, 12 open. RX pair pins 7/8, TX 10/11. MDC IO22, MDIO IO21.
- **dimensions** — Body 3.0 &#x00B1;0.1 square, height 0.8 max, DAP 1.9 &#x00B1;0.1 square. Pitch 0.4 and 0.5. Centre lead width 0.40, other side contacts 0.20.
- **land pattern** — TI p. 97 and SparkFun 0.45 long side copper centred at &#x00B1;1.475, width 0.20/0.40. KiCad RMQ 0.675 at &#x00B1;1.5375. Matching corners 0.25 square at &#x00B1;1.325. Check mask, paste windows and ground vias.
- **marking** — 825I at upper left, upright to right of pin 1 dot per C783599 and p. 92. Omit logo and trace lines.
- **model reference** — TI p. 96 nominal terminals and maximum height. KiCad RMQ STEP absent locally. Approximate mold radii, index, EP chamfer and termination finish.
- **orientation** — Top pin 1 TX_EN upper left, 6 VDDA3V3 lower left corner. Ground 9,21,25. Custom symbol represents strap inputs with active outputs as bidirectional, pin 3 dual function, 10/11 transmit and 20 CRS_DV per TI table 4-1.
- **package reference** — RMQ0024A, TI drawing 4221088/B. NiPdAu finish. 24 perimeter terminals plus grounded 25.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_interface_ethernet_phy_10_100_wqfn_24_texas_instruments_dp83825irmqr` |
| Type | IC |
| Package / style | wqfn 24 |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 25 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Analog supply | 3.0 to 3.6 V |
| Bias | 6.49 k&#x03A9; &#x00B1;1% from pin 14 to GND |
| Interface | RMII, MDC/MDIO, 10BASE-Te and 100BASE-TX |
| Io supply | 1.62 to 1.98 or 3.0 to 3.6 V |
| Reference clock | 25 MHz leader or 50 MHz follower, &#x00B1;50 ppm |
| Temperature | -40 to +85 &#x00B0;C |





## Engineering drawings


[![Texas Instruments DP83825IRMQR 10/100 Ethernet RMII PHY, WQFN-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Centre Pitch | 0.5 mm |
| Exposed Pad | 1.9 mm |
| Height | 0.8 mm |
| Lead Pitch | 0.4 mm |
| Length | 3.0 mm |
| Maximum Height | 0.8 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `DP83825IRMQR` |
| JLCPCB | [`C783599`](https://jlcpcb.com/partdetail/C783599) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | TX_EN | input |
| 2 | 50MHzOut/LED2 | bidirectional |
| 3 | INTR/~{PWRDN} | bidirectional |
| 4 | LED0 | bidirectional |
| 5 | ~{RST} | input |
| 6 | VDDA3V3 | power_in |
| 7 | RD_M | input |
| 8 | RD_P | input |
| 9 | GND | power_in |
| 10 | TD_M | output |
| 11 | TD_P | output |
| 12 | XO | output |
| 13 | XI/50MHzIn | input |
| 14 | RBIAS | passive |
| 15 | MDIO | bidirectional |
| 16 | MDC | input |
| 17 | RX_D1 | bidirectional |
| 18 | RX_D0 | bidirectional |
| 19 | VDDIO | power_in |
| 20 | CRS_DV | bidirectional |
| 21 | GND | power_in |
| 22 | RX_ER | bidirectional |
| 23 | TX_D0 | input |
| 24 | TX_D1 | input |
| 25 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI DP83825I Rev. C pp. 3&#x2013;5, 92, 96&#x2013;98 and LCSC C783599. SparkFun specifies the I datasheet. RMQR 3000-piece reel candidate.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_ethernet_phy_10_100_wqfn_24_texas_instruments_dp83825irmqr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `ethernet_phy_10_100` |
| 5 | `wqfn_24` |
| 14 | `texas_instruments` |
| 15 | `dp83825irmqr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_ethernet_phy_10_100_wqfn_24_texas_instruments_dp83825irmqr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_ethernet_phy_10_100_wqfn_24_texas_instruments_dp83825irmqr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_ethernet_phy_10_100_wqfn_24_texas_instruments_dp83825irmqr)



[Browse this category](../../navigation/electronic/ic/interface/ethernet_phy_10_100/wqfn_24/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).