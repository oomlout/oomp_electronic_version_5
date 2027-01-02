# Texas Instruments TCA9534DWR 8-bit I&#x00B2;C GPIO expander, wide SOIC-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/i2c_gpio_expander_8_bit/soic_16/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4LDXMD`** or the three words **interest unusual roast**.






## Drawing and model handoff

- **assembly** — Check straps, pull-ups, total GPIO current and toe wetting on short lands. Confirm reel and non-A address range.
- **board evidence** — SparkFun Qwiic GPIO IC-14889 U3. ADR0/1/2 on 1&#x2013;3, P0&#x2013;P7 to J5/J8/J1/J6. 13 INT to R6, 14/15 SCL/SDA, 16 to 3.3 V.
- **dimensions** — Body 10.3 &#x00B1;0.2 &#x00D7; 7.5 &#x00B1;0.1. Span 9.97&#x2013;10.63. Height 2.65 max. End pitch span 8.89.
- **land pattern** — 1.27 pitch, row spacing 9.3 throughout. TI 2.00 &#x00D7; 0.60, KiCad 2.05 &#x00D7; 0.60, SparkFun 1.397 &#x00D7; 0.648.
- **marking** — TI p. 31 TCA9534 visible across centre, pin 1 lower left on C2870609. Omit lot, logo and G4.
- **model reference** — KiCad SOIC-16W scaled vertically from 2.75 to 2.65. Pin dimple approximate.
- **orientation** — 1 A0 upper left, 8 ground lower left, 16 VCC upper right (VDD on KiCad symbol).
- **package reference** — TI DW0016A, NiPdAu. Wide body 16 leads.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_interface_i2c_gpio_expander_8_bit_soic_16_texas_instruments_tca9534dwr` |
| Type | IC |
| Package / style | soic 16 |
| Outline | 10.10&#x2013;10.50 &#x00D7; 9.97&#x2013;10.63 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Gpio | 8 push-pull ports default to inputs, active low open-drain interrupt |
| Interface | I&#x00B2;C or SMBus up to 400 kHz, addresses 0x20&#x2013;0x27 |
| Supply voltage | 1.65 to 5.5 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Texas Instruments TCA9534DWR 8-bit I&#x00B2;C GPIO expander, wide SOIC-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.65 mm |
| Lead Pitch | 1.27 mm |
| Length | 10.3 mm |
| Maximum Height | 2.65 mm |
| Overall Width Across Leads | 10.3 mm |
| Width | 7.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TCA9534DWR` |
| JLCPCB | [`C2870609`](https://jlcpcb.com/partdetail/C2870609) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | A0 | input |
| 2 | A1 | input |
| 3 | A2 | input |
| 4 | P0 | bidirectional |
| 5 | P1 | bidirectional |
| 6 | P2 | bidirectional |
| 7 | P3 | bidirectional |
| 8 | GND | power_in |
| 9 | P4 | bidirectional |
| 10 | P5 | bidirectional |
| 11 | P6 | bidirectional |
| 12 | P7 | bidirectional |
| 13 | ~{INT} | open_collector |
| 14 | SCL | input |
| 15 | SDA | bidirectional |
| 16 | VCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI SCPS197D pp. 1, 4&#x2013;5, 31, 36&#x2013;37 and LCSC C2870609. R 2000-piece reel selected as a candidate.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_i2c_gpio_expander_8_bit_soic_16_texas_instruments_tca9534dwr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `i2c_gpio_expander_8_bit` |
| 5 | `soic_16` |
| 14 | `texas_instruments` |
| 15 | `tca9534dwr` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout and scale reference** | <img src="data/display_render/pinout_preview.webp" alt="Pinout and scale reference" width="160"> | [BLEND](data/display_render/pinout.blend) · [PNG](data/display_render/pinout.png) · [Preview](data/display_render/pinout_preview.webp) |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_i2c_gpio_expander_8_bit_soic_16_texas_instruments_tca9534dwr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_i2c_gpio_expander_8_bit_soic_16_texas_instruments_tca9534dwr.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Pinout sources and scene settings** | — | [JSON](data/display_render/pinout_manifest.json) |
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
| **Soic-16w 7.5x10.3mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-16W_7.5x10.3mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_i2c_gpio_expander_8_bit_soic_16_texas_instruments_tca9534dwr)



[Browse this category](../../navigation/electronic/ic/interface/i2c_gpio_expander_8_bit/soic_16/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).