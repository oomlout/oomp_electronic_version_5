# Silicon Labs CP2102N-A02-GQFN24R USB to UART bridge with separate VIO, QFN-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/usb_to_uart/qfn_24/silicon_labs/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5ZPOHV`** or the three words **office mix journey**.






## Drawing and model handoff

- **assembly** — Leave pins 10 and 16 floating. Use a VBUS sense divider, verify local bypass capacitors and check RSTb pull-up and I/O levels before assignment.
- **board evidence** — Rank 50. Three Adafruit EP lands 2.50 mm, SparkFun 2.45 mm. All four ground EP, pair VIO with VDD and place D+/D&#x2212; at 3/4. Only SparkFun supplies the exact MPN. Friend IC1 NC16 is named N$2 with no other guide endpoint. Confirm isolated and check RI/CLK configuration where RI is grounded.
- **dimensions** — 4 &#x00D7; 4 mm, 0.70&#x2013;0.80 mm high, pitch 0.5 mm. Terminals 0.25 &#x00D7; 0.40 mm, 2.45 mm square exposed pad nominal.
- **land pattern** — KiCad symbol default with 0.825 &#x00D7; 0.25 mm lands, 3.875 mm rows and 2.60 mm EP. Silicon Labs p. 39 calls for 0.85 &#x00D7; 0.30 on 3.90 mm rows and 2.55 mm EP. Verify stencil against p. 40, four 0.9 mm square openings at 1.2 mm pitch.
- **marking** — Figure 7.3 p. 40 with photograph https://rs.jlcpcb.com/smt-static/inner/image/component/8821916571393073152-C969151-white.jpg. Retain CP2102N only. Omit trace field, year, week and revision. The ordering suffix does not establish a firmware mark. Text centred illustratively.
- **model reference** — Nominal geometry from table 7.1, including 2.45 mm EP. KiCad STEP underside uses the larger 2.60 mm size. Dot, metal finish and radii illustrative.
- **orientation** — Pin 1 RI/CLK upper left, 6 VDD lower left, exposed pad 25 GND. Pin-one indicator shape can vary.
- **package reference** — A02 GQFN24 tape and reel. Distinct from A01 QFN28, CP2102 and QFN20.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Silicon Labs |
| OOMP ID | `electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2102n_a02_gqfn24r` |
| Type | IC |
| Package / style | qfn 24 |
| Outline | 4.0 &#x00D7; 4.0 mm |
| Documented pins | 25 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Ambient temperature | &#x2212;40 to +85 &#x00B0;C |
| Interface | USB to UART, four GPIOs, no charger detect |
| Vdd | 3.0 to 3.6 V |
| Vio | 1.71 V to VDD |
| Vregin | 3.0 to 5.25 V |





## Engineering drawings


[![Silicon Labs CP2102N-A02-GQFN24R USB to UART bridge with separate VIO, QFN-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 2.45 mm |
| Height | 0.75 mm |
| Lead Pitch | 0.5 mm |
| Length | 4.0 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CP2102N-A02-GQFN24R` |
| JLCPCB | [`C969151`](https://jlcpcb.com/partdetail/C969151) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RI/CLK | bidirectional |
| 2 | GND | power_in |
| 3 | D+ | bidirectional |
| 4 | D- | bidirectional |
| 5 | VIO | power_in |
| 6 | VDD | power_in |
| 7 | VREGIN | power_in |
| 8 | VBUS | input |
| 9 | RSTb | input |
| 10 | NC | no_connect |
| 11 | GPIO.3/WAKEUP | bidirectional |
| 12 | GPIO.2/RS485 | bidirectional |
| 13 | GPIO.1/RXT | bidirectional |
| 14 | GPIO.0/TXT | bidirectional |
| 15 | SUSPENDb | output |
| 16 | NC | no_connect |
| 17 | SUSPEND | output |
| 18 | CTS | input |
| 19 | RTS | output |
| 20 | RXD | input |
| 21 | TXD | output |
| 22 | DSR | input |
| 23 | DTR | output |
| 24 | DCD | input |
| 25 | GND_EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Silicon Labs CP2102N Rev 1.5. Selection p. 2, supply and VBUS pp. 5&#x2013;10, pins pp. 29&#x2013;31, QFN24 package and marking pp. 37&#x2013;40. Guide MF and document identify Silicon Labs. C969151 currently lists Skyworks under the same ordering code.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2102n_a02_gqfn24r)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `usb_to_uart` |
| 5 | `qfn_24` |
| 14 | `silicon_labs` |
| 15 | `cp2102n_a02_gqfn24r` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2102n_a02_gqfn24r.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2102n_a02_gqfn24r.kicad_mod) |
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
| **Qfn-24-1ep 4x4mm p0.5mm ep2.6x2.6mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2102n_a02_gqfn24r)



[Browse this category](../../navigation/electronic/ic/interface/usb_to_uart/qfn_24/silicon_labs/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).