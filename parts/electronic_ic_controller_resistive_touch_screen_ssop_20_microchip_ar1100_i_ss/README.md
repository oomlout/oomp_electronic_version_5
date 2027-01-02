# Microchip AR1100-I/SS resistive touchscreen controller

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/controller/resistive_touch_screen/ssop_20/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4BZOQY`** or the three words **humor hero next**.






## Drawing and model handoff

- **dimensions** — Body 7.2 &#x00D7; 5.3 mm. Height up to 2 mm. Pitch 0.65 mm. Typical lead span 7.8 mm.
- **land pattern** — 0.45 &#x00D7; 1.75 mm pads on 7.20 mm row centres. Compare paste with stock KiCad footprint.
- **marking** — "AR1100\nI/SS". JLCPCB sample only. Omit logo and trace fields.
- **marking source** — https://rs.jlcpcb.com/smt-static/inner/image/component/8821415561096056832-C219149/C219149-%E6%AD%A3%E9%9D%A2.jpg
- **model reference** — Package_SO:SSOP-20_5.3x7.2mm_P0.65mm
- **open questions** — No native AR1100 symbol found. Check sensor wiring by mode in Table 3-1.
- **orientation** — SSOP column, 1 VDD and 20 VSS. Pin 6 Y+ on 5-wire panels only. Pin 15 Y+ or SY+ depending on panel.
- **package reference** — SS suffix, 208 mil SSOP. Board name TSSOP20-5.3MMBODY refers to the wider body.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss` |
| Type | IC |
| Package / style | ssop 20 |
| Outline | 7.2 &#x00D7; 5.3 mm |
| Documented pins | 20 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | USB full speed or 9600 baud UART |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Resolution | 10 bits maximum |
| Supply voltage | 3.3 to 5.0 V &#x00B1;5% |
| Touch panel | 4, 5 or 8 wire resistive |





## Engineering drawings


[![Microchip AR1100-I/SS resistive touchscreen controller A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Industrial grade, tube.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.65 mm |
| Length | 7.2 mm |
| Maximum Height | 2 mm |
| Overall Width Across Leads | 7.8 mm |
| Width | 5.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AR1100-I/SS` |
| JLCPCB | [`C219149`](https://jlcpcb.com/partdetail/C219149) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD | power_in |
| 2 | OSC1 | input |
| 3 | OSC2 | output |
| 4 | MODE | input |
| 5 | LED | output |
| 6 | Y+ (5-wire) | passive |
| 7 | X+ | passive |
| 8 | SY- | passive |
| 9 | SX+ | passive |
| 10 | UART-TX | output |
| 11 | WAKE | input |
| 12 | UART-RX | input |
| 13 | SX- | passive |
| 14 | X- | passive |
| 15 | Y+/SY+ | passive |
| 16 | Y- | passive |
| 17 | VUSB | passive |
| 18 | USB-D- | passive |
| 19 | USB-D+ | passive |
| 20 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS41606B pp. 3, 9, 42&#x2013;44 for ratings, exact SSOP pin numbering, order and land pattern.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `controller` |
| 4 | `resistive_touch_screen` |
| 5 | `ssop_20` |
| 14 | `microchip` |
| 15 | `ar1100_i_ss` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss.kicad_mod) |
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
| **Ssop-20 5.3x7.2mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SSOP-20_5.3x7.2mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss)



[Browse this category](../../navigation/electronic/ic/controller/resistive_touch_screen/ssop_20/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).