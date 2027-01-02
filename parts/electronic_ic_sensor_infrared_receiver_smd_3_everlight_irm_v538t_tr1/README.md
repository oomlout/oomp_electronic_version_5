# Everlight IRM-V538T/TR1 38 kHz side-view infrared remote receiver

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/infrared_receiver/smd_3/everlight/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7A3L8G`** or the three words **ritual runway boat**.






## Drawing and model handoff

- **assembly** — Hold for tab grounding and paste check. Board MT on GND but Everlight specifies only three electrical pins. Confirm suffix, optical clearance and protocol burst length.
- **board evidence** — Adafruit 5939 O2 IRM-V5 matches pitch, OUT to OUTH selector SW1 and JP3.1, VS to N$4 filtered with R4/C1 shared with O1. Board lands 1 &#x00D7; 0.8 and 1.2 &#x00D7; 1.7 tab 2.6 apart.
- **dimensions** — 5.3 &#x00D7; 3.8 &#x00D7; 2.65 mm overall, optical axis 1.1 above base. Default tolerance &#x00B1;0.3 mm.
- **land pattern** — Page 7 suggested 0.70 &#x00D7; 0.90 on 1.70 centres, tab 1.40 &#x00D7; 1.20 at X +1.68. Y separation 1.60 edge gap + 0.45 + 0.60 = 2.65.
- **marking** — No fixed legend visible in family photograph p.1 or 5939 board view. Omit text.
- **model reference** — Black optical filter, offset spherical lens and folded metallic shield per pp.1,7. Curvature, feet, sheet gauge and side clips estimated.
- **orientation** — Lens faces top of PCB plan, OUT at lower right. Facing lens directly with shield uppermost, pins 1 OUT, 2 VCC, 3 GND left to right.
- **package reference** — Everlight IRM-V5XXT/TR1 p.7. Three terminals plus separate mechanical shield lug. MT is local naming.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Everlight |
| OOMP ID | `electronic_ic_sensor_infrared_receiver_smd_3_everlight_irm_v538t_tr1` |
| Type | IC |
| Package / style | smd 3 |
| Outline | 5.3 &#x00D7; 3.8 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Carrier frequency khz | 38 |
| Half angle deg | 45 |
| Minimum range m | 8 on axis per test conditions p.3 |
| Operating temperature c | -20 to +80 |
| Output | Demodulated, active low with internal pull-up |
| Peak wavelength nm | 940 |
| Supply current | 1.0 mA typical, 1.2 mA max at 3 V, idle |
| Supply voltage v | 2.7&#x2013;5.5 |





## Engineering drawings


[![Everlight IRM-V538T/TR1 38 kHz side-view infrared remote receiver A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Depth | 2.4 mm |
| Height | 2.65 mm |
| Length | 5.3 mm |
| Lens Axis Height | 1.1 mm |
| Pitch | 1.7 mm |
| Width | 3.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `IRM-V538T/TR1` |
| JLCPCB | [`C5656560`](https://jlcpcb.com/partdetail/C5656560) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OUT | output |
| 2 | VCC | power_in |
| 3 | GND | power_in |
| MT | MT | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Everlight DMO-0000382 rev 3 (3 March 2015), pp. 1&#x2013;3 and 7. Family photo p.1. Adafruit 5939 specifies 38 kHz and 3&#x2013;5 V. C5656560 out of stock at review.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_infrared_receiver_smd_3_everlight_irm_v538t_tr1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `infrared_receiver` |
| 5 | `smd_3` |
| 14 | `everlight` |
| 15 | `irm_v538t_tr1` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_infrared_receiver_smd_3_everlight_irm_v538t_tr1.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_infrared_receiver_smd_3_everlight_irm_v538t_tr1.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_infrared_receiver_smd_3_everlight_irm_v538t_tr1)



[Browse this category](../../navigation/electronic/ic/sensor/infrared_receiver/smd_3/everlight/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).