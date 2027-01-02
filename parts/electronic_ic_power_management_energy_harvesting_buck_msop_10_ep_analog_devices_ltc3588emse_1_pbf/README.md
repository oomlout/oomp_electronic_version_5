# Analog Devices LTC3588EMSE-1#PBF piezoelectric energy harvesting buck regulator MSOP-10 EP

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/energy_harvesting_buck/msop_10_ep/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8EK0XT`** or the three words **student check hungry**.






## Drawing and model handoff

- **assembly** — Solder EP to ground with thermal vias. EN is driven by PGOOD. Do not drive it externally. Fit 1 &#x00B5;F CAP&#x2013;VIN, 4.7 &#x00B5;F VIN2&#x2013;GND and 10 &#x00B5;H or larger SW&#x2013;VOUT. Verify external VIN storage capacitor, shunt limits and D0/D1 straps.
- **board evidence** — SparkFun Energy Harvester U1 MSOP-10-GNDPAD. 1/2 PZ1/PZ2, 3 N$2, 4 VIN, 5 N$6, 6 VCC sense, 7 VIN2, 8/9 D1/D0 and 10 EN. GND maps to 11. Host pads 0.305 &#x00D7; 0.889 on 4.219 centres, central ground 2.794 &#x00D7; 2.083 in board orientation. Check larger centre copper.
- **dimensions** — 05-08-1664 Rev I on p. 18. Body 3.00 &#x00B1;0.102 square, 4.90 &#x00B1;0.152 span, height 1.10 maximum, 0.50 pitch, 0.17&#x2013;0.27 lead width, 1.68 &#x00D7; 1.88 EP in KiCad orientation.
- **land pattern** — KiCad uses 0.30 &#x00D7; 1.45 lands on 4.30 centres. MSE drawing suggests 0.305 &#x00D7; 0.889 on 0.50 pitch with at least 5.10 overall span. EP matches drawing. Check paste and thermal vias.
- **marking** — LTFKX per order table p. 2 and C107865 front. First line along lead rows, lower-left index when read. Omit manufacturing line and e3. The I grade has the same top code.
- **model reference** — KiCad MSOP-10 STEP with 1.68 &#x00D7; 1.88 exposed pad. Nominal display height 0.95 within the maximum. Thermal vias and stencil are board details.
- **orientation** — Top view with pin 1 PZ1 upper left on p. 2 and in KiCad. Pin 1 is lower left on the board footprint. Ground via pad 11.
- **package reference** — LTC3588-1 MSE exposed pad. SparkFun links 35881fc.pdf for this board. Selected E grade #PBF as an exact catalogue option. Board name and marking do not distinguish temperature grade or packing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_power_management_energy_harvesting_buck_msop_10_ep_analog_devices_ltc3588emse_1_pbf` |
| Type | IC |
| Package / style | msop 10 ep |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 11 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Control | D1/D0 select voltage. PGOOD is a status output high above 92% of target. |
| Input | Piezo AC bridge PZ1/PZ2 or DC via VIN. 2.7&#x2013;20 V operating range subject to UVLO and shunt current. Low impedance VIN absolute maximum 18 V. |
| Output | Selectable 1.8, 2.5, 3.3 or 3.6 V. Up to 100 mA when source energy permits. |
| Temperature | E grade guaranteed 0 to 85 &#x00B0;C junction per note 2. See datasheet for extended limits. |





## Engineering drawings


[![Analog Devices LTC3588EMSE-1#PBF piezoelectric energy harvesting buck regulator MSOP-10 EP A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.95 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.0 mm |
| Maximum Height | 1.1 mm |
| Overall Width Across Leads | 4.9 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LTC3588EMSE-1#PBF` |
| JLCPCB | [`C107865`](https://jlcpcb.com/partdetail/C107865) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PZ1 | passive |
| 2 | PZ2 | passive |
| 3 | CAP | passive |
| 4 | VIN | power_in |
| 5 | SW | output |
| 6 | VOUT | input |
| 7 | VIN2 | passive |
| 8 | D1 | input |
| 9 | D0 | input |
| 10 | PGOOD | output |
| 11 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Linear Technology LTC3588-1 Rev. C pp. 1&#x2013;3, 7&#x2013;10 and 18 via Analog Devices. SparkFun energy_harvester-v12 schematic and LCSC C107865 photo in queue/301_600/evidence/576/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_energy_harvesting_buck_msop_10_ep_analog_devices_ltc3588emse_1_pbf)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `energy_harvesting_buck` |
| 5 | `msop_10_ep` |
| 14 | `analog_devices` |
| 15 | `ltc3588emse_1_pbf` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_energy_harvesting_buck_msop_10_ep_analog_devices_ltc3588emse_1_pbf.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_energy_harvesting_buck_msop_10_ep_analog_devices_ltc3588emse_1_pbf.kicad_mod) |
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
| **Msop-10-1ep 3x3mm p0.5mm ep1.68x1.88mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/MSOP-10-1EP_3x3mm_P0.5mm_EP1.68x1.88mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_energy_harvesting_buck_msop_10_ep_analog_devices_ltc3588emse_1_pbf)



[Browse this category](../../navigation/electronic/ic/power_management/energy_harvesting_buck/msop_10_ep/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).