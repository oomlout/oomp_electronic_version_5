# Knowles SPH0645LM4H-B bottom-port I2S MEMS microphone, LGA-6

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/sensor/microphone/digital_i2s_bottom_port/lga_6/knowles/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2PD9WS`** or the three words **earn merry blood**.






## Drawing and model handoff

- **assembly** — Keep underside sound path free. Check stencil segments, select strap and local 0.1 uF decoupling. Avoid washing and direct vacuum on port.
- **board evidence** — Adafruit 3421 IC1 six signal positions match I2S despite SPK0415 filename. WS/SELECT/GND/BCLK/VDD/DATA on 1&#x2013;6, data via N$1. Verify host rail, I2S timing and port clearance.
- **dimensions** — 3.50 &#x00D7; 2.65 &#x00D7; 0.98 mm all &#x00B1;0.10. Local X along 2.65 mm. Port &#x00D8;0.325 &#x00B1;0.05 below centre at y = -0.71 in model coordinates.
- **land pattern** — Example p. 9 mirrored to PCB. KiCad 0.60 &#x00D7; 0.522, 0.822 row spacing, 0.50 NPTH inside GND ring. Board 0.60 &#x00D7; 0.525, 0.85 spacing, 1.025 plated GND drill in 1.625 land. Confirm acoustic seal and paste before assembly.
- **marking** — Rev B p. 10 production S only, confirmed by Adafruit 3421 photo. Suppress eight job digits. Exclude sample letters E and P.
- **model reference** — KiCad sensor STEP verifies external bounds and index. Drawing model adds five bottom lands, ground annulus and metallic finish. Plating thickness, cap detail, index diameter and print location approximate.
- **orientation** — Lid up, WS pin 1 upper left by dot, DATA centre top, VDD upper right. Read marking with dot at lower left. Mirror once on Adafruit back copper.
- **package reference** — Rev B six-pad bottom port. Suffix 8 for 5900 per reel. Exclude five-pad PDM microphones and SPK0415 in filename.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Knowles |
| OOMP ID | `electronic_sensor_microphone_digital_i2s_bottom_port_lga_6_knowles_sph0645lm4h_b` |
| Type | Sensor |
| Package / style | microphone |
| Outline | 2.65 &#x00D7; 3.5 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | 2.048&#x2013;4.096 MHz |
| Interface | I2S |
| Sensitivity | -26 dBFS typical at 94 dB SPL, 1 kHz |
| Supply | 1.62&#x2013;3.6 V |
| Temperature | 0 to +45 &#x00B0;C guaranteed, functional -40 to +100 &#x00B0;C |





## Engineering drawings


[![Knowles SPH0645LM4H-B bottom-port I2S MEMS microphone, LGA-6 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.98 mm |
| Length | 2.65 mm |
| Port Diameter | 0.325 mm |
| Port Offset | 0.71 mm |
| Width | 3.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SPH0645LM4H-B` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | WS | passive |
| 2 | SELECT | passive |
| 3 | GND | passive |
| 4 | BCLK | passive |
| 5 | VDD | passive |
| 6 | DATA | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.adafruit.com/product/3421)



Knowles SPH0645LM4H-B Rev B pp. 2, 8&#x2013;11 via Adafruit 3421. Board photo https://cdn-shop.adafruit.com/970x728/3421-06.jpg saved at queue/301_600/evidence/509/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_sensor_microphone_digital_i2s_bottom_port_lga_6_knowles_sph0645lm4h_b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `sensor` |
| 3 | `microphone` |
| 4 | `digital_i2s_bottom_port` |
| 5 | `lga_6` |
| 14 | `knowles` |
| 15 | `sph0645lm4h_b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_sensor_microphone_digital_i2s_bottom_port_lga_6_knowles_sph0645lm4h_b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_sensor_microphone_digital_i2s_bottom_port_lga_6_knowles_sph0645lm4h_b.kicad_mod) |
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
| **Knowles sph0645lm4h-6 3.5x2.65mm** | — | [STEP](data/kicad_models/Sensor_Audio.3dshapes/Knowles_SPH0645LM4H-6_3.5x2.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_sensor_microphone_digital_i2s_bottom_port_lga_6_knowles_sph0645lm4h_b)



[Browse this category](../../navigation/electronic/sensor/microphone/digital_i2s_bottom_port/lga_6/knowles/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).