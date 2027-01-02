# Nexperia 74LVC3G14DC,125 triple Schmitt-trigger inverter VSSOP-8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/logic/triple_schmitt_trigger_inverter/vssop_8/nexperia/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9HTSEZ`** or the three words **viable spare motion**.






## Drawing and model handoff

- **assembly** — Check LED gate loading and input thresholds. Bypass VCC near pin 8. Include power unit of multi-unit symbol.
- **board evidence** — Adafruit NeoRGB IC2. WS2811F channels 1/2/3 feed 1/3/6 with R6 pull-ups. Outputs 7/5/2 to Q3/Q2/Q1 AO3406 gates. 4 ground and 8 +5 V. KiCad gate units 2 and 3 interchanged in display order. Confirm packing.
- **dimensions** — 1.9&#x2013;2.1 &#x00D7; 2.2&#x2013;2.4 body. Overall width 3.0&#x2013;3.2 and 0.85 maximum height.
- **land pattern** — Host 0.65 &#x00D7; 0.25 on 2.9 centres. KiCad 1.25 &#x00D7; 0.35 on 2.8 centres, same 0.50 pitch. Review heel and mask web.
- **marking** — Nexperia p. 2 V14 verified on Adafruit 5888-14. Retain first row only. Omit two production rows.
- **model reference** — KiCad VSSOP-8 at maximum height. Letter shapes and index illustrative.
- **orientation** — Pin 1 at lower left with text upright per Table 2 and product photo. Pin 1 upper left on vertical footprint.
- **package reference** — DC,125 SOT765-1. V14 shared with DP and GT. 0.5 pitch and gull wings rule out TSSOP and leadless variants.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Nexperia |
| OOMP ID | `electronic_ic_logic_triple_schmitt_trigger_inverter_vssop_8_nexperia_74lvc3g14dc_125` |
| Type | IC |
| Package / style | vssop 8 |
| Outline | 2.0 &#x00D7; 2.3 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Input | Schmitt, 0 to 5.5 V |
| Logic | Three independent inverting buffers |
| Supply | 1.65&#x2013;5.5 V |
| Temperature | &#x2212;40 to +125 &#x00B0;C |





## Engineering drawings


[![Nexperia 74LVC3G14DC,125 triple Schmitt-trigger inverter VSSOP-8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.85 mm |
| Lead Pitch | 0.5 mm |
| Length | 2.0 mm |
| Maximum Height | 0.85 mm |
| Overall Width Across Leads | 3.1 mm |
| Width | 2.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `74LVC3G14DC,125` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | 1A | input |
| 2 | 3Y | output |
| 3 | 2A | input |
| 4 | GND | power_in |
| 5 | 2Y | output |
| 6 | 3A | input |
| 7 | 1Y | output |
| 8 | VCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.nexperia.com/product/74LVC3G14DC)



Nexperia 74LVC3G14 Rev. 18 pp. 2&#x2013;4 and 11. Manufacturer DC,125 product listing. Adafruit 5888-14 archived in queue/301_600/evidence/540/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_logic_triple_schmitt_trigger_inverter_vssop_8_nexperia_74lvc3g14dc_125)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `logic` |
| 4 | `triple_schmitt_trigger_inverter` |
| 5 | `vssop_8` |
| 14 | `nexperia` |
| 15 | `74lvc3g14dc_125` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_logic_triple_schmitt_trigger_inverter_vssop_8_nexperia_74lvc3g14dc_125.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **KiCad symbol, unit 2** | <img src="data/kicad/kicad_symbol_unit_2.png" alt="KiCad symbol, unit 2" width="160"> | [SVG](data/kicad/kicad_symbol_unit_2.svg) · [PNG](data/kicad/kicad_symbol_unit_2.png) |
| **KiCad symbol, unit 2 (square view)** | <img src="data/kicad/kicad_symbol_unit_2_square.png" alt="KiCad symbol, unit 2 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_2_square.svg) · [PNG](data/kicad/kicad_symbol_unit_2_square.png) |
| **KiCad symbol, unit 3** | <img src="data/kicad/kicad_symbol_unit_3.png" alt="KiCad symbol, unit 3" width="160"> | [SVG](data/kicad/kicad_symbol_unit_3.svg) · [PNG](data/kicad/kicad_symbol_unit_3.png) |
| **KiCad symbol, unit 3 (square view)** | <img src="data/kicad/kicad_symbol_unit_3_square.png" alt="KiCad symbol, unit 3 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_3_square.svg) · [PNG](data/kicad/kicad_symbol_unit_3_square.png) |
| **KiCad symbol, unit 4** | <img src="data/kicad/kicad_symbol_unit_4.png" alt="KiCad symbol, unit 4" width="160"> | [SVG](data/kicad/kicad_symbol_unit_4.svg) · [PNG](data/kicad/kicad_symbol_unit_4.png) |
| **KiCad symbol, unit 4 (square view)** | <img src="data/kicad/kicad_symbol_unit_4_square.png" alt="KiCad symbol, unit 4 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_4_square.svg) · [PNG](data/kicad/kicad_symbol_unit_4_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_logic_triple_schmitt_trigger_inverter_vssop_8_nexperia_74lvc3g14dc_125.kicad_mod) |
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
| **Vssop-8 2.3x2mm p0.5mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/VSSOP-8_2.3x2mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_logic_triple_schmitt_trigger_inverter_vssop_8_nexperia_74lvc3g14dc_125)



[Browse this category](../../navigation/electronic/ic/logic/triple_schmitt_trigger_inverter/vssop_8/nexperia/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).