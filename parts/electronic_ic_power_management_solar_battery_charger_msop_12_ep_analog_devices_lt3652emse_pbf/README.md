# Analog Devices LT3652EMSE#PBF solar input battery charger, MSOP-12 with exposed ground

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/solar_battery_charger/msop_12_ep/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4CIZHQ`** or the three words **hunt jump gasp**.






## Drawing and model handoff

- **assembly** — Check battery chemistry, float divider, charge current, timer, NTC, startup input margin and panel operating point. VIN must exceed float by at least 3.3 V at startup and 0.75 V in operation with adequate bootstrap margin. R1 at 0.22 ohm sets about 455 mA. Check R6 compensation before relying on the 4.005 V nominal divider setting. BAT monitors battery voltage despite the KiCad output type. Review thermal path and switch routing before assembly.
- **board evidence** — SparkFun Sunny Buddy U1 LT3652 MSOP-12_GND. All thirteen connections agree including VIN strapped to SHDN, VIN_REG at SET, status outputs on 4/5, BAT 9, SENSE 10, BOOST 11, SW 12 and GND 13. Grade is unspecified.
- **dimensions** — MSE12 4.039 &#x00D7; 3 mm nominal, 4.9 mm lead span, 1.10 mm maximum mounted height. The KiCad model is 0.95 mm tall.
- **land pattern** — KiCad and manufacturer EP 1.651 &#x00D7; 2.845 mm, 0.65 mm pitch. Source board EP rotated 90 degrees with normalized dimensions matching. Board leads 0.889 &#x00D7; 0.42 mm on 4.20 mm centres.
- **marking** — LT3652 order table p. 2 specifies 3652 on EMSE. Omit secondary trace codes. Pin 1 lower left for display.
- **model reference** — KiCad MSOP-12-1EP_3x4.039mm_P0.65mm_EP1.651x2.845mm. Nominal display shape with schematic mould details. Typography and placement illustrative.
- **orientation** — VIN pin 1 upper left, SW pin 12 upper right. Exposed ground 13 must be soldered.
- **package reference** — Linear Technology LT3652 3652fe. Order and mark p. 2, limits pp. 3&#x2013;5, pins pp. 7&#x2013;8, MSE12 outline p. 24.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_power_management_solar_battery_charger_msop_12_ep_analog_devices_lt3652emse_pbf` |
| Type | IC |
| Package / style | msop 12 ep |
| Outline | 4.039 &#x00D7; 3 mm |
| Documented pins | 13 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Charge current | Externally set up to 2 A |
| Float voltage | Up to 14.4 V, 3.3 V feedback reference |
| Input voltage | 4.95 to 32 V operating, check startup headroom separately |
| Temperature | &#x2212;40 to +125 &#x00B0;C junction, apply E-grade test conditions |





## Engineering drawings


[![Analog Devices LT3652EMSE#PBF solar input battery charger, MSOP-12 with exposed ground A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.845 mm |
| Exposed Pad Width | 1.651 mm |
| Height | 0.95 mm |
| Lead Pitch | 0.65 mm |
| Length | 4.039 mm |
| Maximum Height | 1.1 mm |
| Overall Width Across Leads | 4.9 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LT3652EMSE#PBF` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VIN | power_in |
| 2 | VIN_REG | input |
| 3 | nSHDN | input |
| 4 | nCHRG | open_collector |
| 5 | nFAULT | open_collector |
| 6 | TIMER | output |
| 7 | VFB | input |
| 8 | NTC | input |
| 9 | BAT | output |
| 10 | SENSE | input |
| 11 | BOOST | input |
| 12 | SW | output |
| 13 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.analog.com/en/products/lt3652.html)



Linear Technology LT3652 3652fe. Order and mark p. 2, limits pp. 3&#x2013;5, pins pp. 7&#x2013;8, MSE12 outline p. 24.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_solar_battery_charger_msop_12_ep_analog_devices_lt3652emse_pbf)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `solar_battery_charger` |
| 5 | `msop_12_ep` |
| 14 | `analog_devices` |
| 15 | `lt3652emse_pbf` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_solar_battery_charger_msop_12_ep_analog_devices_lt3652emse_pbf.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_solar_battery_charger_msop_12_ep_analog_devices_lt3652emse_pbf.kicad_mod) |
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
| **Msop-12-1ep 3x4.039mm p0.65mm ep1.651x2.845mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/MSOP-12-1EP_3x4.039mm_P0.65mm_EP1.651x2.845mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_solar_battery_charger_msop_12_ep_analog_devices_lt3652emse_pbf)



[Browse this category](../../navigation/electronic/ic/power_management/solar_battery_charger/msop_12_ep/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).