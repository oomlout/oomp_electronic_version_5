# Texas Instruments TCA4307DGKR hot-swappable I&#x00B2;C and SMBus buffer with stuck bus recovery, VSSOP-8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/i2c_bus_buffer/vssop_8/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6Z2S8J`** or the three words **razor walnut baby**.






## Drawing and model handoff

- **assembly** — Check toe coverage, pullups on both bus segments and READY, EN high for normal operation, local decoupling and bus voltage compatibility.
- **board evidence** — Adafruit TCA4307 IC1 TSSOP8. EN, SCL_OUT, SCL_IN, GND, READY, SDA_IN, SDA_OUT, VCC match pins 1&#x2013;8. Existing 1.20 &#x00D7; 0.3048 pads on 4.40 centres narrower and shorter than TI example.
- **dimensions** — TI p. 22. 2.9&#x2013;3.1 square, 4.75&#x2013;5.05 span, height 1.10 max, pitch 0.65. No centre pad.
- **land pattern** — TI p. 23 example lands 1.40 &#x00D7; 0.45 on 4.40 row centres. KiCad 1.625 &#x00D7; 0.50 on 4.225 centres. Verify solder mask and stencil.
- **marking** — TI addendum PDF p. 19 confirms 4307. C880333 lower row with pin-one dot at lower left as read. Omit the TI and trace row.
- **model reference** — KiCad VSSOP-8 4.90 &#x00D7; 3.00, measured 1.35 height reduced to TI maximum 1.10 for display. Pin width 0.32 and foot 0.544 within p. 22 limits.
- **orientation** — EN pin 1 upper left in Fig. 4-1. SCLIN and SDAIN are the backplane side. SCLOUT and SDAOUT are the card side.
- **package reference** — TI TCA4307DGKR, DGK0008A VSSOP-8 large reel. Adafruit footprint named TSSOP8. Lead centres identify DGK over the unrelated DRG SON option. Packing unconfirmed on board.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_interface_i2c_bus_buffer_vssop_8_texas_instruments_tca4307dgkr` |
| Type | IC |
| Package / style | vssop 8 |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | Bidirectional I&#x00B2;C and SMBus hot swap with stuck bus recovery |
| Ready | Open drain, 10 k&#x03A9; pull-up to VCC |
| Supply voltage | 2.3 to 5.5 V |
| Temperature | &#x2212;40 to 125 &#x00B0;C |





## Engineering drawings


[![Texas Instruments TCA4307DGKR hot-swappable I&#x00B2;C and SMBus buffer with stuck bus recovery, VSSOP-8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.1 mm |
| Lead Pitch | 0.65 mm |
| Length | 3.0 mm |
| Maximum Height | 1.1 mm |
| Overall Width Across Leads | 4.9 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TCA4307DGKR` |
| JLCPCB | [`C880333`](https://jlcpcb.com/partdetail/C880333) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | EN | input |
| 2 | SCLOUT | bidirectional |
| 3 | SCLIN | bidirectional |
| 4 | GND | power_in |
| 5 | READY | open_collector |
| 6 | SDAIN | bidirectional |
| 7 | SDAOUT | bidirectional |
| 8 | VCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI SCPS270B pp. 1, 3, 19, 22&#x2013;24 and LCSC C880333 front photo in queue/301_600/evidence/586/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_i2c_bus_buffer_vssop_8_texas_instruments_tca4307dgkr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `i2c_bus_buffer` |
| 5 | `vssop_8` |
| 14 | `texas_instruments` |
| 15 | `tca4307dgkr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_i2c_bus_buffer_vssop_8_texas_instruments_tca4307dgkr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_i2c_bus_buffer_vssop_8_texas_instruments_tca4307dgkr.kicad_mod) |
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
| **Vssop-8 3x3mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/VSSOP-8_3x3mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_i2c_bus_buffer_vssop_8_texas_instruments_tca4307dgkr)



[Browse this category](../../navigation/electronic/ic/interface/i2c_bus_buffer/vssop_8/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).