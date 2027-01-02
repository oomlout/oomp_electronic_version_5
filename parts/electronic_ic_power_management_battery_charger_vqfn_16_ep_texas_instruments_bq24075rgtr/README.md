# Texas Instruments BQ24075RGTR 1.5 A single-cell Li-ion PowerPath charger with SYSOFF, VQFN-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/battery_charger/vqfn_16_ep/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3DD2GP`** or the three words **filter crew away**.






## Drawing and model handoff

- **assembly** — Solder EP to VSS ground plane. Review thermal vias, stencil, charge settings and current-based TS input. Do not float SYSOFF.
- **board evidence** — SparkFun Battery Babysitter U1 IC-13219. TS1, BAT2/3, CE4, EN2/1 pins 5/6, PGOOD7, VSS8 and EP, CHG9, OUT10/11, ILIM12, V_USB13, TMR14, SYSOFF15 and ISET16 agree. EP mapped to 17. Verify reel.
- **dimensions** — 3.00 &#x00B1;0.10 square, height 0.80&#x2013;1.00, EP 1.68 &#x00B1;0.07 square, 0.50 pitch.
- **land pattern** — TI layout 0.60 x 0.24 at &#x00B1;1.40. Choose KiCad EP 1.68 instead of symbol default 1.60. Lands 0.825 x 0.25 at &#x00B1;1.4625. Source 0.85 x 0.28 at &#x00B1;1.475 and 1.70 EP.
- **marking** — CDU confirmed in TI family.pdf p. 44 BQ24075RGTR, 18-Sep-2026. Local drawing p. 1 supports index only. Omit production codes.
- **model reference** — KiCad QFN16 1.70 EP within tolerance, height scaled to 0.90. Vertical metal detail approximate.
- **orientation** — TI Fig. 7-3 pin 1 TS upper left. STEP index at (-1,+1). Legend angle illustrative.
- **package reference** — RGT0016C. RGTR large reel 3000. Exclude 24074 ITERM, 24075T voltage TS and 24079 4.1 V.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_power_management_battery_charger_vqfn_16_ep_texas_instruments_bq24075rgtr` |
| Type | IC |
| Package / style | vqfn 16 ep |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Battery | 1 cell 4.2 V |
| Charge | up to 1.5 A |
| Finish | NiPdAu |
| Moisture | MSL 2 |
| Ovp | 6.6 V |
| System output | 5.5 V regulation |
| Temperature | -40 to +85 C |





## Engineering drawings


[![Texas Instruments BQ24075RGTR 1.5 A single-cell Li-ion PowerPath charger with SYSOFF, VQFN-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 1.68 mm |
| Height | 0.9 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.0 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BQ24075RGTR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | TS | input |
| 2 | BAT | bidirectional |
| 3 | BAT | bidirectional |
| 4 | ~{CE} | input |
| 5 | EN2 | input |
| 6 | EN1 | input |
| 7 | ~{PGOOD} | open_collector |
| 8 | VSS | power_in |
| 9 | ~{CHG} | open_collector |
| 10 | OUT | power_out |
| 11 | OUT | power_out |
| 12 | ILIM | input |
| 13 | IN | power_in |
| 14 | TMR | input |
| 15 | SYSOFF | input |
| 16 | ISET | bidirectional |
| 17 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/BQ24075)



Local TI QFND098T RGT0016C drawing 4222419/E July 2025 pp. 1&#x2013;3. TI family sheet pp. 6-9, 44 including order table dated 18-Sep-2026 in queue/301_600/evidence/464/family.pdf.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_battery_charger_vqfn_16_ep_texas_instruments_bq24075rgtr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `battery_charger` |
| 5 | `vqfn_16_ep` |
| 14 | `texas_instruments` |
| 15 | `bq24075rgtr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_battery_charger_vqfn_16_ep_texas_instruments_bq24075rgtr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_battery_charger_vqfn_16_ep_texas_instruments_bq24075rgtr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_battery_charger_vqfn_16_ep_texas_instruments_bq24075rgtr)



[Browse this category](../../navigation/electronic/ic/power_management/battery_charger/vqfn_16_ep/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).