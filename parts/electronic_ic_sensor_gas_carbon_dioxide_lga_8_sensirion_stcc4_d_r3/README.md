# Sensirion STCC4-D-R3 I&#x00B2;C CO&#x2082; sensor, metal-cap LGA-8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/gas_carbon_dioxide/lga_8/sensirion/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`68QAAK`** or the three words **paper trigger napkin**.






## Drawing and model handoff

- **assembly** — Keep membrane dry, intact and unobstructed. Use final IR or convection reflow, no vapour phase or subsequent board wash. Verify ADDR, power-up, ripple and compensation sensor wiring. Unused SHT4x bus pads must float.
- **board evidence** — Adafruit X1 drives SHT41 X2 via pins 2 and 8. SparkFun U2 drives SHT40 U3 on matching nets, verified on PCB with schematic audit unchecked. Both power 6 and 7 at 3.3 V. SparkFun matches recommended centres. Adafruit uses 0.80 lands shifted 0.025 outwards.
- **dimensions** — 3 &#x00D7; 4 &#x00D7; 1.17 nominal. Substrate 0.23 and cap 0.85 reference. 1.6 square membrane centred 0.50 toward pins 3&#x2013;5. Bottom terminals 0.65 square.
- **land pattern** — Fig.4 NSMD 0.85 square lands, 2.05 row separation and 3.05 for 4/8. Pin 1 upper-left corner clipped 0.26 at 45&#x00B0;. Tune mask for process.
- **marking** — Use filled circle followed by STCC4 from Fig.5. Exclude batch line. Sensirion oblique illustration shows membrane but does not resolve laser text.
- **model reference** — Display model per Fig.3. Approximate rolled rim, membrane thickness, base colours and laser contrast. Preserve 1.17 nominal height.
- **orientation** — SCL at upper left by dot, SDA_C and ADDR below, VSS bottom centre. SCL_C at top centre. Keep sensing surface exposed.
- **package reference** — Metal cap LGA with protected opening. Fig.3 package and Fig.4 lands p.15.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Sensirion |
| OOMP ID | `electronic_ic_sensor_gas_carbon_dioxide_lga_8_sensirion_stcc4_d_r3` |
| Type | IC |
| Package / style | lga 8 |
| Outline | 3.0 &#x00D7; 4.0 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Accuracy | &#x00B1;(100 ppm + 10% of reading) from 400 to 5000 ppm in continuous mode with SHT4x compensation under Table 1 conditions |
| Continuous current typ ua | 950 |
| I2c address | 0x64 ADDR low, 0x65 ADDR high |
| Logic | VDDIO 1.8 V to VDD applied at power-up |
| Output range ppm | 380&#x2013;32000 |
| Peak current max ma | 4.2 |
| Supply max v | 5.5 |
| Supply min v | 2.7 |





## Engineering drawings


[![Sensirion STCC4-D-R3 I&#x00B2;C CO&#x2082; sensor, metal-cap LGA-8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.17 mm |
| Lead Pitch | 1.15 mm |
| Length | 3.0 mm |
| Maximum Height | 1.32 mm |
| Membrane Length | 1.6 mm |
| Membrane Width | 1.6 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `STCC4-D-R3` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SCL | input |
| 2 | SDA_C | bidirectional |
| 3 | ADDR | input |
| 4 | VSS | power_in |
| 5 | SDA | bidirectional |
| 6 | VDDIO | power_in |
| 7 | VDD | power_in |
| 8 | SCL_C | output |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://sensirion.com/products/catalog/STCC4)



Sensirion STCC4 D1 June 2025 pp.3&#x2013;5 and 15&#x2013;17. Table 12 lists 3.000.976, 1500-piece reel. Current manufacturer PDF replaces legacy board URL.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_gas_carbon_dioxide_lga_8_sensirion_stcc4_d_r3)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `gas_carbon_dioxide` |
| 5 | `lga_8` |
| 14 | `sensirion` |
| 15 | `stcc4_d_r3` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_gas_carbon_dioxide_lga_8_sensirion_stcc4_d_r3.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_gas_carbon_dioxide_lga_8_sensirion_stcc4_d_r3.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_gas_carbon_dioxide_lga_8_sensirion_stcc4_d_r3)



[Browse this category](../../navigation/electronic/ic/sensor/gas_carbon_dioxide/lga_8/sensirion/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).