# Microchip MCP73831T-2ACI/OT single-cell Li-ion/Li-polymer charger

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/battery_charger_ic/sot_23_5/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8AVC1`** or the three words **state cinnamon fabric**.



![Microchip MCP73831T-2ACI/OT single-cell Li-ion/Li-polymer charger pinout](data/working_svg_square_pins.svg)




## Drawing and model handoff

- **board evidence** — Independent cross-check: U1, LCSC C424093, in https://github.com/bablokb/pcb-lipo-charger/tree/5a9ef45338d130616a599df9897cf3b1250d248a/lipo-charger.kicad. All five PCB pad functions agree with Table 3-1.
- **dimensions** — D and E1 are the basic body length and width. E is the basic outside lead span. A is 0.90&#x2013;1.45 mm above the seating plane. A1 standoff is at most 0.15 mm.
- **model reference** — KiCad 9.0.0 SOT-23-5, checked against the five-pad footprint. Its model has zero translation, zero rotation and unit scale.
- **open questions** — The queue estimates 49 positions. The audit's underlying board rows are unavailable here, so individual matches remain unconfirmed.
- **orientation** — In the KiCad top view, pads 1, 2, 3 run down the left side. Pads 4 and 5 run up the right. Pin 1 is STAT. Page 19 gives the KD device marking followed by the trace code.
- **package reference** — Microchip drawing C04-091-OT Rev F, sheets 1 and 2, DS20001984H pp. 22&#x2013;23. Use the separate land pattern on p. 24 for PCB work.
- **terminals** — Five gull-wing leads, no exposed pad. Pitch 0.95 mm basic, outside lead pitch 1.90 mm basic. Lead width 0.20&#x2013;0.51 mm, foot length 0.30&#x2013;0.60 mm, and foot angle 0&#x2013;10 degrees. Page 23 does not specify a nominal lead width or foot length; use an explicitly illustrative value within the stated range if drawing them. Use the section view on p. 23 for lead bend details.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip Technology |
| OOMP ID | `electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot` |
| Type | IC |
| Package / style | sot 23 5 |
| Length &#x00D7; width | 2.9 &#x00D7; 1.6 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Cell count | 1 |
| Charge regulation voltage | 4.20 V |
| Operating temperature | -40 to +85 &#x00B0;C |
| Status output | Three-state |





## Engineering drawings


[![Microchip MCP73831T-2ACI/OT single-cell Li-ion/Li-polymer charger A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)

The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.






## Purchasing notes

The T suffix specifies tape and reel. Voltage code 2 selects 4.20 V regulation. AC specifies the charging options and I the &#x2212;40 to +85 &#x00B0;C industrial range. This MCP73831 variant has a three-state STAT output. JLCPCB lists the exact order code at https://jlcpcb.com/partdetail/MicrochipTech-MCP73831T_2ACIOT/C424093.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.95 mm |
| Length | 2.9 mm |
| Maximum Height | 1.45 mm |
| Overall Width Across Leads | 2.8 mm |
| Width | 1.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MCP73831T-2ACI/OT` |
| LCSC | [`C424093`](https://www.lcsc.com/product-detail/C424093.html) |
| JLCPCB | [`C424093`](https://jlcpcb.com/partdetail/C424093) |
| DigiKey | [`MCP73831T-2ACI/OTTR-ND`](https://www.digikey.com/en/products/result?keywords=MCP73831T-2ACI/OTTR-ND) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | STAT | tri_state |
| 2 | VSS | power_in |
| 3 | VBAT | power_out |
| 4 | VDD | power_in |
| 5 | PROG | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS20001984H. Table 3-1 (p. 11) gives the SOT-23-5 pinout. Pages 22&#x2013;23 give the OT outline, p. 24 the land pattern, and p. 26 the exact ordering example. DigiKey listing 964301 identifies the reel SKU. Mouser also hosts revision H at https://www.mouser.com/datasheet/3/282/1/MCP73831_Family_Data_Sheet_DS20001984H.pdf.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `battery_charger_ic` |
| 5 | `sot_23_5` |
| 14 | `microchip` |
| 15 | `mcp73831t_2aci_ot` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin names and positions on the part. | <img src="data/working_svg_square_pins.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) |
| **Assembly**<br>Component placement drawing. | <img src="data/working_svg_assembly.png" alt="Assembly" width="160"> | [SVG](data/working_svg_assembly.svg) · [PNG](data/working_svg_assembly.png) |
| **Assembly pinout**<br>Placement drawing with the pins marked. | <img src="data/working_svg_assembly_pins.png" alt="Assembly pinout" width="160"> | [SVG](data/working_svg_assembly_pins.svg) · [PNG](data/working_svg_assembly_pins.png) |
| **Outline**<br>External shape of the part. | <img src="data/working_svg_outline.png" alt="Outline" width="160"> | [SVG](data/working_svg_outline.svg) · [PNG](data/working_svg_outline.png) |
| **Dimensions**<br>Package outline with dimension arrows. | <img src="data/working_svg_dimensioned.png" alt="Dimensions" width="160"> | [SVG](data/working_svg_dimensioned.svg) · [PNG](data/working_svg_dimensioned.png) |
| **Dimensions with labels**<br>Labelled package measurements. | <img src="data/working_svg_dimensioned_titles.png" alt="Dimensions with labels" width="160"> | [SVG](data/working_svg_dimensioned_titles.svg) · [PNG](data/working_svg_dimensioned_titles.png) |
| **Square summary**<br>Component identification card. | <img src="data/working_svg_square.png" alt="Square summary" width="160"> | [SVG](data/working_svg_square.svg) · [PNG](data/working_svg_square.png) |
| **Square schematic**<br>Schematic symbol on an identification card. | <img src="data/working_svg_square_schematic.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) |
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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Hand-solder footprint** | — | [KICAD_MOD](data/kicad/hand_solder/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot.kicad_mod) |
| **Hand-solder footprint drawing** | <img src="data/kicad/kicad_footprint_hand_solder.png" alt="Hand-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_hand_solder.svg) · [PNG](data/kicad/kicad_footprint_hand_solder.png) |
| **Hand-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_hand_solder_bare.png" alt="Hand-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_hand_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_hand_solder_bare.png) |
| **Hand-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_hand_solder_bare_square.png" alt="Hand-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_hand_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_hand_solder_bare_square.png) |
| **Hand-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_hand_solder_square.png" alt="Hand-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_hand_solder_square.svg) · [PNG](data/kicad/kicad_footprint_hand_solder_square.png) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot.kicad_mod) |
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
| **Sot-23-5** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-23-5.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot)



[Browse this category](../../navigation/electronic/ic/power_management/battery_charger_ic/sot_23_5/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).