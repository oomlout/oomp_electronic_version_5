# Texas Instruments TMAG5273A2QDBVR three-axis Hall sensor, &#x00B1;133 or &#x00B1;266 mT, I2C, SOT-23-6

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/magnetometer_3_axis/sot_23_6/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1M2M3I`** or the three words **citizen saddle staff**.






## Drawing and model handoff

- **assembly** — Ground TEST pin 3. Check axis orientation and clearance to magnetic material. A1 has a different range at the same address.
- **board evidence** — Adafruit TMAG5273 A2 IC2. SCL_3V, ground twice, 3.3 V, INT, SDA_3V. Rotated rows 2.6 apart, 1.2 x 0.55 lands. Reel and population unconfirmed.
- **dimensions** — Body 1.6 x 2.9 mm, 2.8 lead span, height at DBV maximum 1.45 mm.
- **land pattern** — DBV0006A example 1.1 x 0.6 lands at 2.6 row spacing. KiCad 1.325 x 0.6 at 2.275 spacing. Review heel and toe.
- **marking** — TI option table 52A2 only. No production characters.
- **model reference** — KiCad SOT-23-6 with height scaled to 1.45. Hall die location not represented.
- **orientation** — Top view index by SCL. Letter baseline along long body axis is illustrative.
- **package reference** — TI DBV 6-pin SOT-23. Common package reference SN74LVC2G34DBVR pp. 30&#x2013;32 DBV0006A. Check latest TMAG-specific drawing before fabrication.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_sensor_magnetometer_3_axis_sot_23_6_texas_instruments_tmag5273a2qdbvr` |
| Type | IC |
| Package / style | sot 23 6 |
| Outline | 2.8 &#x00D7; 2.9 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Finish | Sn |
| Interface | I2C address 0x35 at power up |
| Moisture | MSL 3 |
| Range | &#x00B1;133 or &#x00B1;266 mT |
| Supply | 1.7&#x2013;3.6 V |
| Temperature | -40 to +125 C |





## Engineering drawings


[![Texas Instruments TMAG5273A2QDBVR three-axis Hall sensor, &#x00B1;133 or &#x00B1;266 mT, I2C, SOT-23-6 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 1.6 mm |
| Height | 1.45 mm |
| Lead Pitch | 0.95 mm |
| Length | 2.8 mm |
| Width | 2.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TMAG5273A2QDBVR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SCL | bidirectional |
| 2 | GND | power_in |
| 3 | TEST | input |
| 4 | VCC | power_in |
| 5 | ~{INT} | bidirectional |
| 6 | SDA | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/TMAG5273)



TI order and marking addendum, 13-Jan-2026 p. 1, reel 3000. Family data reviewed online at https://www.ti.com/document-viewer/TMAG5273/datasheet SLYS045C sections 4, 5.3, 6.3.4. Full sheet including table p. 57 in queue/301_600/evidence/444/family.pdf.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_magnetometer_3_axis_sot_23_6_texas_instruments_tmag5273a2qdbvr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `magnetometer_3_axis` |
| 5 | `sot_23_6` |
| 14 | `texas_instruments` |
| 15 | `tmag5273a2qdbvr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_magnetometer_3_axis_sot_23_6_texas_instruments_tmag5273a2qdbvr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_magnetometer_3_axis_sot_23_6_texas_instruments_tmag5273a2qdbvr.kicad_mod) |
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
| **Sot-23-6** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-23-6.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_magnetometer_3_axis_sot_23_6_texas_instruments_tmag5273a2qdbvr)



[Browse this category](../../navigation/electronic/ic/sensor/magnetometer_3_axis/sot_23_6/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).