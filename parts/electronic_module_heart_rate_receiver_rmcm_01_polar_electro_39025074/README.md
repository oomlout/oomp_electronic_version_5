# Polar Electro 39025074 RMCM-01 5.5 kHz heart-rate receiver module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/heart_rate_receiver/rmcm_01/polar_electro/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6QAATJ`** or the three words **property topple hood**.






## Drawing and model handoff

- **assembly** — Verify oscillator and reset pull-down. Select VCC on OSC_ON for crystal, ground for external clock. Keep coil clear of switching noise and metal. Check pairing with the intended belt, conductor clearances and p. 8 reflow profile. Confirm orientation by contact gap before fitting.
- **board evidence** — SparkFun Polar Heart Rate Monitor Interface U1 RMCM01. VCC 1, OSC_ON 2, WIDB_DET 8 on 3.3V. F32KIN 3 and OSC 4 on N$54 and N$53, HR 5 N$7, FPLS 6 open, RESET 7 N$8, LX2 9 and LX1 10 open, GND 11. Exact agreement with the p. 7 crystal arrangement and asymmetric footprint.
- **dimensions** — Polar p. 5 module envelope 17.8 &#x00D7; 15.3 &#x00D7; 5.2 mm. Land diagram p. 7 17.78 &#x00D7; 15.24 nominal footprint, 2.54 mm pitch, one omitted contact.
- **land pattern** — Polar p. 7 and SparkFun. Eleven 1.778 &#x00D7; 2.032 mm SMD lands on 15.24 mm row centres. No land at x &#x2212;3.81 mm on the lower row. Fabrication dot identifies VCC 1 rather than reproducing the Polar ground indicator.
- **marking** — Page 1 photo shows RMCM01 in a recessed field and the Polar wordmark. Use fixed model text only. The photo has six contacts at the bottom and is rotated 180&#x00B0; from the p. 7 footprint.
- **model reference** — Polar p. 1 photo and p. 5 outer dimensions. Recess, rim, castellation detail, end chamfer and physical text are visual approximations. Display in the photographed orientation with VCC at lower right.
- **orientation** — Top view land diagram p. 7. Rotate the p. 5 connection diagram clockwise 90 degrees. Use SparkFun numbering with VCC 1 at upper left, FPLS 6 at upper right, reset 7 at lower right, GND 11 lower left. Printed circle on p. 7 is beside GND. Verify by the gap adjacent to GND.
- **package reference** — Polar Electro OEM Division RMCM-01 Receiver Component. PDF p. 1 product code 39025074 and photo, pp. 2&#x2013;4 signal and positioning, pp. 5&#x2013;7 electrical, oscillator and land pattern, p. 8 reflow.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Polar Electro |
| OOMP ID | `electronic_module_heart_rate_receiver_rmcm_01_polar_electro_39025074` |
| Type | Module |
| Package / style | heart rate receiver |
| Outline | 17.8 &#x00D7; 15.3 mm |
| Documented pins | 11 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Frequency | 5.5 kHz receiver. 32.768 kHz crystal or DC-blocked external clock. |
| Interface | HR positive pulse 1 ms, FPLS positive pulse 6 ms nominal. Active-low reset. WIDB_DET to VCC. |
| Operating current | 60 &#x00B5;A maximum at 3.0 V |
| Operating temperature | 0 to +60 &#x00B0;C |
| Supply voltage | 2.5&#x2013;3.4 V, 3.0 V typical |





## Engineering drawings


[![Polar Electro 39025074 RMCM-01 5.5 kHz heart-rate receiver module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 5.2 mm |
| Lead Pitch | 2.54 mm |
| Length | 17.8 mm |
| Row Spacing | 15.24 mm |
| Width | 15.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `39025074` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VCC | power_in |
| 2 | OSC_ON | bidirectional |
| 3 | F32KIN | input |
| 4 | OSC | passive |
| 5 | HR | output |
| 6 | FPLS | output |
| 7 | nRESET | input |
| 8 | WIDB_DET | input |
| 9 | LX2 | passive |
| 10 | LX1 | passive |
| 11 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://cdn.sparkfun.com/assets/0/b/9/1/8/RMCM01.pdf)



Polar Electro OEM Division RMCM-01 Receiver Component. PDF p. 1 product code 39025074 and photo, pp. 2&#x2013;4 signal and positioning, pp. 5&#x2013;7 electrical, oscillator and land pattern, p. 8 reflow.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_heart_rate_receiver_rmcm_01_polar_electro_39025074)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `heart_rate_receiver` |
| 4 | `rmcm_01` |
| 14 | `polar_electro` |
| 15 | `39025074` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_heart_rate_receiver_rmcm_01_polar_electro_39025074.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_heart_rate_receiver_rmcm_01_polar_electro_39025074.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_heart_rate_receiver_rmcm_01_polar_electro_39025074)



[Browse this category](../../navigation/electronic/module/heart_rate_receiver/rmcm_01/polar_electro/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).