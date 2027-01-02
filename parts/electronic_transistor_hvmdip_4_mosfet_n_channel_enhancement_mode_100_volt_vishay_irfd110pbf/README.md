# Vishay Siliconix IRFD110PBF 100 V N-channel power MOSFET HVMDIP-4

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/transistor/hvmdip_4/mosfet/n_channel/enhancement_mode/100_volt/vishay/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7SKRNW`** or the three words **sibling weekend select**.






## Drawing and model handoff

- **assembly** — HOLD ASSEMBLY. Do not fit to Q2 without resolving the original BOM and intended speaker connection. Joined drain legs would short SPKR1 to SPKR2. Confirm gate and source orientation plus lead forming before use elsewhere.
- **board evidence** — Adafruit Ice Tube Clock Q2 DIL04 has 0.8128 holes on matching centres. Both binary EAGLE files contain IRFD110, DIL04 and SPKR1/2. Converted board missing. Intake gives pin 1 SPKR1 and pin 2 SPKR2 with 3 and 4 open. This is incompatible with the linked drains.
- **dimensions** — 91361 drawing 5974. Mould 6.10&#x2013;6.29 &#x00D7; 4.80&#x2013;5.00 &#x00D7; 3.18&#x2013;3.37 mm. Total height including leads 7.87&#x2013;8.38 mm. Pitch 2.54 mm. Leads 0.51&#x2013;0.60 &#x00D7; 0.33&#x2013;0.43 mm. Free span E up to 10.79 mm.
- **land pattern** — KiCad DIP-4 at 2.54 &#x00D7; 7.62 mm pitch, 0.80 mm finished holes. Compare with 0.738 mm maximum pin diagonal. Check hole tolerances and formed leads. Provide thermal copper to both drains.
- **marking** — Vishay 91371 top marking example IRFD110 on first line. Use the example without the PbF suffix. Omit logo, ESD symbol, lot, assembly and date codes. DigiKey generic image does not establish lettering.
- **model reference** — 91361 nominal midpoints with vertical formed leads on 7.62 mm centres, including the joined drain strap. Free lead splay, mould detail and corner radii illustrative.
- **orientation** — Top view with joined drain on left. Use board numbering with 1/2 drain at upper/lower left, 3 gate lower right and 4 source upper right. Manufacturer p. 1 identifies terminals by function. Joined lead frame identifies drain side.
- **package reference** — Vishay HVMDIP. Lead-free IRFD110PbF per p. 1 ordering information. Host gives no manufacturer or finish.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Vishay |
| OOMP ID | `electronic_transistor_hvmdip_4_mosfet_n_channel_enhancement_mode_100_volt_vishay_irfd110pbf` |
| Type | Transistor |
| Package / style | hvmdip 4 |
| Outline | 8.0 &#x00D7; 4.9 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Continuous drain current | 1.0 A at 25 &#x00B0;C ambient or 0.71 A at 100 &#x00B0;C ambient, VGS 10 V |
| Drain source voltage | 100 V maximum |
| Gate source voltage | &#x00B1;20 V maximum |
| Junction temperature | &#x2212;55 to +175 &#x00B0;C |
| On resistance | 0.54 &#x03A9; maximum at VGS 10 V |





## Engineering drawings


[![Vishay Siliconix IRFD110PBF 100 V N-channel power MOSFET HVMDIP-4 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 3.275 mm |
| Body Length | 6.195 mm |
| Height | 8.125 mm |
| Lead Pitch | 2.54 mm |
| Length | 8.0 mm |
| Row Pitch | 7.62 mm |
| Width | 4.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `IRFD110PBF` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | D | passive |
| 2 | D | passive |
| 3 | G | input |
| 4 | S | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.vishay.com/en/product/91127/)



Vishay 91127 Rev. D pp. 1&#x2013;2. Package outline 91361 and marking sheet 91371 p. 1 saved under queue/301_600/evidence/575/. DigiKey 812472 image is a generic package illustration.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_transistor_hvmdip_4_mosfet_n_channel_enhancement_mode_100_volt_vishay_irfd110pbf)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `transistor` |
| 3 | `hvmdip_4` |
| 4 | `mosfet` |
| 5 | `n_channel` |
| 6 | `enhancement_mode` |
| 7 | `100_volt` |
| 14 | `vishay` |
| 15 | `irfd110pbf` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_transistor_hvmdip_4_mosfet_n_channel_enhancement_mode_100_volt_vishay_irfd110pbf.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_transistor_hvmdip_4_mosfet_n_channel_enhancement_mode_100_volt_vishay_irfd110pbf.kicad_mod) |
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
| **Dip-4 w7.62mm** | — | [STEP](data/kicad_models/Package_DIP.3dshapes/DIP-4_W7.62mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_transistor_hvmdip_4_mosfet_n_channel_enhancement_mode_100_volt_vishay_irfd110pbf)



[Browse this category](../../navigation/electronic/transistor/hvmdip_4/mosfet/n_channel/enhancement_mode/100_volt/vishay/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).