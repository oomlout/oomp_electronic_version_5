# RECOM RFB-0505S isolated 5 V to 5 V 200 mA DC/DC converter, SIP7

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/dc_dc_converter/5_volt/200_milliamp/recom_power/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6WO3BO`** or the three words **rain distance stairs**.






## Drawing and model handoff

- **assembly** — Hold assembly pending verification of U1 marked MAX3485CSA in design against unregulated 5 V output, particularly at light load. Confirm installed transceiver and rail limits. Functional insulation only.
- **board evidence** — SparkFun ESP32 Thing Plus DMX to LED Shield U6 IC-14143. 1/2 across 5V and GND with C1 4.7 &#x00B5;F. 4/6 GND-ISO and VCC-ISO with C2 100 nF. U1 pin 8 tied to VCC-ISO.
- **dimensions** — 19.6 &#x00D7; 6.0 &#x00D7; 10.2 mm body including 0.50 feet. Leads 4.10 long from seating plane, 0.51 &#x00D7; 0.25. Pin 1 at 2.0 from left and 1.27 from rear.
- **land pattern** — Top view p. 4 with 1.00 mm holes at 0, 2.54, 7.62 and 12.70 relative to pin 1. SparkFun matches including row 1.73 mm above centre and 1.50 lands. Check isolation clearance.
- **marking** — TME source_photo shows RFB-0505S above I/P: 5V and O/P: 5V 200mA. Model front lettering, DC symbols and dot directly in geometry. Omit date, certification symbols and logo. Farnell image is generic.
- **model reference** — RECOM p. 4 nominal case and four flat leads. SparkFun DEV-15110 photo confirms black case. Potting depth, radii and printed typeface illustrative.
- **orientation** — Front marking faces viewer with leads down. Left to right 1 +Vin, 2 &#x2212;Vin, 4 &#x2212;Vout, 6 +Vout. Top view row above centre. Keep returns isolated.
- **package reference** — RECOM RFB single-output SIP7 with four fitted leads 1, 2, 4 and 6. Insulating case, epoxy fill.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | RECOM Power |
| OOMP ID | `electronic_module_dc_dc_converter_5_volt_200_milliamp_recom_power_rfb_0505s` |
| Type | Module |
| Package / style | dc dc converter |
| Outline | 19.6 &#x00D7; 6.0 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Efficiency | 80% typical at full load |
| Input voltage | 4.5 to 5.5 V DC |
| Isolation | Functional, 1 kV DC test for 1 second |
| Minimum load | Below 10% specifications may not be met |
| Output current | 200 mA |
| Output voltage | 5 V DC nominal, unregulated |
| Power | 1 W |





## Engineering drawings


[![RECOM RFB-0505S isolated 5 V to 5 V 200 mA DC/DC converter, SIP7 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 10.2 mm |
| Drill | 1.0 mm |
| Height | 14.3 mm |
| Lead Length | 4.1 mm |
| Lead Pitch | 2.54 mm |
| Lead Thickness | 0.25 mm |
| Lead Width | 0.51 mm |
| Length | 19.6 mm |
| Width | 6.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RFB-0505S` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | +Vin | power_in |
| 2 | -Vin | power_in |
| 4 | -Vout | power_out |
| 6 | +Vout | power_out |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://uk.farnell.com/recom-power/rfb-0505s/dc-dc-converter-5v-0-2a/dp/3255676)



RECOM RFB rev. 1/2018 pp. 1&#x2013;2, 4. Drawing linked in SparkFun EAGLE package. Farnell 3255676 uses family artwork. TME exact photo confirms front lettering and pin index.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_dc_dc_converter_5_volt_200_milliamp_recom_power_rfb_0505s)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `dc_dc_converter` |
| 4 | `5_volt` |
| 5 | `200_milliamp` |
| 14 | `recom_power` |
| 15 | `rfb_0505s` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_dc_dc_converter_5_volt_200_milliamp_recom_power_rfb_0505s.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_dc_dc_converter_5_volt_200_milliamp_recom_power_rfb_0505s.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_dc_dc_converter_5_volt_200_milliamp_recom_power_rfb_0505s)



[Browse this category](../../navigation/electronic/module/dc_dc_converter/5_volt/200_milliamp/recom_power/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).