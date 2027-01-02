# NXP PCT2075D,118 I2C digital temperature sensor and thermal watchdog SO8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/temperature_digital/soic_8/nxp/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`76NOXS`** or the three words **return castle extend**.






## Drawing and model handoff

- **assembly** — HOLD ASSEMBLY until the board revision and SO8 footprint are confirmed. Decouple VCC locally. Confirm bus and OS pull-ups, address strap states and programmed OS polarity.
- **board evidence** — Adafruit PCT2075 U$2 explicitly PCT2075D SOIC8_150MIL. Pins 1&#x2013;8 SDA, SCL, INT, GND, A2, A1, A0, VCC. Adafruit 4369-10 shows P2075 (DP, TSSOP8), a different package. Verify actual board revision before substitution.
- **dimensions** — Body 4.8&#x2013;5.0 &#x00D7; 3.8&#x2013;4.0 mm. Lead span 5.8&#x2013;6.2 mm. Maximum height 1.75 mm.
- **land pattern** — NXP Fig. 33 reflow pads 1.30 &#x00D7; 0.60 mm on 5.30 mm row centres. Stock KiCad SO-8 pads 1.75 &#x00D7; 0.60 on 5.15. Host 2.20 &#x00D7; 0.60 on 5.20. All have 1.27 mm pitch. Check paste and heel clearance.
- **marking** — Table 1 p. 2 assigns PCT2075 to SO8. LCSC C192517 shows that literal on the first row along the long axis. Omit logo and variable codes.
- **model reference** — KiCad SOIC-8 at nominal plan dimensions and maximum height. Font, bevel and pin-one feature illustrative.
- **orientation** — Pin 1 SDA lower left with the lettering horizontal and bevel facing down. Upper left in the KiCad footprint and after EAGLE R270.
- **package reference** — SO8 SOT96-1. Table 2 specifies PCT2075D,118 reel. JLCPCB https://jlcpcb.com/partdetail/PCT2075D,118/C192517.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | NXP |
| OOMP ID | `electronic_ic_sensor_temperature_digital_soic_8_nxp_pct2075d_118` |
| Type | IC |
| Package / style | soic 8 |
| Outline | 4.9 &#x00D7; 3.9 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Accuracy | &#x00B1;1 &#x00B0;C maximum from &#x2212;25 to +100 &#x00B0;C, &#x00B1;2 &#x00B0;C over the full range |
| Interface | I2C Fast-mode Plus up to 1 MHz |
| Resolution | 11 bits, 0.125 &#x00B0;C |
| Supply | 2.7&#x2013;5.5 V |
| Temperature | &#x2212;55 to +125 &#x00B0;C |





## Engineering drawings


[![NXP PCT2075D,118 I2C digital temperature sensor and thermal watchdog SO8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 1.27 mm |
| Length | 4.9 mm |
| Maximum Height | 1.75 mm |
| Overall Width Across Leads | 6.0 mm |
| Width | 3.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PCT2075D,118` |
| JLCPCB | [`C192517`](https://jlcpcb.com/partdetail/C192517) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SDA | bidirectional |
| 2 | SCL | input |
| 3 | OS | open_collector |
| 4 | GND | power_in |
| 5 | A2 | input |
| 6 | A1 | input |
| 7 | A0 | input |
| 8 | VCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



NXP PCT2075 Rev. 10.1 pp. 1&#x2013;5, 24, 30. LCSC C192517 front photo (photo.jpg) and conflicting Adafruit 4369-10 (reference.jpg) under queue/301_600/evidence/564/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_temperature_digital_soic_8_nxp_pct2075d_118)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `temperature_digital` |
| 5 | `soic_8` |
| 14 | `nxp` |
| 15 | `pct2075d_118` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_temperature_digital_soic_8_nxp_pct2075d_118.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_temperature_digital_soic_8_nxp_pct2075d_118.kicad_mod) |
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
| **So-8 3.9x4.9mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SO-8_3.9x4.9mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_temperature_digital_soic_8_nxp_pct2075d_118)



[Browse this category](../../navigation/electronic/ic/sensor/temperature_digital/soic_8/nxp/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).