# STMicroelectronics STMPE610QTR touchscreen controller with GPIO

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/controller/resistive_touch_screen/qfn_16/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`472ATE`** or the three words **high forest eagle**.






## Drawing and model handoff

- **dimensions** — Body 3 &#x00D7; 3 mm. Height up to 1 mm. Pitch 0.5 mm. Exposed pad 1.7 &#x00D7; 1.7 mm.
- **land pattern** — Table 26 gives 0.30 &#x00D7; 0.80 mm lands and 3.80 mm span. Compare Fig. 14 centre pattern separately.
- **marking** — "610C". Figure 17. Keep pin 1 clear.
- **marking source** — datsheet.pdf p. 54
- **model reference** — Package_DFN_QFN:QFN-16-1EP_3x3mm_P0.5mm_EP1.7x1.7mm
- **open questions** — No exact symbol. Pin table lists 16 pins and does not specify the electrical treatment of pad 17. Confirm before routing.
- **orientation** — Top view per Fig. 2 has pin 1 at bottom left. Pin 8 NC. Ground 10. Mode low for I&#x00B2;C and high for SPI.
- **package reference** — QFN16 with exposed metal.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_controller_resistive_touch_screen_qfn_16_stmicroelectronics_stmpe610qtr` |
| Type | IC |
| Package / style | qfn 16 |
| Outline | 3 &#x00D7; 3 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Adc | 6 inputs, 12 bits |
| Gpio | 6 lines |
| Interface | SPI or I&#x00B2;C |
| Supply voltage | 1.8 to 3.3 V |
| Touch panel | 4-wire resistive |





## Engineering drawings


[![STMicroelectronics STMPE610QTR touchscreen controller with GPIO A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Tape and reel. ST marks this document obsolete. Legacy boards only.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 1.7 mm |
| Exposed Pad Width | 1.7 mm |
| Lead Pitch | 0.5 mm |
| Length | 3 mm |
| Maximum Height | 1 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `STMPE610QTR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Y-/GPIO7 | passive |
| 2 | INT | open_collector |
| 3 | A0/DOUT | passive |
| 4 | SCLK | input |
| 5 | SDAT/CS | passive |
| 6 | VCC | power_in |
| 7 | DIN | input |
| 8 | NC | no_connect |
| 9 | MODE | input |
| 10 | GND | power_in |
| 11 | IN2/GPIO2 | passive |
| 12 | IN3/GPIO3 | passive |
| 13 | X+/GPIO4 | passive |
| 14 | VIO | power_in |
| 15 | Y+/GPIO5 | passive |
| 16 | X-/GPIO6 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.st.com/resource/en/datasheet/stmpe610.pdf)



ST Doc ID 15432 Rev 4 September 2011. Device summary p. 1, pin configuration pp. 5&#x2013;7, mechanical and land data pp. 49&#x2013;51.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_controller_resistive_touch_screen_qfn_16_stmicroelectronics_stmpe610qtr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `controller` |
| 4 | `resistive_touch_screen` |
| 5 | `qfn_16` |
| 14 | `stmicroelectronics` |
| 15 | `stmpe610qtr` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_controller_resistive_touch_screen_qfn_16_stmicroelectronics_stmpe610qtr.kicad_mod) |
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
| **Qfn-16-1ep 3x3mm p0.5mm ep1.7x1.7mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-16-1EP_3x3mm_P0.5mm_EP1.7x1.7mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_controller_resistive_touch_screen_qfn_16_stmicroelectronics_stmpe610qtr)



[Browse this category](../../navigation/electronic/ic/controller/resistive_touch_screen/qfn_16/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).