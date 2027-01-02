# Texas Instruments SN74LS595N octal LS serial-in parallel-out shift register with three-state latched outputs

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/logic/serial_in_parallel_out_shift_register/dip_16/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`88743G`** or the three words **spot useless twelve**.






## Drawing and model handoff

- **assembly** — Candidate. Verify TTL supply, LED currents and actual manufacturer. Exclude 74HC595N, HCT and SOIC.
- **board evidence** — Five 74595NLS sites match after rotation. 8 and 13 grounded, 16 VCC. SCL on 10 is clear, four on CLEAR and one tied high. Check 9 to 14 serial chain and VCC.
- **dimensions** — 18.92&#x2013;19.69 x 6.10&#x2013;6.60 mm body, 5.08 mm max above seating plane. Dimensions include nominal KiCad leads.
- **land pattern** — KiCad default DIP, 2.54 pitch, 7.62 rows, 0.80 drill. Source 0.8128 mm drill. Confirm finished hole clearance.
- **marking** — TI ordering addendum p. 6 lists SN74LS595N. Omit variable production codes. Placement illustrative.
- **model reference** — Standard KiCad DIP-16, moulded notch at pin 1 end. Lead form illustrative.
- **orientation** — Pin 1 QB top left in KiCad. Rotate counterclockwise to put 1 at lower left as on source boards.
- **package reference** — N 16-pin PDIP, JEDEC MS-001 BB.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_logic_serial_in_parallel_out_shift_register_dip_16_texas_instruments_sn74ls595n` |
| Type | IC |
| Package / style | dip 16 |
| Outline | 7.874 &#x00D7; 19.177 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | 20 MHz maximum shift clock |
| Interface | LS TTL, VIH 2 V minimum, VIL 0.8 V maximum |
| Outputs | Three-state QA through QH, serial QH prime |
| Supply | 4.75 to 5.25 V |
| Temperature | 0 to 70 &#x00B0;C |





## Engineering drawings


[![Texas Instruments SN74LS595N octal LS serial-in parallel-out shift register with three-state latched outputs A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 6.35 mm |
| Height | 6.98 mm |
| Lead Pitch | 2.54 mm |
| Length | 7.874 mm |
| Row Pitch | 7.62 mm |
| Width | 19.177 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SN74LS595N` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | QB | tri_state |
| 2 | QC | tri_state |
| 3 | QD | tri_state |
| 4 | QE | tri_state |
| 5 | QF | tri_state |
| 6 | QG | tri_state |
| 7 | QH | tri_state |
| 8 | GND | power_in |
| 9 | QH_prime | output |
| 10 | ~SRCLR | input |
| 11 | SRCK | input |
| 12 | RCK | input |
| 13 | ~G | input |
| 14 | SER | input |
| 15 | QA | tri_state |
| 16 | VCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/SN74LS595/part-details/SN74LS595N)



Texas Instruments SDLS006. Pinout p. 1, conditions p. 3, ordering and marking p. 6, N mechanical data p. 15. Active, 25 per tube, NiPdAu.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_logic_serial_in_parallel_out_shift_register_dip_16_texas_instruments_sn74ls595n)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `logic` |
| 4 | `serial_in_parallel_out_shift_register` |
| 5 | `dip_16` |
| 14 | `texas_instruments` |
| 15 | `sn74ls595n` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_logic_serial_in_parallel_out_shift_register_dip_16_texas_instruments_sn74ls595n.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_logic_serial_in_parallel_out_shift_register_dip_16_texas_instruments_sn74ls595n.kicad_mod) |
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
| **Dip-16 w7.62mm** | — | [STEP](data/kicad_models/Package_DIP.3dshapes/DIP-16_W7.62mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_logic_serial_in_parallel_out_shift_register_dip_16_texas_instruments_sn74ls595n)



[Browse this category](../../navigation/electronic/ic/logic/serial_in_parallel_out_shift_register/dip_16/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).