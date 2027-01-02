# Melexis MLX90640ESF-BAA-000-TU 32 &#x00D7; 24 wide-angle thermal array TO-39

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/sensor/infrared/thermal_array/32_x_24_pixel/to_39/melexis/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3EZZ7Z`** or the three words **fiscal lunar wood**.






## Drawing and model handoff

- **assembly** — Confirm lens and tab orientation before installation. Replicate host insulation where necessary. Check drawing tolerances and thermal isolation.
- **board evidence** — Adafruit IC1 has matching 3V rails, SDA/SCL, ground and a 1.30 radius aperture suggesting BAA. Same PCB can take BAB. No automatic assignment from MLX90640 name alone.
- **dimensions** — Fig. 28. Barrel &#x00D8;9.30 &#x00B1;0.15 by 5.70 &#x00B1;0.30. Base radius 4.57 with 10.03 overall to tab, giving 10.11 combined width including barrel. Aperture &#x00D8;2.60 &#x00B1;0.10. Pins &#x00D8;0.45 &#x00B1;0.05 &#x00D7; 6 &#x00B1;0.50.
- **land pattern** — Match host 2.24 &#x00D7; 5.40 rectangular array on 5.84 pin circle. &#x00D8;0.60 holes and 1.4224 copper. Check finished clearance, custom solder mask and case insulation against source. Courtyard includes tab.
- **marking** — p. 58 yields 0AA for standard BAA with TGC disabled per p. 6. Omit seven variable lot and split digits. Laser legend on wall only, not the optical face. Confirm actual TGC configuration.
- **model reference** — Fig. 28 and wide 4469-09. Recess angle, glass, base stack and circumferential legend position representative. Modelled 0AA as curved solid lettering.
- **orientation** — Mirror p. 8 underside vertically into top view. Tab down, SDA 1 lower right, VDD 2 upper right, GND 3 upper left and SCL 4 lower left. Host MR0 mounts on reverse.
- **package reference** — Wide BAA standard tube. 4469 specifications and Melexis give 110 &#x00D7; 75 degrees despite Adafruit prose giving 110 &#x00D7; 70. BAB 4407 is 55 &#x00D7; 35 with 11.25 high housing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Melexis |
| OOMP ID | `electronic_sensor_infrared_thermal_array_32_x_24_pixel_to_39_melexis_mlx90640esf_baa_000_tu` |
| Type | Sensor |
| Package / style | infrared |
| Outline | 9.3 &#x00D7; 10.11 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Array | 32 &#x00D7; 24 |
| Field of view | 110&#x00B0; &#x00D7; 75&#x00B0; per Melexis Table 1 |
| Interface | I2C, default address 0x33 |
| Supply | 3.0&#x2013;3.6 V, 20 mA typical |
| Temperature | &#x2212;40 to +85 &#x00B0;C ambient |





## Engineering drawings


[![Melexis MLX90640ESF-BAA-000-TU 32 &#x00D7; 24 wide-angle thermal array TO-39 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Aperture Diameter | 2.6 mm |
| Base Radius | 4.57 mm |
| Base Span With Tab | 10.03 mm |
| Body Height | 5.7 mm |
| Diameter | 9.3 mm |
| Height | 11.7 mm |
| Lead Length | 6.0 mm |
| Length | 9.3 mm |
| Pin Circle Diameter | 5.84 mm |
| Pin Diameter | 0.45 mm |
| Width | 10.11 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MLX90640ESF-BAA-000-TU` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SDA | bidirectional |
| 2 | VDD | power_in |
| 3 | GND | power_in |
| 4 | SCL | input |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.adafruit.com/product/4469)



Melexis MLX90640 Rev 11 via SparkFun pp. 6, 8&#x2013;9, 57&#x2013;58. Adafruit 4469-09 reference.jpg and alternate 4407-13 photo.jpg in queue/301_600/evidence/562/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_sensor_infrared_thermal_array_32_x_24_pixel_to_39_melexis_mlx90640esf_baa_000_tu)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `sensor` |
| 3 | `infrared` |
| 4 | `thermal_array` |
| 5 | `32_x_24_pixel` |
| 6 | `to_39` |
| 14 | `melexis` |
| 15 | `mlx90640esf_baa_000_tu` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_sensor_infrared_thermal_array_32_x_24_pixel_to_39_melexis_mlx90640esf_baa_000_tu.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_sensor_infrared_thermal_array_32_x_24_pixel_to_39_melexis_mlx90640esf_baa_000_tu.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_sensor_infrared_thermal_array_32_x_24_pixel_to_39_melexis_mlx90640esf_baa_000_tu)



[Browse this category](../../navigation/electronic/sensor/infrared/thermal_array/32_x_24_pixel/to_39/melexis/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).