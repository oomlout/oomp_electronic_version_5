# OBD Solutions STN1110-I/MM multiprotocol OBD to UART interpreter, QFN-S 28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/obd_to_uart_interpreter/qfn_28/obd_solutions/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7W8Y0D`** or the three words **ski time divide**.






## Drawing and model handoff

- **assembly** — Hold assembly. Review thermal paddle, stencil, 16 MHz oscillator, VCAP, CAN and UART pull-ups, input protection, firmware pin remapping and HOST_PRESENT sleep behavior.
- **board evidence** — Rank 1005. SparkFun OBD-II UART IC1 SCANTOOL original EAGLE device explicitly names STN1110-QFN. UART 13/14, CAN 11/12, 3.3 V 10/25, VCAP 17 and HOST_PRESENT 9. All 28 pad centres agree with p. 30. Original 0.35 mm lands and grounded EXP 1 mm square differ from proposed lands.
- **dimensions** — 6.00 mm square, 0.90 &#x00B1;0.10 mm high, 0.65 mm pitch. Exposed metal nominal 3.70 mm square with limits 3.65&#x2013;4.70 mm.
- **land pattern** — P. 30 C04-2124. Pads 0.85 &#x00D7; 0.40 mm on 0.65 mm pitch with 6.00 mm opposing centres. Centre 3.70 mm square chosen for nominal paddle within 4.70 mm maximum. Nine 1 mm square paste windows provide 65.74% coverage, process review required.
- **marking** — P. 29 permits a variable visual index. Illustrate the index only. P. 5 is a schematic pinout and does not establish the physical top legend.
- **model reference** — P. 29 C04-124B nominal package. Tip radii, edge finish and index recess illustrative.
- **orientation** — Pin 1 upper left per p. 5, increase down left. Package drawing p. 29 is rotated 180&#x00B0; from this pinout.
- **package reference** — STN1110-I/MM QFN-S. Table 1 QFN-S pin column. Pin 12 CAN_TX/GP9 per p. 6, p. 5 drawing duplicates GP8. Pad 29 represents isolated thermal PAD, connect externally to VSS per p. 5.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | OBD Solutions |
| OOMP ID | `electronic_ic_interface_obd_to_uart_interpreter_qfn_28_obd_solutions_stn1110_i_mm` |
| Type | IC |
| Package / style | qfn 28 |
| Outline | 6.0 &#x00D7; 6.0 mm |
| Documented pins | 29 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | ELM327-compatible UART and external OBD transceiver interfaces. 16 MHz crystal. |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Outputs | CAN_TX, UART_TX, PWR_CTRL and OBD LEDs are open drain. Pin 18 doubles as RST_NVM input. Use pull-ups as specified. |
| Power | VCAP to ground with 4.7&#x2013;10 &#x00B5;F, 16 V ceramic or tantalum, ESR below 5 &#x03A9; per p. 10. Verify C4 rating and the recommended trace length of at most 6 mm. Keep VCAP separate from VDD. |
| Supply | VDD 3.0&#x2013;3.6 V, AVDD within 0.3 V of VDD and 3.0&#x2013;3.6 V. |





## Engineering drawings


[![OBD Solutions STN1110-I/MM multiprotocol OBD to UART interpreter, QFN-S 28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Tube SKU 365121. Legacy part. Manufacturer recommends STN2100 for new designs. No substitution approved.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 3.7 mm |
| Height | 0.9 mm |
| Length | 6.0 mm |
| Pitch | 0.65 mm |
| Terminal Length | 0.4 mm |
| Terminal Width | 0.38 mm |
| Width | 6.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `STN1110-I/MM` |
| JLCPCB | [`C9900114113`](https://jlcpcb.com/partdetail/C9900114113) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{VPW_RX}/GP1 | input |
| 2 | PWM_RX/GP0 | input |
| 3 | J1850_BUS+_TX/GP2 | output |
| 4 | ~{J1850_BUS-_TX}/GP3 | output |
| 5 | VSS | power_in |
| 6 | OSC1 | input |
| 7 | OSC2 | output |
| 8 | ~{ISO_RX}/GP5 | input |
| 9 | ~{SLEEP}/GP18 | input |
| 10 | VDD | power_in |
| 11 | CAN_RX/GP8 | input |
| 12 | CAN_TX/GP9 | open_collector |
| 13 | UART_RX | input |
| 14 | UART_TX | open_collector |
| 15 | ~{PWR_CTRL}/GP19 | open_collector |
| 16 | VSS | power_in |
| 17 | VCAP | passive |
| 18 | ~{OBD_TX_LED}/~{RST_NVM}/GP22 | bidirectional |
| 19 | ~{OBD_RX_LED}/~{INT}/GP23 | open_collector |
| 20 | ~{UART_TX_LED}/GP24 | output |
| 21 | ~{UART_RX_LED}/GP25 | output |
| 22 | ~{ISO_K_TX}/GP6 | output |
| 23 | ~{ISO_L_TX}/GP7 | output |
| 24 | AVSS | power_in |
| 25 | AVDD | power_in |
| 26 | ~{RESET} | input |
| 27 | ANALOG_IN | input |
| 28 | PWM/~{VPW}/GP4 | output |
| 29 | VSS | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



OBD Solutions STN1110DSG via official ScanTool download linked by https://www.obdsol.com/solutions/chips/stn1110/. Pinout pp. 5&#x2013;9, supplies p. 23, package and PCB pp. 29&#x2013;30, order p. 31. Document revision G despite filename.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_obd_to_uart_interpreter_qfn_28_obd_solutions_stn1110_i_mm)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `obd_to_uart_interpreter` |
| 5 | `qfn_28` |
| 14 | `obd_solutions` |
| 15 | `stn1110_i_mm` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_obd_to_uart_interpreter_qfn_28_obd_solutions_stn1110_i_mm.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_obd_to_uart_interpreter_qfn_28_obd_solutions_stn1110_i_mm.kicad_mod) |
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
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_obd_to_uart_interpreter_qfn_28_obd_solutions_stn1110_i_mm)



[Browse this category](../../navigation/electronic/ic/interface/obd_to_uart_interpreter/qfn_28/obd_solutions/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).