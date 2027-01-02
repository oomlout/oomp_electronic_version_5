# Analog Devices MAX31850KATB+ type K 1-Wire thermocouple converter TDFN-10

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/thermocouple_converter_type_k/tdfn_10/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8RBG8W`** or the three words **there still curve**.






## Drawing and model handoff

- **assembly** — Leave 10 open. EP11 ground or unconnected. Never ground T&#x2212;. Keep junction area isothermal and check stencil and pull-up.
- **board evidence** — Adafruit 1727 U1 pins 1&#x2013;9 GND, T&#x2212;, T+, 3.3V, DATA, A0&#x2013;A3. Pin 10 open, THERMAL to GND consistent with p. 8. Photo confirms K.
- **dimensions** — 3 &#x00D7; 4 &#x00B1;0.1, 0.75 &#x00B1;0.05 height, 2.60 &#x00D7; 2.30 &#x00B1;0.10 EP, 0.50 pitch per 21-0268.
- **land pattern** — 90-0247 C rotated into top view. 0.30 &#x00D7; 0.79 at 3.84 centres with 2.60 &#x00D7; 2.30 EP. Four proposed 64% total paste windows. Adafruit 0.25 &#x00D7; 0.90 on 4.04 centres with 2.50 &#x00D7; 2.25 EP.
- **marking** — Adafruit 1727-06 shows 1850K and lower left plus. Omit variable second line. Order table on p. 24. Lettering and position approximate.
- **model reference** — Maxim TDFN-EP per 21-0268 B. Nominal pads and chamfer. Sidewall finish illustrative.
- **orientation** — Top view 1 lower left with plus upright. Pin 1 underside chamfer mirrored on bottom view. Photo rotated 180 degrees for reading.
- **package reference** — T1034N+1 lead-free K variant selected. Reel option electrically equivalent. Confirm packing before purchase.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_sensor_thermocouple_converter_type_k_tdfn_10_analog_devices_max31850katb_plus` |
| Type | IC |
| Package / style | tdfn 10 |
| Outline | 3.0 &#x00D7; 4.0 mm |
| Documented pins | 11 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | 1-Wire open drain, optional parasite power |
| Supply | 3.0&#x2013;3.6 V |
| Temperature | &#x2212;40 to +125 &#x00B0;C ambient |
| Thermocouple | K, &#x2212;270 to +1372 &#x00B0;C measured range, see p. 3 for limits |





## Engineering drawings


[![Analog Devices MAX31850KATB+ type K 1-Wire thermocouple converter TDFN-10 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.3 mm |
| Exposed Pad Width | 2.6 mm |
| Height | 0.75 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.0 mm |
| Maximum Height | 0.8 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MAX31850KATB+` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | T- | input |
| 3 | T+ | input |
| 4 | VDD | power_in |
| 5 | DQ | bidirectional |
| 6 | AD0 | input |
| 7 | AD1 | input |
| 8 | AD2 | input |
| 9 | AD3 | input |
| 10 | DNC | no_connect |
| 11 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.analog.com/en/products/MAX31850.html)



Maxim MAX31850/MAX31851 pp. 3, 8, 24. Maxim 21-0268 B via xDevs package.pdf, 90-0247 C footprint.pdf and Adafruit 1727-06 photo.jpg in queue/301_600/evidence/559/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_thermocouple_converter_type_k_tdfn_10_analog_devices_max31850katb_plus)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `thermocouple_converter_type_k` |
| 5 | `tdfn_10` |
| 14 | `analog_devices` |
| 15 | `max31850katb_plus` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_thermocouple_converter_type_k_tdfn_10_analog_devices_max31850katb_plus.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_thermocouple_converter_type_k_tdfn_10_analog_devices_max31850katb_plus.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_thermocouple_converter_type_k_tdfn_10_analog_devices_max31850katb_plus)



[Browse this category](../../navigation/electronic/ic/sensor/thermocouple_converter_type_k/tdfn_10/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).