# Analog Devices AD8232ACPZ-R7 single-lead heart rate monitor front end, LFCSP-20

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/amplifier/heart_rate_front_end/lfcsp_20/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`27LL7T`** or the three words **december flame spoon**.






## Drawing and model handoff

- **assembly** — Review short toes, EP stencil, analog filtering, input protection and isolation. No safety approval for human connection inferred.
- **board evidence** — SparkFun heart rate U1 has 0.50 &#x00D7; 0.25 pads at 3.70 row spacing, 2.50 square PAD grounded. All 20 pins agree with p. 8 including LO&#x2212;/+ as LOD&#x2212;/+ at 11/12. FR and +VS 3.3 V, pin 16 GND.
- **dimensions** — Fig. 69. 4.00 square &#x00B1;0.10, 0.70&#x2013;0.80 high. EP 2.35&#x2013;2.75 square, nominal 2.60. Leads 0.40 &#x00D7; 0.25 nominal.
- **land pattern** — KiCad 0.825 &#x00D7; 0.25 lands on 3.875 centres and 2.50 square EP. Check solder coverage against actual paddle.
- **marking** — C43216 photo.jpg confirms ACPZ above AD8232 as read with index upper left. Omit remaining production codes.
- **model reference** — KiCad QFN-20. Measured height 0.77 within ADI range. STEP paddle measures 2.45 square despite filename, within Fig. 69 limits. Upper left index and 0.40 &#x00D7; 0.25 feet checked.
- **orientation** — Pin 1 HPDRIVE is top left. EP numbered 21 for KiCad, GND or open per p. 8.
- **package reference** — AD8232ACPZ-R7, CP-20-8 on p. 31. Excludes WLCSP. Board lacks reel suffix.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_amplifier_heart_rate_front_end_lfcsp_20_analog_devices_ad8232acpz_r7` |
| Type | IC |
| Package / style | lfcsp 20 |
| Outline | 4.0 &#x00D7; 4.0 mm |
| Documented pins | 21 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | Single-lead analog front end, instrumentation gain 100, AC or DC leads-off detection |
| Supply voltage | 2.0 to 3.5 V |
| Temperature | &#x2212;40 to 85 &#x00B0;C |





## Engineering drawings


[![Analog Devices AD8232ACPZ-R7 single-lead heart rate monitor front end, LFCSP-20 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.6 mm |
| Exposed Pad Width | 2.6 mm |
| Height | 0.77 mm |
| Lead Pitch | 0.5 mm |
| Length | 4.0 mm |
| Maximum Height | 0.8 mm |
| Nominal Height | 0.75 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AD8232ACPZ-R7` |
| JLCPCB | [`C43216`](https://jlcpcb.com/partdetail/C43216) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | HPDRIVE | output |
| 2 | +IN | input |
| 3 | -IN | input |
| 4 | RLDFB | input |
| 5 | RLD | output |
| 6 | SW | passive |
| 7 | OPAMP+ | input |
| 8 | REFOUT | output |
| 9 | OPAMP- | input |
| 10 | OUT | output |
| 11 | LOD- | output |
| 12 | LOD+ | output |
| 13 | ~{SDN} | input |
| 14 | AC/~{DC} | input |
| 15 | FR | input |
| 16 | GND | power_in |
| 17 | +VS | power_in |
| 18 | REFIN | input |
| 19 | IAOUT | output |
| 20 | HPSENSE | input |
| 21 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ADI AD8232 Rev. D pp. 1, 7&#x2013;8, 30&#x2013;31. C43216 front in queue/301_600/evidence/594/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_amplifier_heart_rate_front_end_lfcsp_20_analog_devices_ad8232acpz_r7)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `amplifier` |
| 4 | `heart_rate_front_end` |
| 5 | `lfcsp_20` |
| 14 | `analog_devices` |
| 15 | `ad8232acpz_r7` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_amplifier_heart_rate_front_end_lfcsp_20_analog_devices_ad8232acpz_r7.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_amplifier_heart_rate_front_end_lfcsp_20_analog_devices_ad8232acpz_r7.kicad_mod) |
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
| **Qfn-20-1ep 4x4mm p0.5mm ep2.5x2.5mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-20-1EP_4x4mm_P0.5mm_EP2.5x2.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_amplifier_heart_rate_front_end_lfcsp_20_analog_devices_ad8232acpz_r7)



[Browse this category](../../navigation/electronic/ic/amplifier/heart_rate_front_end/lfcsp_20/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).