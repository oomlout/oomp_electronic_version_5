# WCH CH334F four-port USB 2.0 hub

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/usb_2_hub_4_port/qfn_24/wch/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3L17OO`** or the three words **forward tobacco aerobic**.






## Drawing and model handoff

- **dimensions** — Body 4 &#x00D7; 4 mm. Height up to 0.8 mm. Pitch 0.5 mm. Exposed pad 2.6 &#x00D7; 2.6 mm.
- **land pattern** — Ground paddle 0 on the WCH drawing is KiCad pad 25. Use 2.6 mm nominal paddle.
- **model reference** — Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm
- **open questions** — Sample board THERM is 1.778 mm square. Check paste and thermal vias. Master symbol default is 2.7 mm. Selected footprint follows section 5.5.
- **orientation** — Pin 1 OVCUR. Upstream pair 14 and 15.
- **package reference** — QFN24 4 &#x00D7; 4 &#x00D7; 0.75 mm nominal.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | WCH |
| OOMP ID | `electronic_ic_interface_usb_2_hub_4_port_qfn_24_wch_ch334f` |
| Type | IC |
| Package / style | qfn 24 |
| Outline | 4 &#x00D7; 4 mm |
| Documented pins | 25 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Downstream ports | 4 |
| High speed | 480 Mbit/s |
| Interface | USB 2.0 |





## Engineering drawings


[![WCH CH334F four-port USB 2.0 hub A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.6 mm |
| Exposed Pad Width | 2.6 mm |
| Lead Pitch | 0.5 mm |
| Length | 4 mm |
| Maximum Height | 0.8 mm |
| Width | 4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CH334F` |
| JLCPCB | [`C5187527`](https://jlcpcb.com/partdetail/C5187527) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{OVCUR} | input |
| 2 | NC | no_connect |
| 3 | XO | passive |
| 4 | XI | passive |
| 5 | DM4- | bidirectional |
| 6 | DP4+ | bidirectional |
| 7 | DM3- | bidirectional |
| 8 | DP3+ | bidirectional |
| 9 | DM2- | bidirectional |
| 10 | DP2+ | bidirectional |
| 11 | DM1- | bidirectional |
| 12 | DP1+ | bidirectional |
| 13 | LED3/SCL | bidirectional |
| 14 | DMU- | bidirectional |
| 15 | DPU+ | bidirectional |
| 16 | ~{RESET}/CDP | input |
| 17 | NC | no_connect |
| 18 | PSELF | input |
| 19 | V5 | power_in |
| 20 | VDD33_{LDO} | power_out |
| 21 | LED4/SDA | bidirectional |
| 22 | LED1 | bidirectional |
| 23 | LED2 | bidirectional |
| 24 | ~{PWREN} | output |
| 25 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



WCH CH334/CH335 V2.91 pp. 1&#x2013;3 CH334F diagram and p. 23 section 5.5 QFN24.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_usb_2_hub_4_port_qfn_24_wch_ch334f)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `usb_2_hub_4_port` |
| 5 | `qfn_24` |
| 14 | `wch` |
| 15 | `ch334f` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_usb_2_hub_4_port_qfn_24_wch_ch334f.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_usb_2_hub_4_port_qfn_24_wch_ch334f.kicad_mod) |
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
| **Qfn-24-1ep 4x4mm p0.5mm ep2.6x2.6mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_usb_2_hub_4_port_qfn_24_wch_ch334f)



[Browse this category](../../navigation/electronic/ic/interface/usb_2_hub_4_port/qfn_24/wch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).