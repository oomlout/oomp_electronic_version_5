# Microchip MIC5205YM5-TR adjustable 150 mA low-noise LDO, SOT-23-5

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/linear_voltage_regulator_adjustable/sot_23_5/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9QZX7T`** or the three words **wheat approve tenant**.






## Drawing and model handoff

- **assembly** — R1 blank axial site parallels R3. Confirm population. R3 alone with R2 predicts about 1.98 V at VCCA. Check target, output ESR, start-up and heat. 5 V to 1.98 V at 150 mA dissipates about 0.45 W before quiescent losses, near the minimum-layout limit at 25 &#x00B0;C.
- **board evidence** — SparkFun Single Supply Logic Level Converter U3 VREG-12594. IN and EN tied to 5V. Pin 4 is labelled BP in EAGLE, routed as ADJ to N$11. R3 13 k&#x03A9; upper, R2 22 k&#x03A9; lower, C4 470 pF to ground. C7 10 &#x00B5;F on VCCA.
- **dimensions** — Drawing SOT23-5LD-PL-1 p. 14. Body 2.9 &#x00D7; 1.6 nominal, 2.8 lead span, height 1.1 &#x00B1;0.2, pitch 0.95.
- **land pattern** — Microchip suggests 0.66 &#x00D7; 1.02 at 2.60 row spacing. KiCad stock pads 0.60 &#x00D7; 1.325 at 2.275. EAGLE 0.55 &#x00D7; 1.20 on 2.6002. Remap by pin number after rotation.
- **marking** — C412820 photo shows KBAA with two leads down. Keep KBAA only. Page 13 gives a KBAA example and defines the variable NNN trace field.
- **model reference** — KiCad SOT-23-5 STEP matches nominal body length and overall span. Scale only Z from 1.55 to nominal 1.10 mm for display.
- **orientation** — Read KBAA with three leads up and pin 1 IN upper right, matching p. 14. Rotate 90&#x00B0; CCW for KiCad pad 1 upper left. Pin 4 ADJ requires feedback.
- **package reference** — M5 5 lead SOT-23, no exposed pad. Adjustable version, TR standard 3000 per reel.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_power_management_linear_voltage_regulator_adjustable_sot_23_5_microchip_mic5205ym5_tr` |
| Type | IC |
| Package / style | sot 23 5 |
| Outline | 2.9 &#x00D7; 1.6 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Dropout | 165 mV typical at 150 mA, 350 mV max over temperature |
| Enable | High enables, low or open shuts down |
| Input voltage | 2.5&#x2013;16 V subject to dropout and thermal limits |
| Junction temperature | &#x2212;40 to +125 &#x00B0;C |
| Output current | 150 mA subject to package dissipation |
| Output voltage | Adjustable, nominal 1.242 V &#x00D7; (1 + Rupper/Rlower) per Eq. 4-7 and Fig. 4-3 |





## Engineering drawings


[![Microchip MIC5205YM5-TR adjustable 150 mA low-noise LDO, SOT-23-5 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.1 mm |
| Lead Pitch | 0.95 mm |
| Length | 2.9 mm |
| Maximum Height | 1.3 mm |
| Overall Width Across Leads | 2.8 mm |
| Width | 1.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MIC5205YM5-TR` |
| JLCPCB | [`C412820`](https://jlcpcb.com/partdetail/C412820) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | IN | power_in |
| 2 | GND | power_in |
| 3 | EN | input |
| 4 | ADJ | input |
| 5 | OUT | power_out |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS20005785A pp. 3, 9&#x2013;14 and 17. Reused family sheet. LCSC C412820 exact adjustable order. TR reel orientation selected.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_linear_voltage_regulator_adjustable_sot_23_5_microchip_mic5205ym5_tr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `linear_voltage_regulator_adjustable` |
| 5 | `sot_23_5` |
| 14 | `microchip` |
| 15 | `mic5205ym5_tr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_linear_voltage_regulator_adjustable_sot_23_5_microchip_mic5205ym5_tr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_linear_voltage_regulator_adjustable_sot_23_5_microchip_mic5205ym5_tr.kicad_mod) |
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
| **Sot-23-5** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-23-5.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_linear_voltage_regulator_adjustable_sot_23_5_microchip_mic5205ym5_tr)



[Browse this category](../../navigation/electronic/ic/power_management/linear_voltage_regulator_adjustable/sot_23_5/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).