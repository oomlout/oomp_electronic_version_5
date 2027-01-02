# TE HTU21DF I&#x00B2;C humidity and temperature sensor with PTFE membrane, HPP845E131R1

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/dfn_6/te_connectivity/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8EY9JE`** or the three words **stumble guilt shallow**.






## Drawing and model handoff

- **assembly** — Do not wash after soldering. Leave NC pins isolated, centre pad grounded or open, bypass VDD with 100 nF. Verify orientation by DATA, not legacy numbering.
- **board evidence** — Rank 58. Adafruit HTU21D-F and HTU21DF use pad numbers 4/5/6/1/2/3 for manufacturer 1/2/3/4/5/6, with 1.6 &#x00D7; 2.5 mm floating PAD. SparkFun HTU21D has named pads and a tiny grounded centre pad. Those two do not establish a membrane and remain unassigned.
- **dimensions** — Body 3 &#x00D7; 3 &#x00D7; 0.90 mm, membrane 2.50 &#x00D7; 1.90 &#x00D7; 0.23 mm. Overall 1.13 mm. EP 2.4 &#x00D7; 1.5 mm.
- **land pattern** — KiCad 0.8 &#x00D7; 0.4 mm lands at 1 mm pitch, 2.9 mm row spacing, 1.5 &#x00D7; 2.4 mm centre. Compare TE p. 6 for mask and paste.
- **marking** — HTU21 on line 1, D for the digital 20&#x2013;80 %RH accuracy option on line 2 per pp. 18&#x2013;19. Omit the manufacturing year and tracking digits. Second line centred for display.
- **model reference** — Ni/Pd/Au-plated leads and white PTFE overmould detail per pp. 17&#x2013;19. With filter on right, pin 1 lower left. Corner relief and texture illustrative.
- **orientation** — With text upright and filter above text, pin 1 DATA is lower right. Page 8 underside is mirrored. Turn 180&#x00B0; to align with KiCad pin 1 upper left. Display illustration turns clockwise 90&#x00B0; from text upright.
- **package reference** — HTU21DF six-lead DFN, PTFE membrane, R1 reel of 1500. The unfiltered HTU21D uses a different order code.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | TE Connectivity |
| OOMP ID | `electronic_ic_sensor_humidity_temperature_dfn_6_te_connectivity_hpp845e131r1` |
| Type | IC |
| Package / style | dfn 6 |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 7 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Humidity | 0&#x2013;100 %RH, &#x00B1;2 %RH typical at 25 &#x00B0;C from 20 to 80 %RH |
| Interface | I&#x00B2;C |
| Measuring current | 450 &#x00B5;A typical at 3 V and 25 &#x00B0;C |
| Supply | 1.5&#x2013;3.6 V, 3 V recommended |





## Engineering drawings


[![TE HTU21DF I&#x00B2;C humidity and temperature sensor with PTFE membrane, HPP845E131R1 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 0.9 mm |
| Height | 1.13 mm |
| Lead Pitch | 1.0 mm |
| Length | 3.0 mm |
| Membrane Height | 0.23 mm |
| Pad Length | 2.4 mm |
| Pad Width | 1.5 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `HPP845E131R1` |
| JLCPCB | [`C3664375`](https://jlcpcb.com/partdetail/C3664375) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | DATA | bidirectional |
| 2 | GND | power_in |
| 3 | NC | no_connect |
| 4 | NC | no_connect |
| 5 | VDD | power_in |
| 6 | SCK | input |
| 7 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TE Connectivity HTU21D(F) May 2017. Electrical p. 3, lands p. 6, interface p. 8, membrane outline pp. 17&#x2013;18, marking pp. 18&#x2013;19, filtered HPP845E131R1 p. 21.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_humidity_temperature_dfn_6_te_connectivity_hpp845e131r1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `humidity_temperature` |
| 5 | `dfn_6` |
| 14 | `te_connectivity` |
| 15 | `hpp845e131r1` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_humidity_temperature_dfn_6_te_connectivity_hpp845e131r1.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_humidity_temperature_dfn_6_te_connectivity_hpp845e131r1.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_humidity_temperature_dfn_6_te_connectivity_hpp845e131r1)



[Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/dfn_6/te_connectivity/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).