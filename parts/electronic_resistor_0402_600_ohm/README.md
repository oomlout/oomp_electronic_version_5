# Resistor 600 Ohm 0402

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/resistor/0402/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3XM4BE`** or the three words **gospel mean uniform**.



![Resistor 600 Ohm 0402 pinout](data/working_svg_square_pins.svg)




## Drawing and model handoff

- **assembly** — BQ25185 ZHCSTK2B p. 7. The 1 V typical ISET voltage gives approximately 1.67 mW per 600 &#x03A9;. KISET 300 A&#x03A9; typical implies 0.5 A charge with R20 alone, 1 A with R1 paralleled. Confirm battery limits and jumper state. These are bias resistors, no current-shunt role. Observe ESD controls.
- **board evidence** — Both Adafruit BQ25185 3.3 V buck and 5 V boost boards, IC2 pin 8 ISET. R20 is always from ISET to GND. R1 connects ISET to N$1 and SJ1.1, SJ1.2 GND. SJ1 is SOLDERJUMPER_CLOSEDWIRE so both 600 &#x03A9; branches are present by default. Four placements, no Kelvin leads. Original 0.60 &#x00D7; 0.60 lands at X &#x00B1;0.508.
- **dimensions** — 1.067 &#x00B1;0.203 &#x00D7; 0.559 &#x00B1;0.127 &#x00D7; 0.381 &#x00B1;0.0381 mm. Nichrome film on alumina.
- **land pattern** — Nominal bottom contact at X 0.2795&#x2013;0.5335 overlaps board land X 0.208&#x2013;0.808. Check tolerance extremes, especially width against 0.60 mm pads.
- **marking** — No fixed top legend documented for this order. Omit text in the illustration.
- **marking source** — datsheet.pdf p. 1
- **model reference** — KiCad Resistor_SMD:R_0402_1005Metric. Display height 0.381 mm. Finish and termination relief are illustrative.
- **orientation** — Two passive ends. Either orientation is electrically equivalent.
- **package reference** — Vishay Dale Thin Film FC0402E6000FST1 imperial 0402
- **terminals** — Wraparound Sn96.5 Ag3 Cu0.5. D and E 0.254 &#x00B1;0.127 mm.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Vishay Dale Thin Film |
| OOMP ID | `electronic_resistor_0402_600_ohm` |
| Type | Resistor |
| Package / style | 0402 |
| Outline | 1.067 &#x00D7; 0.559 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Power rating | 0.050 W at 70 &#x00B0;C |
| Resistance | 600 &#x03A9; |
| Resistance tolerance | &#x00B1;1% |
| Temperature coefficient | &#x00B1;25 ppm/&#x00B0;C from &#x2212;55 to +125 &#x00B0;C |





## Engineering drawings


[![Resistor 600 Ohm 0402 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Mouser 594-FC0402E6000FST1, non-stocked, minimum 1000. Board names a generic value and size. Distributor order is an engineering selection. Verify sourcing, solder lands and circuit before production.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.381 mm |
| Length | 1.067 mm |
| Maximum Height | 0.4191 mm |
| Width | 0.559 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `FC0402E6000FST1` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Terminal 1 | passive |
| 2 | Terminal 2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.mouser.co.uk/en/ProductDetail/Vishay-Thin-Film/FC0402E6000FST1?qs=sGAEpiMZZMvJ0LzZQ6JhWoAMzN%2F9qrwSOQoKLB318PcEFkufCaW0BQ%3D%3D)



Vishay Dale Thin Film FC 60093, 11-May-2026 pp. 1, 2, 4. FC0402E6000FST1. E temperature grade, 6000 = 600 &#x03A9;, F tolerance, S wraparound lead-free, T1 preferred 1000 tape and reel. Element voltage 30 V. Power limits applied voltage to 5.48 V at 70 &#x00B0;C.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_resistor_0402_600_ohm)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `resistor` |
| 3 | `0402` |
| 4 | `600_ohm` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout and scale reference** | <img src="data/display_render/pinout_preview.webp" alt="Pinout and scale reference" width="160"> | [BLEND](data/display_render/pinout.blend) · [PNG](data/display_render/pinout.png) · [Preview](data/display_render/pinout_preview.webp) |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Assembly**<br>Component placement drawing. | <img src="data/working_svg_assembly.png" alt="Assembly" width="160"> | [SVG](data/working_svg_assembly.svg) · [PNG](data/working_svg_assembly.png) |
| **Assembly pinout**<br>Placement drawing with the pins marked. | <img src="data/working_svg_assembly_pins.png" alt="Assembly pinout" width="160"> | [SVG](data/working_svg_assembly_pins.svg) · [PNG](data/working_svg_assembly_pins.png) |
| **Outline**<br>External shape of the part. | <img src="data/working_svg_outline.png" alt="Outline" width="160"> | [SVG](data/working_svg_outline.svg) · [PNG](data/working_svg_outline.png) |
| **Square summary**<br>Component identification card. | <img src="data/working_svg_square.png" alt="Square summary" width="160"> | [SVG](data/working_svg_square.svg) · [PNG](data/working_svg_square.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **Part ID**<br>Drawing labelled with the OOMP catalogue ID. | <img src="data/working_svg_part_id.png" alt="Part ID" width="160"> | [SVG](data/working_svg_part_id.svg) · [PNG](data/working_svg_part_id.png) |
| **MD5 alpha**<br>Drawing labelled with the short OOMP code. | <img src="data/working_svg_md5_6_alpha.png" alt="MD5 alpha" width="160"> | [SVG](data/working_svg_md5_6_alpha.svg) · [PNG](data/working_svg_md5_6_alpha.png) |
| **BIP 39 words**<br>Drawing labelled with the three-word identifier. | <img src="data/working_svg_bip_39_3_word.png" alt="BIP 39 words" width="160"> | [SVG](data/working_svg_bip_39_3_word.svg) · [PNG](data/working_svg_bip_39_3_word.png) |
| **Schematic**<br>Electrical symbol for the part. | <img src="data/working_svg_schematic.png" alt="Schematic" width="160"> | [SVG](data/working_svg_schematic.svg) · [PNG](data/working_svg_schematic.png) |
| **Schematic pinout**<br>Electrical symbol with pin labels. | <img src="data/working_svg_schematic_pins.png" alt="Schematic pinout" width="160"> | [SVG](data/working_svg_schematic_pins.svg) · [PNG](data/working_svg_schematic_pins.png) |
| **Schematic with part ID**<br>Symbol labelled with the OOMP catalogue ID. | <img src="data/working_svg_schematic_part_id.png" alt="Schematic with part ID" width="160"> | [SVG](data/working_svg_schematic_part_id.svg) · [PNG](data/working_svg_schematic_part_id.png) |
| **Schematic with MD5 alpha**<br>Symbol labelled with the short OOMP code. | <img src="data/working_svg_schematic_md5_6_alpha.png" alt="Schematic with MD5 alpha" width="160"> | [SVG](data/working_svg_schematic_md5_6_alpha.svg) · [PNG](data/working_svg_schematic_md5_6_alpha.png) |
| **Schematic with BIP 39 words**<br>Symbol labelled with the three-word identifier. | <img src="data/working_svg_schematic_bip_39_3_word.png" alt="Schematic with BIP 39 words" width="160"> | [SVG](data/working_svg_schematic_bip_39_3_word.svg) · [PNG](data/working_svg_schematic_bip_39_3_word.png) |
| **Diagram contact sheet**<br>Component drawings together in one image. | <img src="data/working_svg_contact_sheet.png" alt="Diagram contact sheet" width="160"> | [PNG](data/working_svg_contact_sheet.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_resistor_0402_600_ohm.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Hand-solder footprint** | — | [KICAD_MOD](data/kicad/hand_solder/electronic_resistor_0402_600_ohm.kicad_mod) |
| **Hand-solder footprint drawing** | <img src="data/kicad/kicad_footprint_hand_solder.png" alt="Hand-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_hand_solder.svg) · [PNG](data/kicad/kicad_footprint_hand_solder.png) |
| **Hand-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_hand_solder_bare.png" alt="Hand-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_hand_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_hand_solder_bare.png) |
| **Hand-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_hand_solder_bare_square.png" alt="Hand-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_hand_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_hand_solder_bare_square.png) |
| **Hand-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_hand_solder_square.png" alt="Hand-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_hand_solder_square.svg) · [PNG](data/kicad/kicad_footprint_hand_solder_square.png) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_resistor_0402_600_ohm.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Pinout sources and scene settings** | — | [JSON](data/display_render/pinout_manifest.json) |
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
| **R 0402 1005metric** | — | [STEP](data/kicad_models/Resistor_SMD.3dshapes/R_0402_1005Metric.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_resistor_0402_600_ohm)



[Browse this category](../../navigation/electronic/resistor/0402/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).