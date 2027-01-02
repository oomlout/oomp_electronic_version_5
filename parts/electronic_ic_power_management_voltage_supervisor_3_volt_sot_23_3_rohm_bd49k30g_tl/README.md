# ROHM BD49K30G-TL 3.0 V active-low CMOS supervisor, SSOP3-1

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/voltage_supervisor_3_volt/sot_23_3/rohm/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7WAYRE`** or the three words **skill cross zebra**.






## Drawing and model handoff

- **assembly** — Check wide land overlap and firmware interrupt timing before substitution. Push-pull output needs no pull-up. Do not share with another active driver.
- **board evidence** — SparkFun DEV-16832 OpenLog Artemis U1 IC-14809. Photo shows Dd, three leads. Pins 1 GND, 2 active-low POWER_LOSS to D3 without external pull-up, 3 +3V3. Matches CMOS 3 V detector. The E-series Dd has five leads. Original reel suffix inferred. See queue/601_1100/evidence/791.
- **dimensions** — Page 3 nominal 2.92 &#x00B1;0.1 body length, 1.6 &#x00B1;0.1 body width, 2.8 &#x00B1;0.15 lead span, 1.25 max height, paired leads 1.9 &#x00B1;0.1 apart. Length and width fields give display envelope.
- **land pattern** — KiCad SOT-23W pairs 1 and 2 at X &#x2212;1.2 and Y &#x00B1;0.95, 3 at X +1.2. Lands 1 &#x00D7; 0.7. Original SOT23-3 lands 0.8 &#x00D7; 0.9 at Y +1.0 and &#x2212;1.1 in reading view.
- **marking** — Rev.008 p. 5 Table 2 assigns Dd to BD49K30. Page 2 locates the code left of the lot. Preserve case and omit variable codes.
- **model reference** — KiCad SOT-23W 2.90 across leads and 2.98 long are within tolerance. Display height 1.15, lead profiles and KiCad index illustrative. Ordinary SOT-23 STEP span 2.5 too narrow.
- **orientation** — Reading view GND bottom left, VOUT bottom right, VDD above. Rotate clockwise 90&#x00B0; to KiCad with pin 1 upper left.
- **package reference** — ROHM SSOP3-1 (K/G), ground on pin 1. E/G is five pins. L/G moves ground to pin 3.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | ROHM |
| OOMP ID | `electronic_ic_power_management_voltage_supervisor_3_volt_sot_23_3_rohm_bd49k30g_tl` |
| Type | IC |
| Package / style | sot 23 3 |
| Outline | 2.92 &#x00B1;0.10 &#x00D7; 2.80 &#x00B1;0.15 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Operating temperature | &#x2212;40 to +105 &#x00B0;C |
| Output | Active low CMOS push-pull |
| Supply absolute max v | 10 |
| Threshold | 3.000 V falling, 2.970 to 3.030 V at 25 &#x00B0;C per Rev.008 p. 6. Disregard distributor 2.9 V field. |





## Engineering drawings


[![ROHM BD49K30G-TL 3.0 V active-low CMOS supervisor, SSOP3-1 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 1.6 mm |
| Height | 1.15 mm |
| Lead Pitch | 1.9 mm |
| Lead Width | 0.4 mm |
| Length | 2.98 mm |
| Maximum Height | 1.25 mm |
| Nominal Body Length | 2.92 mm |
| Nominal Lead Span | 2.8 mm |
| Width | 2.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BD49K30G-TL` |
| JLCPCB | [`C2066800`](https://jlcpcb.com/partdetail/C2066800) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | VOUT | output |
| 3 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ROHM BD48xxx/BD49xxx Rev.008 pp. 2&#x2013;3, 5&#x2013;6, 15. K and G select SSOP3 pin 1 ground, TL reel. Use wide SOT-23 geometry.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_voltage_supervisor_3_volt_sot_23_3_rohm_bd49k30g_tl)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `voltage_supervisor_3_volt` |
| 5 | `sot_23_3` |
| 14 | `rohm` |
| 15 | `bd49k30g_tl` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_voltage_supervisor_3_volt_sot_23_3_rohm_bd49k30g_tl.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_voltage_supervisor_3_volt_sot_23_3_rohm_bd49k30g_tl.kicad_mod) |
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
| **Sot-23w** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-23W.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_voltage_supervisor_3_volt_sot_23_3_rohm_bd49k30g_tl)



[Browse this category](../../navigation/electronic/ic/power_management/voltage_supervisor_3_volt/sot_23_3/rohm/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).