# Analog Devices ADXL337BCPZ-RL three-axis &#x00B1;3 g analog accelerometer LFCSP-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/accelerometer/lfcsp_16_ep/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`37LJNG`** or the three words **false future tornado**.






## Drawing and model handoff

- **assembly** — Solder the isolated exposed pad for mechanical integrity. Keep RES open or grounded and NC open. Check paste and reflow against Fig. 25, output filters and sensor axes before assembly.
- **board evidence** — SparkFun ADXL337 breakout U1 LFCSP_LQ-16. 2 ST, 4 Y, 5 X, 6/7 GND, 14/15 3.3V and 16 Z. Reserved pins 1/3 open, 8&#x2013;13 NC. Unconnected EXP maps to 17. All 17 centres match.
- **dimensions** — 3.00 &#x00B1;0.10 square, 1.45 &#x00B1;0.05 high, pitch 0.50. Nominal 0.40 &#x00D7; 0.25 terminations, 1.60 square EP, 0.152 reference lead frame thickness, seating gap 0.02 nominal, all mm.
- **land pattern** — ADXL337 Fig. 26 and SparkFun agree on 0.50 mm pitch, 0.40 &#x00D7; 0.25 mm outer lands and 1.60 square centre. Use the stated maximum land sizes with rectangular ends. The KiCad 1.6 EP master uses longer 0.875 mm lands.
- **marking** — LCSC C662327 shows Y3U in the first row right of the upper-left dot. Use that photographed legend only. Omit the lower numeric line. The datasheet does not decode the top code.
- **model reference** — CP-16-28 Fig. 27 at nominal height, keyed underside and printed index. Fillets and ink placement illustrative.
- **orientation** — Top view with pin 1 at upper left, +X down towards 6/7, +Y right towards 10/11 and +Z out of page.
- **package reference** — CP-16-28, LFCSP_LQ. ADXL337BCPZ-RL chosen from p. 14. SparkFun gives the base name only and does not establish reel size.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_sensor_accelerometer_lfcsp_16_ep_analog_devices_adxl337bcpz_rl` |
| Type | IC |
| Package / style | lfcsp 16 ep |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Bandwidth | Unfiltered X/Y 1600 Hz, Z 550 Hz typical. Output capacitors set bandwidth. |
| Interface | Three analog outputs, ratiometric, 300 mV/g typical at 3 V |
| Range | &#x00B1;3 g minimum per axis |
| Supply | 1.8&#x2013;3.6 V, 300 &#x00B5;A typical at 3 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Analog Devices ADXL337BCPZ-RL three-axis &#x00B1;3 g analog accelerometer LFCSP-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Side | 1.6 mm |
| Height | 1.45 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.0 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ADXL337BCPZ-RL` |
| JLCPCB | [`C662327`](https://jlcpcb.com/partdetail/C662327) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RES | passive |
| 2 | ST | input |
| 3 | RES | passive |
| 4 | YOUT | output |
| 5 | XOUT | output |
| 6 | GND | power_in |
| 7 | GND | power_in |
| 8 | NC | no_connect |
| 9 | NC | no_connect |
| 10 | NC | no_connect |
| 11 | NC | no_connect |
| 12 | NC | no_connect |
| 13 | NC | no_connect |
| 14 | VS | power_in |
| 15 | VS | power_in |
| 16 | ZOUT | output |
| 17 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Analog Devices ADXL337 Rev. 0 pp. 3, 5 and 12&#x2013;14, Figs. 2, 23, 26 and 27. Exact part photograph in queue/301_600/evidence/570/photo.jpg from LCSC C662327.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_accelerometer_lfcsp_16_ep_analog_devices_adxl337bcpz_rl)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `accelerometer` |
| 5 | `lfcsp_16_ep` |
| 14 | `analog_devices` |
| 15 | `adxl337bcpz_rl` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_accelerometer_lfcsp_16_ep_analog_devices_adxl337bcpz_rl.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_accelerometer_lfcsp_16_ep_analog_devices_adxl337bcpz_rl.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_accelerometer_lfcsp_16_ep_analog_devices_adxl337bcpz_rl)



[Browse this category](../../navigation/electronic/ic/sensor/accelerometer/lfcsp_16_ep/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).