# JCHL GL5528(10-20) 5 mm through-hole photoresistor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/sensor/ambient_light/photoresistor/5_mm_diameter/jchl/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9XDDIO`** or the three words **wrist fish pact**.






## Drawing and model handoff

- **assembly** — Check actual light curve, thresholds and CdS use restrictions. Verify formed lead clearance and housing height above PCB. Preserve kit mask details. No drop-in or sourcing approval.
- **board evidence** — Danger Shield R5 feeds A3 via divider with 10 k&#x03A9; R30. Mr Roboto R5 reversed, A0 with 10 k&#x03A9; R6. Qtechknow R7 shares JP6 and 10 k&#x03A9; R5 on one end with JP14.4 on the other. All three have 4 mm pitch. No original order specified.
- **dimensions** — Circular &#x00D8;5.1 &#x00B1;0.2 with flats 4.3 &#x00B1;0.2 apart, thickness &#x2264;2.4 mm, leads &#x00D8;0.5 at 3.4 centres, 36 &#x00B1;2 long.
- **land pattern** — Host pattern from PHOTOCELL. Two &#x00D8;0.80 PTH on 4 mm centres require gentle lead spread of 0.3 per side before insertion. PHOTOCELL-KIT uses &#x00D8;0.90 holes, 1.8796 copper and asymmetric mask windows instead.
- **marking** — No legible fixed text in C10081 front or rear photo. Dark serpentine on face is functional geometry.
- **model reference** — Face based on p.1 drawing. Track width, terminal finish and colours approximate. Trimmed example has 4 mm straight lead stubs at factory pitch and does not depict forming.
- **orientation** — Nonpolar. Photosensitive face up, flat edges parallel to leads axis in top view. Keep face unobstructed.
- **package reference** — JCHL GL55 radial two-lead cell, GL5528 row p.1. Candidate only. No specific vendor in source boards.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | JCHL |
| OOMP ID | `electronic_sensor_ambient_light_photoresistor_5_mm_diameter_jchl_gl5528_10_20` |
| Type | Sensor |
| Package / style | ambient light |
| Outline | 5.1 &#x00D7; 4.3 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Dark resistance | 1 M&#x03A9; after 10 seconds in darkness |
| Gamma | 0.65 at 10 and 100 lx |
| Light resistance | 8 to 20 k&#x03A9; at 10 lx, GL5528 family |
| Operating temperature | &#x2212;30 to +70 &#x00B0;C |
| Peak wavelength | 540 nm |
| Response time | 30 ms |





## Engineering drawings


[![JCHL GL5528(10-20) 5 mm through-hole photoresistor A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Thickness Max | 2.4 mm |
| Display Lead Length | 4.0 mm |
| Formed Pitch | 4.0 mm |
| Height | 6.4 mm |
| Lead Diameter | 0.5 mm |
| Lead Length | 36.0 mm |
| Lead Pitch | 3.4 mm |
| Length | 5.1 mm |
| Width | 4.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `GL5528(10-20)` |
| JLCPCB | [`C10081`](https://jlcpcb.com/partdetail/C10081) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | 1 | passive |
| 2 | 2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



JCHL GL55 series, p.1 GL5528 row and dimensional outline, p.2 test conditions. LCSC C10081 ordering suffix (10-20). Use published 8&#x2013;20 k&#x03A9; range for design pending bin confirmation. Local reference.jpg and source_photo.jpg are C10081. SparkFun SEN-09088 photo.webp is for comparison only.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_sensor_ambient_light_photoresistor_5_mm_diameter_jchl_gl5528_10_20)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `sensor` |
| 3 | `ambient_light` |
| 4 | `photoresistor` |
| 5 | `5_mm_diameter` |
| 14 | `jchl` |
| 15 | `gl5528_10_20` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_sensor_ambient_light_photoresistor_5_mm_diameter_jchl_gl5528_10_20.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_sensor_ambient_light_photoresistor_5_mm_diameter_jchl_gl5528_10_20.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_sensor_ambient_light_photoresistor_5_mm_diameter_jchl_gl5528_10_20)



[Browse this category](../../navigation/electronic/sensor/ambient_light/photoresistor/5_mm_diameter/jchl/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).