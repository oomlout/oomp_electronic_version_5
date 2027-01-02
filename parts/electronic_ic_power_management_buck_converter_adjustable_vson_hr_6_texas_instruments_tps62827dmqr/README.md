# Texas Instruments TPS62827DMQR adjustable 4 A buck converter, VSON-HR-6

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/buck_converter_adjustable/vson_hr_6/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4329MD`** or the three words **actual dune equip**.






## Drawing and model handoff

- **assembly** — Hold assembly. The 450 k&#x03A9; / 100 k&#x03A9; divider targets 3.3 V. Check EN drive and PG pull-up. Adafruit 4920-07.jpg shows R2 marked 64D (453 k&#x03A9;), R3 marked 01D (100 k&#x03A9;) and L1 marked R47 (consistent with 0.47 &#x00B5;H). Confirm actual revision and L1 order. See the rank 122 assembly photo in queue/project_candidates_2026_12_26/assembly_photos. The 2.2 &#x00B5;H SDER041H-2R2MS at L1 (rank 1032) differs from the 0.47 &#x00B5;H combinations in TI Table 8-4. Its lower listed current is 2.8 A. The IC rating does not establish 4 A board operation. Validate peak current, saturation, stability, temperature and input ripple before use.
- **board evidence** — Adafruit TPS62827 3.3 V Buck IC2 original TPS6282X VSON_6. EAGLE P$1&#x2013;6 correspond to EN, PGOOD, FB, GND, SW, VIN in order and board lands match TI. Title supports adjustable 4 A TPS62827 over fixed TPS6282533.
- **dimensions** — 1.50 &#x00B1;0.05 mm square. Height 0.80&#x2013;1.00 mm. Six unequal leads, no exposed centre pad.
- **land pattern** — TI p. 33 DMQ0006A top land layout. Three 0.60 &#x00D7; 0.25 mm pads at x &#x2212;0.65, three 1.00 &#x00D7; 0.20 mm pads at x +0.45. NSMD, R0.05, 0.50 mm pitch. Review mask clearance with fabricator.
- **marking** — TI p. 27 code EH for TPS62827DMQR. Typeface and placement illustrative. Exclude lot codes.
- **model reference** — Drawing model of DMQ0006A with asymmetric lead lengths and orientation dot. Use nominal height, approximate mould and toe details.
- **orientation** — Top view pin 1 EN upper left, PG and FB below. Long terminals 4 GND, 5 SW and 6 VIN run up right side. Mirror p. 3 bottom view.
- **package reference** — TI SLVSEF9I revised March 2024. Options, bottom view and functions p. 3, order and marking p. 27, DMQ0006A outline, lands and stencil pp. 32&#x2013;34.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_power_management_buck_converter_adjustable_vson_hr_6_texas_instruments_tps62827dmqr` |
| Type | IC |
| Package / style | vson hr 6 |
| Outline | 1.5 &#x00D7; 1.5 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Input voltage | 2.5 to 5.5 V (TPS62827x, TI section 6.3, p. 4) |
| Mode | PSM/PWM, active high enable, open-drain PG |
| Output current | 4 A maximum |
| Output voltage | 0.6 to 4 V adjustable |
| Switching frequency | 2.2 MHz |





## Engineering drawings


[![Texas Instruments TPS62827DMQR adjustable 4 A buck converter, VSON-HR-6 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.9 mm |
| Lead Pitch | 0.5 mm |
| Length | 1.5 mm |
| Maximum Height | 1 mm |
| Width | 1.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TPS62827DMQR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | EN | input |
| 2 | PG | open_collector |
| 3 | FB | input |
| 4 | GND | power_in |
| 5 | SW | power_out |
| 6 | VIN | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/TPS62827)



TI SLVSEF9I revised March 2024. Options, bottom view and functions p. 3, order and marking p. 27, DMQ0006A outline, lands and stencil pp. 32&#x2013;34.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_buck_converter_adjustable_vson_hr_6_texas_instruments_tps62827dmqr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `buck_converter_adjustable` |
| 5 | `vson_hr_6` |
| 14 | `texas_instruments` |
| 15 | `tps62827dmqr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_buck_converter_adjustable_vson_hr_6_texas_instruments_tps62827dmqr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_buck_converter_adjustable_vson_hr_6_texas_instruments_tps62827dmqr.kicad_mod) |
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
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_buck_converter_adjustable_vson_hr_6_texas_instruments_tps62827dmqr)



[Browse this category](../../navigation/electronic/ic/power_management/buck_converter_adjustable/vson_hr_6/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).