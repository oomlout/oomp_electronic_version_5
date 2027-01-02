# Texas Instruments BQ27441DRZR-G1A single-cell 4.2 V Li-ion fuel gauge, VSON-12

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/battery_fuel_gauge/vson_12_ep/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4QF4FR`** or the three words **junk observe spare**.






## Drawing and model handoff

- **assembly** — Kelvin route R11. VDD5 internal regulator output only. Review JP13, TS sharing, pullups, BAT bypass and fill, plug or tent vias under paste. Verify CHEM_ID.
- **board evidence** — https://www.sparkfun.com/sparkfun-battery-babysitter-lipo-battery-manager.html confirms G1A. U2 SDA/SCL, GND3, 4/9/11 open, C4 0.47u on 5, BAT6 and SRP8 on battery side of R11 10mOhm, SRN7 charger side, BIN10 TS, GPOUT12. Confirm assembly and reel.
- **dimensions** — 4.00 x 2.50 x 0.80&#x2013;1.00 mm with 0.40 pitch. STEP 0.92.
- **land pattern** — KiCad per p. 26, 0.60 x 0.20 pads 3.80 apart. Ground 13 main 2.45 x 1.95 plus four tabs and five vias. Source 0.85 x 0.20 at 3.95, 1.95 square EP plus four tabs grounded. Review stencil and vias.
- **marking** — Package option table p. 21 BQ27 over 441A only. No production codes.
- **model reference** — KiCad S-PDSO-N12. Pin dot and exposed terminal profiles illustrative.
- **orientation** — SDA pin 1 upper left. Two lines upright for display. Check ink orientation on lot.
- **package reference** — DRZ0012A. G1B 4.30&#x2013;4.35 V is incompatible with G1A chemistry.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_power_management_battery_fuel_gauge_vson_12_ep_texas_instruments_bq27441drzr_g1a` |
| Type | IC |
| Package / style | vson 12 ep |
| Outline | 4.0 &#x00D7; 2.5 mm |
| Documented pins | 13 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Cell | LiCoO2 4.2 V maximum charge, CHEM_ID 0x0128, DM_CODE 0x48 |
| Finish | NiPdAu |
| Moisture | MSL 2 |
| Pullup voltage | 1.62&#x2013;3.6 V |
| Sense | High side 10 mOhm 1% |
| Temperature | -40 to +85 C |





## Engineering drawings


[![Texas Instruments BQ27441DRZR-G1A single-cell 4.2 V Li-ion fuel gauge, VSON-12 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.45 mm |
| Exposed Pad Width | 1.95 mm |
| Height | 0.92 mm |
| Lead Pitch | 0.4 mm |
| Length | 4.0 mm |
| Width | 2.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BQ27441DRZR-G1A` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SDA | bidirectional |
| 2 | SCL | bidirectional |
| 3 | VSS | power_in |
| 4 | NC | no_connect |
| 5 | VDD | power_out |
| 6 | BAT | power_in |
| 7 | SRN | input |
| 8 | SRP | input |
| 9 | NC | no_connect |
| 10 | BIN | input |
| 11 | NC | no_connect |
| 12 | GPOUT | output |
| 13 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/BQ27441-G1)



TI SLUSBH1C pp. 3&#x2013;5, 21, 25&#x2013;27. 10-Nov-2025 order table. DRZR large reel 3000.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_battery_fuel_gauge_vson_12_ep_texas_instruments_bq27441drzr_g1a)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `battery_fuel_gauge` |
| 5 | `vson_12_ep` |
| 14 | `texas_instruments` |
| 15 | `bq27441drzr_g1a` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_battery_fuel_gauge_vson_12_ep_texas_instruments_bq27441drzr_g1a.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_battery_fuel_gauge_vson_12_ep_texas_instruments_bq27441drzr_g1a.kicad_mod) |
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
| **Texas s-pdso-n12** | — | [STEP](data/kicad_models/Package_SON.3dshapes/Texas_S-PDSO-N12.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_battery_fuel_gauge_vson_12_ep_texas_instruments_bq27441drzr_g1a)



[Browse this category](../../navigation/electronic/ic/power_management/battery_fuel_gauge/vson_12_ep/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).