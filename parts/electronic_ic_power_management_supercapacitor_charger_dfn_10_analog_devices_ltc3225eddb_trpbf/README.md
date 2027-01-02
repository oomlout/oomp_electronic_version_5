# Analog Devices LTC3225EDDB#TRPBF 150 mA dual supercapacitor charger, DDB DFN-10

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/supercapacitor_charger/dfn_10/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1PN8HZ`** or the three words **cloud blade false**.






## Drawing and model handoff

- **assembly** — Assembly hold pending review of C5 and C6 rated 1 F 2.7 V each against p. 2 maximum 2.75 V per cell. Confirm effective local VIN bypass above 2.2 &#x00B5;F and JP1 setting. Solder pins 8 and 11 to low impedance ground.
- **board evidence** — Artemis Global Tracker U2. VIN and VSEL at 3.3 V for 5.3 V. C3 1 &#x00B5;F across 1&#x2013;2. CX joins C5 and C6. SHDN D27 with R5 pulldown, PGOOD D28 with R8 pullup. JP1 selects R7 30.1 k&#x03A9; about 60 mA or R6 12 k&#x03A9; about 150 mA.
- **dimensions** — Body 3.00 &#x00B1;0.10 &#x00D7; 2.00 &#x00B1;0.10. Height 0.75 &#x00B1;0.05 plus standoff 0&#x2013;0.05. Pitch 0.50. EP 0.64 &#x00D7; 2.39.
- **land pattern** — Recommended 0.70 &#x00D7; 0.25 on 1.85 rows as KiCad. EP length 2.40 vs drawing 2.39. Board lands 0.7112 &#x00D7; 0.254 on 1.8796 rows with rounded Y positions &#x00B1;0.9906 and &#x00B1;0.508. EP 0.635 &#x00D7; 2.3876.
- **marking** — LCYR per p. 2 and C462634 closeup. Rotate label clockwise with pin-one bar at upper left. Omit variable line.
- **model reference** — KiCad DDB-compatible DFN. Measured 2.00 &#x00D7; 2.98 &#x00D7; 0.77 within limits. Body length records model value. Mark position approximate.
- **orientation** — Top view pin 1 C+ upper left and pin 10 COUT upper right. EP11 joins GND8.
- **package reference** — DDB package p. 12, top pin map p. 2. Ten edge leads and ground pad 11.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_power_management_supercapacitor_charger_dfn_10_analog_devices_ltc3225eddb_trpbf` |
| Type | IC |
| Package / style | dfn 10 |
| Outline | 2.98 &#x00D7; 2.0 mm |
| Documented pins | 11 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Charging | Up to 150 mA. Matched capacitors give IOUT in A about 1800 divided by RPROG in ohms. |
| Control | SHDN low disables. PGOOD open drain releases near regulation and in shutdown. |
| Output | 5.3 V typical with VSEL high, 4.8 V low. Internal feedback balances CX to COUT/2. |
| Supply voltage | VSEL high 3 to 5.5 V, low 2.8 to 5.5 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Analog Devices LTC3225EDDB#TRPBF 150 mA dual supercapacitor charger, DDB DFN-10 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.39 mm |
| Exposed Pad Width | 0.64 mm |
| Height | 0.77 mm |
| Lead Pitch | 0.5 mm |
| Length | 2.98 mm |
| Maximum Height | 0.85 mm |
| Nominal Body Height | 0.75 mm |
| Nominal Length | 3.0 mm |
| Width | 2.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LTC3225EDDB#TRPBF` |
| JLCPCB | [`C462634`](https://jlcpcb.com/partdetail/C462634) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | C+ | passive |
| 2 | C- | passive |
| 3 | CX | bidirectional |
| 4 | ~{SHDN} | input |
| 5 | PGOOD | open_collector |
| 6 | VSEL | input |
| 7 | PROG | passive |
| 8 | GND | power_in |
| 9 | VIN | power_in |
| 10 | COUT | power_out |
| 11 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Linear Technology 3225fb pp. 2, 5&#x2013;6, 8 and 12 from Analog Devices. Board LTC3225EDDB. Full reel order and LCYR match C462634. The -1 voltage option carries LFFS.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_supercapacitor_charger_dfn_10_analog_devices_ltc3225eddb_trpbf)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `supercapacitor_charger` |
| 5 | `dfn_10` |
| 14 | `analog_devices` |
| 15 | `ltc3225eddb_trpbf` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_supercapacitor_charger_dfn_10_analog_devices_ltc3225eddb_trpbf.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_supercapacitor_charger_dfn_10_analog_devices_ltc3225eddb_trpbf.kicad_mod) |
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
| **Dfn-10-1ep 2x3mm p0.5mm ep0.64x2.4mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/DFN-10-1EP_2x3mm_P0.5mm_EP0.64x2.4mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_supercapacitor_charger_dfn_10_analog_devices_ltc3225eddb_trpbf)



[Browse this category](../../navigation/electronic/ic/power_management/supercapacitor_charger/dfn_10/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).