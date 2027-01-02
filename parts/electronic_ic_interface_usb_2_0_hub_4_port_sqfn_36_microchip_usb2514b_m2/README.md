# Microchip USB2514B/M2 four-port high-speed USB 2.0 hub controller, SQFN-36

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/usb_2_0_hub_4_port/sqfn_36/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9PAC6P`** or the three words **weather erosion multiply**.






## Drawing and model handoff

- **assembly** — Verify M2 and temperature grade. Ground 37. Review pad overlap, strap pulls, 3.3 V bypass, RBIAS, CRFILT and PLLFILT. Confirm unused ports disabled and port power protection.
- **board evidence** — RTK EVK U15 original EAGLE USB251XB variant _USB2514B. All 36 pads and EP mapped. LARA, ZED, NEO on 1&#x2013;3 respectively. Port 4 and OCS/power switches open. 11 and EP grounded. Verify fourth port disable, local power and EEPROM configuration.
- **dimensions** — 6 &#x00D7; 6 &#x00B1;0.10, height 0.90 &#x00B1;0.10, exposed pad 3.70 &#x00B1;0.10. Terminals 0.25 &#x00D7; 0.60 nominal.
- **land pattern** — Microchip p. 48 gives 0.28 &#x00D7; 0.90 at 2.75 mm from centre for 4.60 inner gap. KiCad 0.25 &#x00D7; 0.825 at 2.9375. Check heel overlap and stencil against manufacturer recommendation. EP 3.7 both.
- **marking** — Section 8.1 commercial, x=4, blank temperature suffix. USB2514B only. Omit logo, revision, internal, plant, origin, week and trace codes.
- **model reference** — KiCad 6 mm 36-terminal QFN with 3.7 mm exposed pad. Display Z corrected from 0.77 to 0.90. Fixed first line only.
- **orientation** — Figure 3-3 top, dot upper left by USBDM_DN1. Count down the left edge. KiCad 37 is VSS exposed ground.
- **package reference** — M2 tray, extended commercial. Exclude -I industrial and legacy AEZC. Source gives USB2514B and IC-15827 without a packing suffix.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_interface_usb_2_0_hub_4_port_sqfn_36_microchip_usb2514b_m2` |
| Type | IC |
| Package / style | sqfn 36 |
| Outline | 6.0 &#x00D7; 6.0 mm |
| Documented pins | 37 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Bias | 12.0 k&#x03A9; &#x00B1;1% RBIAS to ground |
| Ports | 4 |
| Speed | USB 2.0 high-speed, full-speed, low-speed downstream |
| Supply | 3.3 V |
| Temperature | 0 to +85 &#x00B0;C extended commercial |





## Engineering drawings


[![Microchip USB2514B/M2 four-port high-speed USB 2.0 hub controller, SQFN-36 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.7 mm |
| Exposed Pad Width | 3.7 mm |
| Height | 0.9 mm |
| Lead Pitch | 0.5 mm |
| Length | 6.0 mm |
| Width | 6.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `USB2514B/M2` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | USBDM_DN1/PRT_DIS_M1 | bidirectional |
| 2 | USBDP_DN1/PRT_DIS_P1 | bidirectional |
| 3 | USBDM_DN2/PRT_DIS_M2 | bidirectional |
| 4 | USBDP_DN2/PRT_DIS_P2 | bidirectional |
| 5 | VDDA33 | power_in |
| 6 | USBDM_DN3/PRT_DIS_M3 | bidirectional |
| 7 | USBDP_DN3/PRT_DIS_P3 | bidirectional |
| 8 | USBDM_DN4/PRT_DIS_M4 | bidirectional |
| 9 | USBDP_DN4/PRT_DIS_P4 | bidirectional |
| 10 | VDDA33 | power_in |
| 11 | TEST | input |
| 12 | PRTPWR1/BC_EN1 | bidirectional |
| 13 | OCS_N1 | input |
| 14 | CRFILT | input |
| 15 | VDD33 | power_in |
| 16 | PRTPWR2/BC_EN2 | bidirectional |
| 17 | OCS_N2 | input |
| 18 | PRTPWR3/BC_EN3 | bidirectional |
| 19 | OCS_N3 | input |
| 20 | PRTPWR4/BC_EN4 | bidirectional |
| 21 | OCS_N4 | input |
| 22 | SDA/SMBDATA/NON_REM1 | bidirectional |
| 23 | VDD33 | power_in |
| 24 | SCL/SMBCLK/CFG_SEL0 | bidirectional |
| 25 | HS_IND/CFG_SEL1 | bidirectional |
| 26 | RESET_N | input |
| 27 | VBUS_DET | input |
| 28 | SUSP_IND/LOCAL_PWR/NON_REM0 | bidirectional |
| 29 | VDDA33 | power_in |
| 30 | USBDM_UP | bidirectional |
| 31 | USBDP_UP | bidirectional |
| 32 | XTALOUT | output |
| 33 | XTALIN/CLKIN | input |
| 34 | PLLFILT | input |
| 35 | RBIAS | input |
| 36 | VDDA33 | power_in |
| 37 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/USB2514B)



Microchip DS00001692C p. 9 figure 3-3, pp. 10&#x2013;16 pin functions, p. 46 marking, p. 48 SQFN package and p. 55 order codes.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_usb_2_0_hub_4_port_sqfn_36_microchip_usb2514b_m2)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `usb_2_0_hub_4_port` |
| 5 | `sqfn_36` |
| 14 | `microchip` |
| 15 | `usb2514b_m2` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_usb_2_0_hub_4_port_sqfn_36_microchip_usb2514b_m2.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_usb_2_0_hub_4_port_sqfn_36_microchip_usb2514b_m2.kicad_mod) |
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
| **Qfn-36-1ep 6x6mm p0.5mm ep3.7x3.7mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-36-1EP_6x6mm_P0.5mm_EP3.7x3.7mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_usb_2_0_hub_4_port_sqfn_36_microchip_usb2514b_m2)



[Browse this category](../../navigation/electronic/ic/interface/usb_2_0_hub_4_port/sqfn_36/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).