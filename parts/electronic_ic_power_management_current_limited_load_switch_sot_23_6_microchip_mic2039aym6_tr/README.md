# Microchip MIC2039AYM6-TR active-high current-limited power switch SOT-23-6

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/current_limited_load_switch/sot_23_6/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5TXZOA`** or the three words **nice razor copy**.






## Drawing and model handoff

- **assembly** — Check PSW polarity and actual enable voltage on the Edison. Confirm standard versus Kickstart behavior and 1 A target before substitution. Allow for R10 tolerance, dissipation and USB inrush. Keep EN and ILIMIT defined.
- **board evidence** — SparkFun Edison Base Block U$1 SOT23-6. 1 5V, 2 GND, 3 PSW with R12 100 k&#x03A9; to ground, 4 FAULT R11 10 k&#x03A9; to 1.8 V, 5 R10 287 &#x03A9; to GND, 6 USB_VBUS. Lands 0.55 &#x00D7; 1.35 on 2.7502 centres.
- **dimensions** — SOT23-6LD-PL-1 p. 21. Body 2.90 &#x00B1;0.10 &#x00D7; 1.60 nominal, span 2.80 &#x00B1;0.20, overall height 0.90&#x2013;1.45 and 0.95 pitch.
- **land pattern** — Microchip shows 0.69 &#x00D7; 0.99 lands on 2.59 centres. KiCad 0.60 &#x00D7; 1.325 on 2.275 centres. Pitch 0.95.
- **marking** — 39A shared by C625682 front (39AA) and p. 17 SOT example (39AF). Omit differing last character and underline. Read with pin 1 lower left. Last character meaning unconfirmed.
- **model reference** — KiCad SOT-23-6 STEP adjusted in height from 1.55 to 1.45 maximum. Generic index.
- **orientation** — Top view pin 1 VIN lower left on drawing and board, upper left in KiCad. UDFN pin numbering differs.
- **package reference** — M6 SOT-23-6. Choose A active-high standard variant based on PSW pull-down and p. 2 circuit. TR 3000 per reel. Neither original packing nor Kickstart requirement is established.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_power_management_current_limited_load_switch_sot_23_6_microchip_mic2039aym6_tr` |
| Type | IC |
| Package / style | sot 23 6 |
| Outline | 2.9 &#x00D7; 1.6 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Control | Active-high enable without Kickstart. Low &#x2264;0.5 V, high &#x2265;1.5 V. Active-low open-drain FAULT. |
| Current limit | Adjustable 0.2&#x2013;2.5 A. 287 &#x03A9; sets nominal 1 A at 5 V per p. 4. |
| Supply | 2.5&#x2013;5.5 V |
| Temperature | Y grade &#x2212;40 to 125 &#x00B0;C |





## Engineering drawings


[![Microchip MIC2039AYM6-TR active-high current-limited power switch SOT-23-6 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.45 mm |
| Lead Pitch | 0.95 mm |
| Length | 2.9 mm |
| Overall Width Across Leads | 2.8 mm |
| Width | 1.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MIC2039AYM6-TR` |
| JLCPCB | [`C625682`](https://jlcpcb.com/partdetail/C625682) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VIN | power_in |
| 2 | GND | power_in |
| 3 | EN | input |
| 4 | ~{FAULT} | open_collector |
| 5 | ILIMIT | passive |
| 6 | VOUT | power_out |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS20005540B pp. 1&#x2013;5, 12, 17, 21 and 25. LCSC C625682 front in queue/301_600/evidence/582/. SparkFun Edison Base Block schematic U$1.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_current_limited_load_switch_sot_23_6_microchip_mic2039aym6_tr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `current_limited_load_switch` |
| 5 | `sot_23_6` |
| 14 | `microchip` |
| 15 | `mic2039aym6_tr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_current_limited_load_switch_sot_23_6_microchip_mic2039aym6_tr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_current_limited_load_switch_sot_23_6_microchip_mic2039aym6_tr.kicad_mod) |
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
| **Sot-23-6** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-23-6.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_current_limited_load_switch_sot_23_6_microchip_mic2039aym6_tr)



[Browse this category](../../navigation/electronic/ic/power_management/current_limited_load_switch/sot_23_6/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).