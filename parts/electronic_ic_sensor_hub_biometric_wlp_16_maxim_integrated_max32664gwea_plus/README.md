# Maxim MAX32664A biometric sensor hub for MAX30101, WLP16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/hub_biometric/wlp_16/maxim_integrated/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4QBMDP`** or the three words **junk apple gadget**.






## Drawing and model handoff

- **assembly** — Verify firmware A, reset conditioning, optional accelerometer, boot MFIO and I2C pull-up rails. VCORE bypass only. Leave C1 D3 D4 disconnected. Check 4 mil stencil and fanout with assembler.
- **board evidence** — SparkFun U2 source 1&#x2013;16 map to A1 A2 A3 A4 B4 C4 D4 D3 D2 D1 C1 B1 B2 B3 C3 C2. Every centre matches after (+0.007,-0.007). U1 MAX30101, Y1 32.768 kHz, 1.8 V, two 1 uF capacitors. C1 D3 D4 correctly open. C3 accelerometer input unused.
- **dimensions** — 21-100241 Rev A. E 1.572, D 1.554 &#x00B1;0.025, height 0.64 &#x00B1;0.05. Original 1.544 text incorrect. Nominal bumps 0.22 diameter, height 0.18.
- **land pattern** — AN1891 tables 1&#x2013;2, NSMD 0.20 diameter at 0.35 pitch, 0.20 stencil. Check 0.035 radial mask clearance with fabricator.
- **marking** — Plus locator shown on p. 12 and 21-100241. AAAA on outline is an orientation example only. Actual legend unresolved. Show locator only.
- **model reference** — 21-100241 Rev A. Truncated solder bumps. Black finish option and locator size illustrative.
- **orientation** — Top view plus at upper left A1, A4 upper right. Rows A to D down.
- **package reference** — W161K1+1 WLP 16. Exclude versions B/C/D and TQFN. Source does not distinguish tape packing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Maxim Integrated |
| OOMP ID | `electronic_ic_sensor_hub_biometric_wlp_16_maxim_integrated_max32664gwea_plus` |
| Type | IC |
| Package / style | wlp 16 |
| Outline | 1.572 &#x00D7; 1.554 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | 32.768 kHz crystal |
| Interface | I2C host and sensor links, version A for MAX30101 |
| Supply | 1.71 to 3.63 V, 1.8 V nominal |
| Temperature | -40 to +105 C |





## Engineering drawings


[![Maxim MAX32664A biometric sensor hub for MAX30101, WLP16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Ball Diameter | 0.22 mm |
| Ball Height | 0.18 mm |
| Height | 0.64 mm |
| Length | 1.572 mm |
| Pitch | 0.35 mm |
| Width | 1.554 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MAX32664GWEA+` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A1 | 32KOUT | output |
| A2 | 32KIN | input |
| A3 | VDD | power_in |
| A4 | VCORE | power_out |
| B1 | RSTN | input |
| B2 | VSS | power_in |
| B3 | SENSOR_SDA | bidirectional |
| B4 | SENSOR_SCL | output |
| C1 | DNC | no_connect |
| C2 | MFIO | bidirectional |
| C3 | ACCEL_INT | input |
| C4 | HR_INT | input |
| D1 | SLAVE_SCL | input |
| D2 | SLAVE_SDA | bidirectional |
| D3 | DNC | no_connect |
| D4 | DNC | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/analog-devices-inc-maxim-integrated/MAX32664GWEA/9115326)



Analog Devices MAX32664 pp. 7, 12&#x2013;13 and 31. Version A. Maxim outline 21-100241 Rev A and AN1891 tables 1&#x2013;2 saved in queue/301_600/evidence/424/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_hub_biometric_wlp_16_maxim_integrated_max32664gwea_plus)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `hub_biometric` |
| 5 | `wlp_16` |
| 14 | `maxim_integrated` |
| 15 | `max32664gwea_plus` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_hub_biometric_wlp_16_maxim_integrated_max32664gwea_plus.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_hub_biometric_wlp_16_maxim_integrated_max32664gwea_plus.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_hub_biometric_wlp_16_maxim_integrated_max32664gwea_plus)



[Browse this category](../../navigation/electronic/ic/sensor/hub_biometric/wlp_16/maxim_integrated/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).