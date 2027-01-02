# GigaDevice GD25Q16CEIGR 16 Mbit SPI NOR flash

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/memory/serial_nor_flash_16_megabit/uson_8_3x2_mm/gigadevice/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`624F8N`** or the three words **opera elbow broccoli**.



![GigaDevice GD25Q16CEIGR 16 Mbit SPI NOR flash provisional KiCad model](data/intake_render/mat.png)

Provisional illustration from the selected KiCad model. The text is a scene label, not a verified package marking. [Studio close-up](data/intake_render/render.png) · [Open Blender scene](data/intake_render/scene.blend) · [Render provenance](data/intake_render/manifest.json)




## Drawing and model handoff

- **dimensions** — 3 &#x00D7; 2 mm body. 0.5 mm maximum height, 0.5 mm pitch.
- **land pattern** — The floating die pad is 0.20 &#x00D7; 1.60 mm. Keep pad 9 isolated. Sample USON8 layouts use 2.4 mm row centres, no central land. Check paste separately.
- **model reference** — Package_SON:Winbond_USON-8-1EP_3x2mm_P0.5mm_EP0.2x1.6mm is a geometric reference. No fixed marking inferred.
- **orientation** — Pin 1 CS# at index. Pin 4 VSS, pin 8 VCC. The AT25 symbol represents the eight signal and supply terminals only.
- **package reference** — E (USON8 3 &#x00D7; 2 mm), pp. 54 and 61


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | GigaDevice |
| OOMP ID | `electronic_ic_memory_serial_nor_flash_16_megabit_uson_8_3x2_mm_gigadevice_gd25q16ceigr` |
| Type | IC |
| Package / style | uson 8 3x2 mm |
| Outline | 3 &#x00D7; 2 mm |
| Documented pins | 9 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Capacity | 16 Mbit |
| Interface | Single, dual and quad SPI |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Sector size | 4 KiB |
| Supply voltage | 2.7 to 3.6 V |





## Engineering drawings


[![GigaDevice GD25Q16CEIGR 16 Mbit SPI NOR flash A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Industrial grade. The board family name alone does not specify the revision, temperature grade or packaging.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 1.6 mm |
| Exposed Pad Width | 0.2 mm |
| Lead Pitch | 0.5 mm |
| Length | 3 mm |
| Maximum Height | 0.5 mm |
| Width | 2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `GD25Q16CEIGR` |
| JLCPCB | [`C2973793`](https://jlcpcb.com/partdetail/C2973793) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{CS} | input |
| 2 | SO/IO1 | bidirectional |
| 3 | ~{WP}/IO2 | bidirectional |
| 4 | GND | power_in |
| 5 | SI/IO0 | bidirectional |
| 6 | SCK | input |
| 7 | ~{HOLD}/IO3 | bidirectional |
| 8 | VCC | power_in |
| 9 | EP | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf)



GigaDevice GD25Q16C. Features and pinout pp. 4&#x2013;5. Ordering and outline E (USON8 3 &#x00D7; 2 mm), pp. 54 and 61.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_memory_serial_nor_flash_16_megabit_uson_8_3x2_mm_gigadevice_gd25q16ceigr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `memory` |
| 4 | `serial_nor_flash_16_megabit` |
| 5 | `uson_8_3x2_mm` |
| 14 | `gigadevice` |
| 15 | `gd25q16ceigr` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_memory_serial_nor_flash_16_megabit_uson_8_3x2_mm_gigadevice_gd25q16ceigr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_memory_serial_nor_flash_16_megabit_uson_8_3x2_mm_gigadevice_gd25q16ceigr.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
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
| **Manifest** | — | [JSON](data/intake_render/manifest.json) |
| **Mat** | <img src="data/intake_render/mat.png" alt="Mat" width="160"> | [PNG](data/intake_render/mat.png) |
| **Mat manifest** | — | [JSON](data/intake_render/mat_manifest.json) |
| **Mat preview** | <img src="data/intake_render/mat_preview.webp" alt="Mat preview" width="160"> | [WEBP](data/intake_render/mat_preview.webp) |
| **Preview** | <img src="data/intake_render/preview.webp" alt="Preview" width="160"> | [WEBP](data/intake_render/preview.webp) |
| **Render** | <img src="data/intake_render/render.png" alt="Render" width="160"> | [PNG](data/intake_render/render.png) |
| **Scene** | — | [BLEND](data/intake_render/scene.blend) |
| **Winbond uson-8-1ep 3x2mm p0.5mm ep0.2x1.6mm** | — | [STEP](data/kicad_models/Package_SON.3dshapes/Winbond_USON-8-1EP_3x2mm_P0.5mm_EP0.2x1.6mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_memory_serial_nor_flash_16_megabit_uson_8_3x2_mm_gigadevice_gd25q16ceigr)



[Browse this category](../../navigation/electronic/ic/memory/serial_nor_flash_16_megabit/uson_8_3x2_mm/gigadevice/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).