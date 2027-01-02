# STMicroelectronics STUSB4500QTR USB Type-C Power Delivery sink controller, QFN-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/usb_type_c_pd_sink/qfn_24/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8KZC4L`** or the three words **swim sand ability**.






## Drawing and model handoff

- **assembly** — Verify VSYS rail and power sequencing, address jumpers, PD profile limits, MOSFET drive and discharge component ratings. Ground exposed pad.
- **board evidence** — SparkFun USB-C power delivery board U1 IC-14684. P$1&#x2013;25 match KiCad by number. 1/2 and 4/5 paired for dead battery. 3, 11, 17 open. C2/C1 1 &#x00B5;F at 21/23. VSYS pin 22 on board VDD, chip VDD pin 24 on VIN. R7 and R3 1 k&#x03A9; discharge paths.
- **dimensions** — 4 &#x00D7; 4 &#x00B1;0.05 mm, height 0.80&#x2013;1.00. Pitch 0.50. Pad width 0.25 nominal. EP 2.55&#x2013;2.80 square.
- **land pattern** — ST Fig. 12 and SparkFun 0.60 &#x00D7; 0.25 at &#x00B1;1.90, 4.40 outer span. KiCad 0.825 &#x00D7; 0.25 at &#x00B1;1.9625. All 0.50 pitch and centre land 2.70 square. Check stencil.
- **marking** — C2678061 photograph pin one upper left. 4500 central. Omit logo, e4 and trace code.
- **model reference** — KiCad 4 &#x00D7; 4 QFN EP2.7 with native height 0.77 adjusted to 0.90 nominal.
- **orientation** — CC1DB at upper left. 1&#x2013;6 down left, 7&#x2013;12 across bottom, 13&#x2013;18 up right, 19&#x2013;24 across top right to left. EP 25 to GND. Pin 18 monitors and discharges VBUS despite KiCad input type.
- **package reference** — QFN-24 EP top view Fig. 2. Package Fig. 11 and Table 23.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_interface_usb_type_c_pd_sink_qfn_24_stmicroelectronics_stusb4500qtr` |
| Type | IC |
| Package / style | qfn 24 |
| Outline | 4.00 &#x00B1;0.05 &#x00D7; 4.00 &#x00B1;0.05 mm |
| Documented pins | 25 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Profiles | Up to three configurable sink PDOs |
| Reset | Active high |
| Temperature | &#x2212;40 to +105 &#x00B0;C |
| Vdd | 4.1 to 22 V |
| Vsys | 3.0 to 5.5 V |





## Engineering drawings


[![STMicroelectronics STUSB4500QTR USB Type-C Power Delivery sink controller, QFN-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.7 mm |
| Exposed Pad Width | 2.7 mm |
| Height | 0.9 mm |
| Length | 4.0 mm |
| Maximum Height | 1.0 mm |
| Pitch | 0.5 mm |
| Terminal Length | 0.4 mm |
| Terminal Width | 0.25 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `STUSB4500QTR` |
| JLCPCB | [`C2678061`](https://jlcpcb.com/partdetail/C2678061) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CC1DB | bidirectional |
| 2 | CC1 | bidirectional |
| 3 | NC | no_connect |
| 4 | CC2 | bidirectional |
| 5 | CC2DB | bidirectional |
| 6 | RESET | input |
| 7 | SCL | input |
| 8 | SDA | bidirectional |
| 9 | DISCH | bidirectional |
| 10 | GND | power_in |
| 11 | ATTACH | open_collector |
| 12 | ADDR0 | input |
| 13 | ADDR1 | input |
| 14 | POWER_OK3 | open_collector |
| 15 | GPIO | open_collector |
| 16 | VBUS_EN_SNK | open_collector |
| 17 | A_B_SIDE | open_collector |
| 18 | VBUS_VS_DISCH | input |
| 19 | ALERT | open_collector |
| 20 | POWER_OK2 | open_collector |
| 21 | VREG_1V2 | power_out |
| 22 | VSYS | power_in |
| 23 | VREG_2V7 | power_out |
| 24 | VDD | power_in |
| 25 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ST DS12499 Rev 5 pp. 1, 3&#x2013;4 and 31&#x2013;32. QTR QFN order confirmed by package and C2678061. BJR uses WLCSP.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_usb_type_c_pd_sink_qfn_24_stmicroelectronics_stusb4500qtr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `usb_type_c_pd_sink` |
| 5 | `qfn_24` |
| 14 | `stmicroelectronics` |
| 15 | `stusb4500qtr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_usb_type_c_pd_sink_qfn_24_stmicroelectronics_stusb4500qtr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_usb_type_c_pd_sink_qfn_24_stmicroelectronics_stusb4500qtr.kicad_mod) |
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
| **Qfn-24-1ep 4x4mm p0.5mm ep2.7x2.7mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_usb_type_c_pd_sink_qfn_24_stmicroelectronics_stusb4500qtr)



[Browse this category](../../navigation/electronic/ic/interface/usb_type_c_pd_sink/qfn_24/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).