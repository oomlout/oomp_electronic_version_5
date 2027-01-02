# Septentrio mosaic-T single-antenna GNSS timing receiver, LGA-239

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/gnss/timing/septentrio/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7GC9JX`** or the three words **sample emerge stone**.






## Drawing and model handoff

- **assembly** — Confirm AC3 tied to AC4, VDD_BAT source and links between REF_I/O and 2V8_IN/OUT per clock mode. Verify RF, reflow, enabled timing permissions and numeric order before purchase.
- **board evidence** — SparkFun mosaic-T U1 GPS-22762. All 239 centres and sizes agree after rotation. AC20 ANT, V23 GND, A3 GND, AC8 PPS_1V8, B8 VBATT, AC3 separate SYNC net.
- **dimensions** — 31 &#x00B1;0.15 square, 4.17 &#x00B1;0.3 high. 0.96 substrate. &#x00D8;0.60 grid 1.27. 27.94 centre span.
- **land pattern** — 239 &#x00D8;0.60 circles. Use NSMD radial clearance 0.075 and 0.150 stencil per pp. 42&#x2013;43. Confirm board mask settings and RF return path.
- **marking** — Fixed mosaic-T low on white label with hole upper right per SparkFun GPS-28731 front photo. Omit DataMatrix, serial, logo and revision.
- **model reference** — Manual p. 11. Shield edge detail, hole diameter, fillet and white sticker estimated from photo within nominal envelope.
- **orientation** — Use mechanical p. 11 top view with shield hole and absent A1 at upper right. Rotate p. 14 counterclockwise 90&#x00B0;. All contacts from Appendix G p. 71. VTUNE left open, AB7 ground.
- **package reference** — Septentrio mosaic-T LGA, v1.11.0 p. 11. 6.8 g. MSL 3.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Septentrio |
| OOMP ID | `electronic_module_gnss_timing_septentrio_mosaic_t` |
| Type | Module |
| Package / style | gnss |
| Outline | 31 &#x00D7; 31 mm |
| Documented pins | 239 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | Single ANT_1, never inject DC. Ground ANT_2. VANT 3.0&#x2013;5.5 V. |
| Interfaces | 4 UART, USB device, SD 1-bit, RMII, PPS, EVENTA/B 1.8 V |
| Supply | VDD_3V3 and VDD_BAT 3.135&#x2013;3.465 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |
| Usb vbus | 4.4&#x2013;5.5 V |





## Engineering drawings


[![Septentrio mosaic-T single-antenna GNSS timing receiver, LGA-239 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 4.17 mm |
| Length | 31 mm |
| Pad Diameter | 0.6 mm |
| Pitch | 1.27 mm |
| Shield Width | 30.4 mm |
| Width | 31 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `mosaic-T` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A10 | ONOFF | input |
| A11 | nRST_IN | input |
| A12 | MODULE_RDY | output |
| A13 | Reserved_NC | no_connect |
| A14 | GPLED | output |
| A15 | GND | power_in |
| A16 | GND | power_in |
| A17 | GND | power_in |
| A18 | VDD_3V3 | power_in |
| A19 | VDD_3V3 | power_in |
| A2 | RTC_XTALO | output |
| A20 | VDD_3V3 | power_in |
| A21 | GND | power_in |
| A22 | GND | power_in |
| A23 | GND | power_in |
| A3 | RTC_XTALI | input |
| A4 | GND | power_in |
| A5 | USB_DEV_P | bidirectional |
| A6 | USB_DEV_N | bidirectional |
| A7 | GND | power_in |
| A8 | USB_VBUS1 | power_in |
| A9 | Reserved_NC | no_connect |
| AA1 | SD1_CLK | output |
| AA10 | Reserved_NC | no_connect |
| AA11 | Reserved_NC | no_connect |
| AA12 | Reserved_NC | no_connect |
| AA13 | GND | power_in |
| AA14 | GND | power_in |
| AA15 | GND | power_in |
| AA16 | GND | power_in |
| AA17 | GND | power_in |
| AA18 | GND | power_in |
| AA19 | GND | power_in |
| AA2 | RMII_CLK | output |
| AA20 | GND | power_in |
| AA21 | GND | power_in |
| AA22 | GND | power_in |
| AA23 | GND | power_in |
| AA3 | Reserved_NC | no_connect |
| AA4 | GP1 | output |
| AA5 | Reserved_NC | no_connect |
| AA6 | Reserved_NC | no_connect |
| AA7 | Reserved_NC | no_connect |
| AA8 | Reserved_NC | no_connect |
| AA9 | Reserved_NC | no_connect |
| AB1 | SD1_CMD | output |
| AB10 | Reserved_NC | no_connect |
| AB11 | Reserved_NC | no_connect |
| AB12 | Reserved_NC | no_connect |
| AB13 | GND | power_in |
| AB14 | GND | power_in |
| AB15 | GND | power_in |
| AB16 | GND | power_in |
| AB17 | GND | power_in |
| AB18 | GND | power_in |
| AB19 | GND | power_in |
| AB2 | GND | power_in |
| AB20 | GND | power_in |
| AB21 | GND | power_in |
| AB22 | GND | power_in |
| AB23 | GND | power_in |
| AB3 | GND | power_in |
| AB4 | GND | power_in |
| AB5 | GND | power_in |
| AB6 | GND | power_in |
| AB7 | Reserved_GND | power_in |
| AB8 | GND | power_in |
| AB9 | Reserved_NC | no_connect |
| AC1 | Reserved_NC | no_connect |
| AC10 | Reserved_NC | no_connect |
| AC11 | Reserved_NC | no_connect |
| AC12 | Reserved_NC | no_connect |
| AC13 | GND | power_in |
| AC14 | VTUNE | no_connect |
| AC15 | GND | power_in |
| AC16 | REF_O | output |
| AC17 | REF_I | input |
| AC18 | GND | power_in |
| AC19 | GND | power_in |
| AC2 | Reserved_NC | no_connect |
| AC20 | ANT_1 | passive |
| AC21 | GND | power_in |
| AC22 | GND | power_in |
| AC23 | GND | power_in |
| AC3 | SYNC | input |
| AC4 | 1V8_OUT | power_out |
| AC5 | Reserved_NC | no_connect |
| AC6 | EVENTA | input |
| AC7 | EVENTB | input |
| AC8 | PPSO | output |
| AC9 | Reserved_NC | no_connect |
| B1 | RXD1 | input |
| B10 | Reserved_NC | no_connect |
| B11 | Reserved_NC | no_connect |
| B12 | Reserved_NC | no_connect |
| B13 | GND | power_in |
| B14 | Reserved_NC | no_connect |
| B15 | Reserved_NC | no_connect |
| B16 | PMIC_ON_REQ | output |
| B17 | GND | power_in |
| B18 | VDD_3V3 | power_in |
| B19 | VDD_3V3 | power_in |
| B2 | LOGLED | output |
| B20 | VDD_3V3 | power_in |
| B21 | GND | power_in |
| B22 | Reserved_NC | no_connect |
| B23 | Reserved_NC | no_connect |
| B3 | Reserved_NC | no_connect |
| B4 | GND | power_in |
| B5 | GND | power_in |
| B6 | GND | power_in |
| B7 | GND | power_in |
| B8 | VDD_BAT | power_in |
| B9 | Reserved_NC | no_connect |
| C1 | RTS1 | output |
| C10 | Reserved_NC | no_connect |
| C11 | Reserved_NC | no_connect |
| C12 | Reserved_NC | no_connect |
| C13 | Reserved_NC | no_connect |
| C14 | Reserved_NC | no_connect |
| C15 | GND | power_in |
| C16 | GND | power_in |
| C17 | GND | power_in |
| C18 | VDD_3V3 | power_in |
| C19 | VDD_3V3 | power_in |
| C2 | Reserved_NC | no_connect |
| C20 | VDD_3V3 | power_in |
| C21 | Reserved_NC | no_connect |
| C22 | Reserved_NC | no_connect |
| C23 | GND | power_in |
| C3 | Reserved_NC | no_connect |
| C4 | GND | power_in |
| C5 | Reserved_NC | no_connect |
| C6 | Reserved_NC | no_connect |
| C7 | GND | power_in |
| C8 | Reserved_NC | no_connect |
| C9 | Reserved_NC | no_connect |
| D1 | TXD1 | output |
| D2 | GND | power_in |
| D21 | GND | power_in |
| D22 | GND | power_in |
| D23 | GND | power_in |
| D3 | RXD4 | input |
| E1 | CTS1 | input |
| E2 | GND | power_in |
| E21 | GND | power_in |
| E22 | GND | power_in |
| E23 | GND | power_in |
| E3 | TXD4 | output |
| F1 | RXD2 | input |
| F2 | nRST_LAN | output |
| F21 | GND | power_in |
| F22 | GND | power_in |
| F23 | GND | power_in |
| F3 | Reserved_NC | no_connect |
| G1 | RTS2 | output |
| G2 | GND | power_in |
| G21 | GND | power_in |
| G22 | Reserved_NC | no_connect |
| G23 | GND | power_in |
| G3 | Reserved_NC | no_connect |
| H1 | TXD2 | output |
| H2 | RMII_TXD1 | output |
| H21 | GND | power_in |
| H22 | GND | power_in |
| H23 | GND | power_in |
| H3 | Reserved_NC | no_connect |
| J1 | CTS2 | input |
| J2 | RMII_TXD0 | output |
| J21 | GND | power_in |
| J22 | GND | power_in |
| J23 | GND | power_in |
| J3 | Reserved_NC | no_connect |
| K1 | RXD3 | input |
| K2 | GND | power_in |
| K21 | GND | power_in |
| K22 | GND | power_in |
| K23 | GND | power_in |
| K3 | LOGBUTTON | input |
| L1 | RTS3 | output |
| L2 | RMII_TXEN | output |
| L21 | GND | power_in |
| L22 | GND | power_in |
| L23 | GND | power_in |
| L3 | GP2 | output |
| M1 | TXD3 | output |
| M2 | RMII_RXER | input |
| M21 | GND | power_in |
| M22 | GND | power_in |
| M23 | 2V8_IN | power_in |
| M3 | GPLED2 | output |
| N1 | CTS3 | input |
| N2 | RMII_CRSDV | input |
| N21 | GND | power_in |
| N22 | GND | power_in |
| N23 | 2V8_OUT | power_out |
| N3 | Reserved_NC | no_connect |
| P1 | GND | power_in |
| P2 | GND | power_in |
| P21 | GND | power_in |
| P22 | GND | power_in |
| P23 | VANT | power_in |
| P3 | GND | power_in |
| R1 | Reserved_NC | no_connect |
| R2 | RMII_RXD0 | input |
| R21 | GND | power_in |
| R22 | GND | power_in |
| R23 | VANT | power_in |
| R3 | GND | power_in |
| T1 | Reserved_NC | no_connect |
| T2 | RMII_RXD1 | input |
| T21 | GND | power_in |
| T22 | GND | power_in |
| T23 | GND | power_in |
| T3 | Reserved_NC | no_connect |
| U1 | Reserved_NC | no_connect |
| U2 | GND | power_in |
| U21 | GND | power_in |
| U22 | GND | power_in |
| U23 | GND | power_in |
| U3 | Reserved_NC | no_connect |
| V1 | Reserved_NC | no_connect |
| V2 | MDC | output |
| V21 | GND | power_in |
| V22 | GND | power_in |
| V23 | ANT_2 | passive |
| V3 | Reserved_NC | no_connect |
| W1 | Reserved_NC | no_connect |
| W2 | MDIO | bidirectional |
| W21 | GND | power_in |
| W22 | GND | power_in |
| W23 | GND | power_in |
| W3 | Reserved_NC | no_connect |
| Y1 | SD1_DATA0 | bidirectional |
| Y2 | GND | power_in |
| Y21 | GND | power_in |
| Y22 | GND | power_in |
| Y23 | GND | power_in |
| Y3 | Reserved_NC | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-timing-gnss-breakout-mosaic-t.html)



mosaic Hardware Manual v1.11.0 pp. 10&#x2013;30, 42&#x2013;43, 71 via SparkFun GPS-28731. Product designation shown on module. Board link is for the breakout. Confirm numeric SKU and licensing with Septentrio.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_gnss_timing_septentrio_mosaic_t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `gnss` |
| 4 | `timing` |
| 14 | `septentrio` |
| 15 | `mosaic_t` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_gnss_timing_septentrio_mosaic_t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_gnss_timing_septentrio_mosaic_t.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_gnss_timing_septentrio_mosaic_t)



[Browse this category](../../navigation/electronic/module/gnss/timing/septentrio/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).