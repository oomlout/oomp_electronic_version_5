# Sensirion SHTC3 I&#x00B2;C humidity and temperature sensor DFN-4, 2500-unit reel

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/dfn_4/sensirion/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`68SZEV`** or the three words **parade fiction modify**.






## Drawing and model handoff

- **assembly** — Solder centre pad 5 for mechanical support. Ground or isolate it. Keep the opening clear. Place 100 nF close to VDD and VSS. Check I&#x00B2;C pull-ups and address.
- **board evidence** — Rank 59. All four use 3.3 V and VDD/SCL/SDA/VSS in order. Three MNT or 5 pads grounded, one isolated, both allowed by p. 6. Small position differences including &#x00B1;0.473 mm Y on the STC31 board merit overlap review. Reel choice is illustrative of the exact sensor.
- **dimensions** — 2 &#x00B1;0.1 mm square and 0.75 &#x00B1;0.05 mm high. Centre pad 0.70 &#x00D7; 1.60 mm. Cavity at most 1 mm across.
- **land pattern** — Sensirion KiCad footprint with 0.55 &#x00D7; 0.35 mm lands at X &#x00B1;0.925 and Y &#x00B1;0.50 mm, centre pad 0.70 &#x00D7; 1.60. Figure 10 recommends NSMD and 100 &#x00B5;m stencil.
- **marking** — SHTC3 and the pin 1 dot per figure 8 and https://rs.jlcpcb.com/smt-static/inner/image/component/8821353523691126784-C194656/C194656-%E7%99%BD.jpg. Omit five-character tracking line.
- **model reference** — Nominal outline per figure 9, Ni/Pd/Au plating. Central opening 0.92 mm for display. Taper, sensor geometry and colour are illustrative.
- **orientation** — VDD pin 1 at upper left with text upright. Studio model turns clockwise so dot and chamfer are upper right.
- **package reference** — DFN-4. Sensirion 3.000.047. The generic KiCad SHTC3 symbol labels pad 5 NC. The reviewed symbol reflects the internal ground connection per p. 6.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Sensirion |
| OOMP ID | `electronic_ic_sensor_humidity_temperature_dfn_4_sensirion_shtc3_tr_2_5ks` |
| Type | IC |
| Package / style | dfn 4 |
| Outline | 2.0 &#x00D7; 2.0 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C address 0x70, up to 1 MHz, optional clock stretching |
| Moisture sensitivity | MSL 1 |
| Supply | 1.62&#x2013;3.6 V |
| Typical accuracy | &#x00B1;2 %RH and &#x00B1;0.2 &#x00B0;C under specified conditions |





## Engineering drawings


[![Sensirion SHTC3 I&#x00B2;C humidity and temperature sensor DFN-4, 2500-unit reel A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.75 mm |
| Lead Pitch | 1.0 mm |
| Length | 2.0 mm |
| Maximum Height | 0.8 mm |
| Pad Length | 1.6 mm |
| Pad Width | 0.7 mm |
| Width | 2.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SHTC3-TR-2.5KS` |
| JLCPCB | [`C194656`](https://jlcpcb.com/partdetail/C194656) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD | power_in |
| 2 | SCL | bidirectional |
| 3 | SDA | bidirectional |
| 4 | VSS | power_in |
| 5 | VSS_EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Sensirion SHTC3 version 4, December 2022. SHTC3-TR-2.5KS (JLC C194656) is the 2500-unit reel, order 3.000.047 in table 17. Pins p. 6, laser marking and orders p. 9, outline and PCB pp. 10&#x2013;11.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_humidity_temperature_dfn_4_sensirion_shtc3_tr_2_5ks)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `humidity_temperature` |
| 5 | `dfn_4` |
| 14 | `sensirion` |
| 15 | `shtc3_tr_2_5ks` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_humidity_temperature_dfn_4_sensirion_shtc3_tr_2_5ks.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_humidity_temperature_dfn_4_sensirion_shtc3_tr_2_5ks.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_humidity_temperature_dfn_4_sensirion_shtc3_tr_2_5ks)



[Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/dfn_4/sensirion/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).