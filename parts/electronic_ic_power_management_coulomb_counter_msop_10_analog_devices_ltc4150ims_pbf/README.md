# Analog Devices LTC4150IMS#PBF high-side coulomb counter MSOP-10

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/coulomb_counter/msop_10/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`U9H5OC`** or the three words **better forward history**.






## Drawing and model handoff

- **assembly** — Connect IN to battery and OUT to load or charger. Verify shunt range and polarity, 4.7 &#x00B5;F bypass and filter. Check SHDN and CLR dividers for higher logic voltage and INT auto-clear jumper.
- **board evidence** — SparkFun LTC4150 BoB U1 MSOP10. 1/8 OUT, 2 IN, 3/4 N$3/N$4, 5 N$9, 6 POL, 7 GND, 9 N$1, 10 INT. Pads 0.30 &#x00D7; 1.00 on 4.10 centres span 5.10, short of recommended 5.23. Check joints before use.
- **dimensions** — 05-08-1661 Rev E p. 12. Body 3.00 &#x00B1;0.102 square, 4.90 &#x00B1;0.152 overall, 1.10 maximum height, 0.50 pitch and 0.17&#x2013;0.27 lead width.
- **land pattern** — KiCad 0.35 &#x00D7; 1.50 lands on 4.20 centres. LTC suggests 0.305 &#x00B1;0.038 &#x00D7; 0.889 &#x00B1;0.127 on 0.50 pitch, minimum 5.23 overall. Check toe extension on existing copper.
- **marking** — LTQW per order table p. 2 for both C and I grades. DigiKey illustration confirms package only. Read with pin 1 lower left by convention. Actual text placement unverified. Omit lot and date.
- **model reference** — KiCad 3 &#x00D7; 3 MSOP-10 STEP at maximum height. No exposed pad.
- **orientation** — Top view p. 2. Pin 1 SENSE+ at upper left in KiCad, lower left on SparkFun footprint. INT across from SENSE+.
- **package reference** — MS 10-lead plastic MSOP without exposed pad. I grade #PBF selected as an option. Board and top code do not establish grade or packing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_power_management_coulomb_counter_msop_10_analog_devices_ltc4150ims_pbf` |
| Type | IC |
| Package / style | msop 10 |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 10 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Outputs | Open-drain INT and POL with pull-ups up to 9 V. POL low means discharge. |
| Sense | &#x00B1;50 mV full scale at 32.55 Hz/V nominal. Keep both inputs within 60 mV of VDD. |
| Supply | 2.7&#x2013;8.5 V |
| Temperature | &#x2212;40 to 85 &#x00B0;C I grade |





## Engineering drawings


[![Analog Devices LTC4150IMS#PBF high-side coulomb counter MSOP-10 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.1 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.0 mm |
| Overall Width Across Leads | 4.9 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LTC4150IMS#PBF` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SENSE+ | input |
| 2 | SENSE- | input |
| 3 | CF+ | passive |
| 4 | CF- | passive |
| 5 | ~{SHDN} | input |
| 6 | POL | open_collector |
| 7 | GND | power_in |
| 8 | VDD | power_in |
| 9 | ~{CLR} | input |
| 10 | ~{INT} | open_collector |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.analog.com/en/products/ltc4150.html)



Linear Technology LTC4150 Rev. C via Analog Devices pp. 1&#x2013;2, 5, 12. SparkFun LTC4150 BoB U1. DigiKey generic package illustration in queue/301_600/evidence/577/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_coulomb_counter_msop_10_analog_devices_ltc4150ims_pbf)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `coulomb_counter` |
| 5 | `msop_10` |
| 14 | `analog_devices` |
| 15 | `ltc4150ims_pbf` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_coulomb_counter_msop_10_analog_devices_ltc4150ims_pbf.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_coulomb_counter_msop_10_analog_devices_ltc4150ims_pbf.kicad_mod) |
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
| **Msop-10 3x3mm p0.5mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/MSOP-10_3x3mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_coulomb_counter_msop_10_analog_devices_ltc4150ims_pbf)



[Browse this category](../../navigation/electronic/ic/power_management/coulomb_counter/msop_10/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).