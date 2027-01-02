# ams OSRAM AS7331-AQFT UVA, UVB and UVC digital sensor, OLGA-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/ultraviolet/olga_16/ams_osram/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`H4H2YE`** or the three words **around mango reward**.






## Drawing and model handoff

- **assembly** — Keep the aperture clean and unobscured. Verify paste, mask clearances and optical path. Do not touch the filter.
- **board evidence** — Rank 207 Adafruit U2 agrees with Fig. 3, all 16 pads. Check REXT tolerance and UV transmission through any enclosure.
- **dimensions** — 2.60 &#x00D7; 3.65 &#x00D7; 1.09 mm, 0.95 mm aperture over 0.68 mm square sensor.
- **land pattern** — Adafruit breakout U2 pads 0.35 &#x00D7; 0.44 mm on 0.50 mm pitch with outer rows at &#x00B1;1.57 mm and &#x00B1;1.045 mm. Compare with 0.30 mm nominal package contacts.
- **marking** — Order table calls the device AS7331. Figure 59 labels the five visible characters as trace code. Adafruit https://cdn-shop.adafruit.com/970x728/6476-04.jpg shows index and faint trace only. Do not substitute AS7331 or copy the trace.
- **model reference** — Metallic lid, green carrier and three optical regions per Fig. 59 and breakout photo. Filter colours, cavity depth and index finish illustrative.
- **orientation** — Top view index upper left. Pin 1 on top row. Pin numbers progress clockwise.
- **package reference** — OLGA16 optical package. AQFT reel of 5000.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | ams OSRAM |
| OOMP ID | `electronic_ic_sensor_ultraviolet_olga_16_ams_osram_as7331_aqft` |
| Type | IC |
| Package / style | olga 16 |
| Outline | 2.6 &#x00D7; 3.65 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Channels | UVA, UVB, UVC |
| Interface | I&#x00B2;C, A0 and A1 address inputs, SYN and READY |
| Reference resistor | 3.3 M&#x03A9; &#x00B1;1%, &#x2264;50 ppm/K |
| Supply voltage | 2.7 to 3.6 V analog and digital |





## Engineering drawings


[![ams OSRAM AS7331-AQFT UVA, UVB and UVC digital sensor, OLGA-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.09 mm |
| Lead Pitch | 0.5 mm |
| Length | 2.6 mm |
| Width | 3.65 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AS7331-AQFT` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VSSA | power_in |
| 2 | VSSA | power_in |
| 3 | VDDA | power_in |
| 4 | REXT | bidirectional |
| 5 | VSSA | power_in |
| 6 | VSSA | power_in |
| 7 | A1 | input |
| 8 | SYN | input |
| 9 | READY | output |
| 10 | VDDD | power_in |
| 11 | VSSD | power_in |
| 12 | SDA | bidirectional |
| 13 | SCL | input |
| 14 | A0 | input |
| 15 | VSSA | power_in |
| 16 | VSSA | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.adafruit.com/adafruit-as7331-uv-uva-uvb-uvc-sensor/downloads)



ams OSRAM AS7331 DS001047 v4-00. AS7331-AQFT order PDF p. 7, pins pp. 8&#x2013;9, operation p. 11, Fig. 59 outline PDF p. 65.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_ultraviolet_olga_16_ams_osram_as7331_aqft)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `ultraviolet` |
| 5 | `olga_16` |
| 14 | `ams_osram` |
| 15 | `as7331_aqft` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_ultraviolet_olga_16_ams_osram_as7331_aqft.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_ultraviolet_olga_16_ams_osram_as7331_aqft.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_ultraviolet_olga_16_ams_osram_as7331_aqft)



[Browse this category](../../navigation/electronic/ic/sensor/ultraviolet/olga_16/ams_osram/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).