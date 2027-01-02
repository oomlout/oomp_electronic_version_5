# STMicroelectronics VL53L7CXV0GC/1 90&#x00B0; multizone time-of-flight sensor optical LGA-16 with liner

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/time_of_flight_multizone/lga_16/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5W9UGY`** or the three words **novel walnut accuse**.






## Drawing and model handoff

- **assembly** — Ground B4 with thermal vias to a plane per AN5853. Verify 47 k&#x03A9; pull-ups on C2, INT and LPn, pull-down on A1 and bus pull-ups. Leave C5 open. Remove liner and check optical clearance, laser safety and L7 firmware.
- **board evidence** — Adafruit VL53L7CX Rev B X1 has value VL53L7CX but VL53L5C library name. A1 reset, A3 INT, A5 LPn, C2 RSVD, C3 SDA, C4 SCL. A4, B1, B7 at 3.3 V, A2/A6/A7/B4/C1/C6/C7 grounded and C5 open per Table 3. Host uses 2.20 mm row separation, B1/B7 at &#x00B1;2.70 and narrower B4 at 2.30 &#x00D7; 1.20. Confirm overlap, pull resistors and thermal performance.
- **dimensions** — Fig. 21 body 6.400 &#x00B1;0.030 &#x00D7; 3.030 &#x00B1;0.060 &#x00D7; 1.600 &#x00B1;0.050 mm. Fig. 22 substrate 6.2 &#x00D7; 2.83. Optical centres 4.0 mm apart. Check Fig. 24 exclusion zones.
- **land pattern** — Top-side land template with nominal 0.50 squares, outer row separation 2.10 mm and B pins at &#x00B1;2.65. B4 copper 3.70 &#x00D7; 1.20, larger than module 2.316 &#x00D7; 1.20, following the proportions in AN5853 Fig. 3. Thermal via design and paste pattern require board review.
- **marking** — Figs. 21 and 26 show the fixed L7 anti-mixing mark. Omit the 2D code, unspecified underside silicon ID and tracking codes. Photo shows the temporary liner.
- **model reference** — Uncovered module. Same substrate and terminal pattern as rank 113. Distinct L7 cap, height and legend. Window contours, inserts, finish and type are illustrative.
- **orientation** — Top view A1 lower right at the small round mark. L7 lower left. The square at C7 upper left is a code location.
- **package reference** — Optical LGA16 plus grounded B4 thermal pad. Table 26 specifies the V0GC/1 reel with liner, confirmed by C5270520. V9GC/1 is supplied without a liner. Board value alone does not indicate packing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_sensor_time_of_flight_multizone_lga_16_stmicroelectronics_vl53l7cxv0gc_1` |
| Type | IC |
| Package / style | lga 16 |
| Outline | 6.4 &#x00D7; 3.03 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I2C, active high interface reset |
| Optics | 940 nm emitter, 90&#x00B0; diagonal field of view, 4 &#x00D7; 4 or 8 &#x00D7; 8 zones |
| Range | Up to 350 cm depending on target, ambient and mode |
| Supply | AVDD 2.8 or 3.3 V, IOVDD 1.8, 2.8 or 3.3 V |





## Engineering drawings


[![STMicroelectronics VL53L7CXV0GC/1 90&#x00B0; multizone time-of-flight sensor optical LGA-16 with liner A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.6 mm |
| Lead Pitch | 0.75 mm |
| Length | 6.4 mm |
| Width | 3.03 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `VL53L7CXV0GC/1` |
| JLCPCB | [`C5270520`](https://jlcpcb.com/partdetail/C5270520) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A1 | I2C_RST | input |
| A2 | RSVD4 | power_in |
| A3 | INT | bidirectional |
| A4 | IOVDD | power_in |
| A5 | LPn | input |
| A6 | RSVD1 | power_in |
| A7 | RSVD2 | power_in |
| B1 | AVDD | power_in |
| B4 | THERMALPAD | power_in |
| B7 | AVDD | power_in |
| C1 | GND | power_in |
| C2 | RSVD6 | bidirectional |
| C3 | SDA | bidirectional |
| C4 | SCL | input |
| C5 | RSVD5 | no_connect |
| C6 | RSVD3 | power_in |
| C7 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ST DS13865 Rev 8 pp. 1, 6&#x2013;8, 27&#x2013;29, 31, 35. ST AN5853 Rev 3 p. 4 and LCSC C5270520 photo in queue/301_600/evidence/569/. Board land source is the Adafruit Rev B X1 guide entry.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_time_of_flight_multizone_lga_16_stmicroelectronics_vl53l7cxv0gc_1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `time_of_flight_multizone` |
| 5 | `lga_16` |
| 14 | `stmicroelectronics` |
| 15 | `vl53l7cxv0gc_1` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_time_of_flight_multizone_lga_16_stmicroelectronics_vl53l7cxv0gc_1.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_time_of_flight_multizone_lga_16_stmicroelectronics_vl53l7cxv0gc_1.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_time_of_flight_multizone_lga_16_stmicroelectronics_vl53l7cxv0gc_1)



[Browse this category](../../navigation/electronic/ic/sensor/time_of_flight_multizone/lga_16/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).