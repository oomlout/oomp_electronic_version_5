# Texas Instruments TCA8418RTWR I&#x00B2;C keypad controller and 18-port GPIO expander, WQFN-24 EP

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/keypad_controller/wqfn_24_ep/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6TE9AD`** or the three words **push opinion mention**.






## Drawing and model handoff

- **assembly** — Verify thermal pad paste and clearance. Check active-low RESET and INT pullups and I&#x00B2;C pulls. Follow TI p. 3 guidance on unused rows and columns.
- **board evidence** — Adafruit IC1 QFN24_4MM_SMSC. R7&#x2013;R0, C0&#x2013;C9, GND, RST_3V, 3.3V, SDA_3V, SCL_3V, INT match. THERM ground maps to passive 25. Host 0.80 &#x00D7; 0.28 on 4.00 centres, 2.50 square EP.
- **dimensions** — TI p. 50. Body 4 &#x00B1;0.15 mm square, height 0.80 max. Pitch 0.50, EP 2.45 &#x00B1;0.10 square, 0.18&#x2013;0.30 wide terminals.
- **land pattern** — KiCad 0.875 &#x00D7; 0.30 on 3.875 centres, EP 2.45. TI p. 51 shows 0.60 &#x00D7; 0.24 on 3.80 centres, p. 52 stencil four 1.08 squares, KiCad four 0.99. Review paste coverage.
- **marking** — TI addendum p. 46 PZ418. LCSC C138713 photo.jpg upper line with pin 1 upper left. Omit TI and lot lines.
- **model reference** — RTW0024B drawing model. KiCad Texas RTW STEP with 2.70 EP does not match this case. Use nominal terminals and maximum package height.
- **orientation** — Top view p. 3 ROW7 pin 1 upper left. ROW0 is 8, COL0&#x2013;COL9 are 9&#x2013;18, pin 24 INT. EP 25 passive, ground permitted per TI E2E 723332 reference.jpg.
- **package reference** — TCA8418RTWR large reel WQFN-24 RTW0024B. Adafruit board identifies TCA8418 and package, packing unverified.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_interface_keypad_controller_wqfn_24_ep_texas_instruments_tca8418rtwr` |
| Type | IC |
| Package / style | wqfn 24 ep |
| Outline | 4.0 &#x00D7; 4.0 mm |
| Documented pins | 25 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C up to 1 MHz, open-drain active-low interrupt |
| Matrix | Up to 8 rows and 10 columns using 18 GPIOs. 10-event FIFO. |
| Supply voltage | 1.65 to 3.6 V |
| Temperature | &#x2212;40 to 85 &#x00B0;C |





## Engineering drawings


[![Texas Instruments TCA8418RTWR I&#x00B2;C keypad controller and 18-port GPIO expander, WQFN-24 EP A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.45 mm |
| Exposed Pad Width | 2.45 mm |
| Height | 0.8 mm |
| Lead Pitch | 0.5 mm |
| Length | 4.0 mm |
| Maximum Height | 0.8 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TCA8418RTWR` |
| JLCPCB | [`C138713`](https://jlcpcb.com/partdetail/C138713) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ROW7 | bidirectional |
| 2 | ROW6 | bidirectional |
| 3 | ROW5 | bidirectional |
| 4 | ROW4 | bidirectional |
| 5 | ROW3 | bidirectional |
| 6 | ROW2 | bidirectional |
| 7 | ROW1 | bidirectional |
| 8 | ROW0 | bidirectional |
| 9 | COL0 | bidirectional |
| 10 | COL1 | bidirectional |
| 11 | COL2 | bidirectional |
| 12 | COL3 | bidirectional |
| 13 | COL4 | bidirectional |
| 14 | COL5 | bidirectional |
| 15 | COL6 | bidirectional |
| 16 | COL7 | bidirectional |
| 17 | COL8 | bidirectional |
| 18 | COL9 | bidirectional |
| 19 | GND | power_in |
| 20 | ~{RESET} | input |
| 21 | VCC | power_in |
| 22 | SDA | bidirectional |
| 23 | SCL | input |
| 24 | ~{INT} | open_collector |
| 25 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI SCPS215G via LCSC pp. 1, 3, 46, 50&#x2013;52. C138713 front and TI E2E thread 723332 thermal pad connection in queue/301_600/evidence/587/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_keypad_controller_wqfn_24_ep_texas_instruments_tca8418rtwr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `keypad_controller` |
| 5 | `wqfn_24_ep` |
| 14 | `texas_instruments` |
| 15 | `tca8418rtwr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_keypad_controller_wqfn_24_ep_texas_instruments_tca8418rtwr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_keypad_controller_wqfn_24_ep_texas_instruments_tca8418rtwr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_keypad_controller_wqfn_24_ep_texas_instruments_tca8418rtwr)



[Browse this category](../../navigation/electronic/ic/interface/keypad_controller/wqfn_24_ep/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).