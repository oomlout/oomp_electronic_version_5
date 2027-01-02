# Electric Imp imp002-s Wi-Fi module with integrated antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/electric_imp/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5W45PM`** or the three words **novel away just**.






## Drawing and model handoff

- **assembly** — Keep 45 x 18 mm clear of FR4 and copper on every layer, centred across module with south edge 8 mm into antenna end. No exposed copper or vias in 9.4 x 9.2 region p. 14. Stitch ground between 1 and 35. Bias VDDA and check LED shunt per p. 5.
- **board evidence** — BOB-12958 U1 IC-12130. VDD 18/33 3.3 V, VDDA 34 through SJ1, Q2 and LED nets agree. Stock side lands are 0.5 mm farther out on each side. Review overlap before reuse.
- **dimensions** — 25 x 31 mm, 1.70 +0.30/-0.10 high. PCB 0.4 &#x00B1;0.05. Shield 22.36 x 17.72.
- **land pattern** — P. 14, 3 x 1 mm side lands at pitch 1.7. 24 mm between column centres with 1 mm toe beyond each board edge. Bottom centres at y +15. Only the in-body 25 x 8 portion of RF clearance is encoded on outer copper.
- **marking** — BOB-12958 photo shows electric imp and MODEL: IMP002 on white label. Omit logo, MAC, codes and approval marks. Page 11 establishes shield placement only.
- **model reference** — Pages 10-11. Substrate and shield, castellation centres, white label. Slot radii, label and shield offsets, colours, antenna and passive details approximate.
- **orientation** — Top view, integrated antenna north, pin 1 top left. Text reads towards antenna.
- **package reference** — 35 castellation imp002-s, integrated antenna seen on BOB-12958. Exclude external antenna imp002-c.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Electric Imp |
| OOMP ID | `electronic_module_wifi_electric_imp_imp002_s` |
| Type | Module |
| Package / style | wifi |
| Outline | 25.0 &#x00D7; 31.0 mm |
| Documented pins | 35 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | Integrated |
| Supply | 1.8 to 3.6 V, Wi-Fi needs at least 2.5 V |
| Temperature | -20 to +55 C |
| Wireless | 2.4 GHz Wi-Fi |





## Engineering drawings


[![Electric Imp imp002-s Wi-Fi module with integrated antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.7 mm |
| Length | 25.0 mm |
| Pcb Thickness | 0.4 mm |
| Pitch | 1.7 mm |
| Shield Length | 22.36 mm |
| Shield Width | 17.72 mm |
| Width | 31.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `imp002-s` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | OPTO_BIAS | output |
| 3 | LED_GREEN | output |
| 4 | LED_RED | output |
| 5 | POWER_EN | output |
| 6 | OPTO_IN | input |
| 7 | GND | power_in |
| 8 | PIN_A | bidirectional |
| 9 | PIN_B | bidirectional |
| 10 | PIN_C | bidirectional |
| 11 | PIN_D | bidirectional |
| 12 | PIN_E | bidirectional |
| 13 | GND | power_in |
| 14 | PIN_9 | bidirectional |
| 15 | PIN_1 | bidirectional |
| 16 | PIN_2 | bidirectional |
| 17 | GND | power_in |
| 18 | VDD | power_in |
| 19 | PIN_5 | bidirectional |
| 20 | PIN_6 | bidirectional |
| 21 | PIN_7 | bidirectional |
| 22 | PIN_8 | bidirectional |
| 23 | GND | power_in |
| 24 | GND | power_in |
| 25 | GND | power_in |
| 26 | GND | power_in |
| 27 | GND | power_in |
| 28 | GND | power_in |
| 29 | GND | power_in |
| 30 | GND | power_in |
| 31 | GND | power_in |
| 32 | GND | power_in |
| 33 | VDD | power_in |
| 34 | VDDA | power_in |
| 35 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/products/12958)



Electric Imp imp002 specification pp. 2, 4-5, 8, 10-11, 14 and 17. BOB-12958 fitted unit https://cdn.sparkfun.com//assets/parts/9/8/9/0/12958-01.jpg saved in queue/301_600/evidence/481/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_electric_imp_imp002_s)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 14 | `electric_imp` |
| 15 | `imp002_s` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_electric_imp_imp002_s.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_electric_imp_imp002_s.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_electric_imp_imp002_s)



[Browse this category](../../navigation/electronic/module/wifi/electric_imp/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).