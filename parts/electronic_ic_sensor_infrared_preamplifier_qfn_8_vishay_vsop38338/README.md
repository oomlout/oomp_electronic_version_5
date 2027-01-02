# Vishay VSOP38338 38 kHz AGC3 remote control preamplifier, QFN-8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/infrared_preamplifier/qfn_8/vishay/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8OHZNE`** or the three words **taxi silk tide**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify fitted frequency, D3 responsivity, input shielding and EP treatment. Board uses isolated THERMAL copper with two paste apertures. Manufacturer reference omits this land.
- **board evidence** — Rank 1025. Circuit Playground Express U1 VSOP383 package has 8 lands on 0.5 mm pitch plus floating 0.9 &#x00D7; 1.6 mm THERMAL. VS 2, OUT 3 to REMOTEIN, IN 7 to IR_ANALOGIN, grounds 6 and 8. Library says preamplifier rather than integrated photodiode. IN reaches D3 cathode and PA04, OUT reaches PA12, R8 100 &#x03A9; and C1 1 &#x00B5;F supply filter. Original 0.275 &#x00D7; 0.625 mm contacts at same centres with isolated centre pad. Adafruit 38 kHz design guide p. 4 supports the proposed frequency, exact fitted order unknown. https://learn.adafruit.com/infrared-transmit-and-receive-on-circuit-playground-express-in-c-plus-plus-2?view=all
- **dimensions** — 2.0 &#x00B1;0.1 mm square &#x00D7; 0.76 &#x00B1;0.05 mm high, 0.50 mm pitch. EP 1.60 &#x00B1;0.15 &#x00D7; 0.90 &#x00B1;0.15 mm.
- **land pattern** — Vishay p. 4 component-side pattern. Two rows on 1.95 mm centres (1.30 mm inner gap) with 0.35 &#x00D7; 0.65 mm pads. As drawn, no central copper or paste. Do not infer a ground connection for the unassigned exposed pad.
- **marking** — Vishay p. 4 top view shows 3338 above YWW with lower-left dot. Apply only the fixed 3338 example for this 38 kHz variant. Omit variable year and week.
- **model reference** — Vishay pp. 1, 4 photo and drawing. Resin tone, standoff, index recess and legend size illustrative.
- **orientation** — Top view pin 1 lower left. Contact numbers increase to the right along the lower edge. Exposed pad cut adjacent to pin 1.
- **package reference** — VSOP QFN-8. Vishay drawing 6.550-5314.01-4 issue 2. Pins 1, 4, 5 NC. No electrical function assigned to centre metal by manufacturer.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Vishay |
| OOMP ID | `electronic_ic_sensor_infrared_preamplifier_qfn_8_vishay_vsop38338` |
| Type | IC |
| Package / style | qfn 8 |
| Outline | 2.0 &#x00D7; 2.0 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Input | At least 2.3 mm&#x00B2; photodiode area recommended. Short, shielded path to IN 7. |
| Interface | 38 kHz AGC3 infrared preamplifier. Active low output with 33 k&#x03A9; internal pull-up. External PIN photodiode required. |
| Operating temperature | &#x2212;25 to +85 &#x00B0;C |
| Supply | 2.5&#x2013;5.5 V. 0.35 mA typical at 5 V and zero input current. |





## Engineering drawings


[![Vishay VSOP38338 38 kHz AGC3 remote control preamplifier, QFN-8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

VSOP38336 is the 36 kHz variant. Confirm current order and reel size before purchase.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 1.6 mm |
| Exposed Pad Width | 0.9 mm |
| Height | 0.76 mm |
| Length | 2.0 mm |
| Pitch | 0.5 mm |
| Terminal Length | 0.3 mm |
| Terminal Width | 0.25 mm |
| Width | 2.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `VSOP38338` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC | no_connect |
| 2 | VS | power_in |
| 3 | OUT | output |
| 4 | NC | no_connect |
| 5 | NC | no_connect |
| 6 | GND | power_in |
| 7 | IN | input |
| 8 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.farnell.com/datasheets/2050171.pdf#page=1)



Vishay 82443 Rev. 1.5 via Farnell. 38 kHz order VSOP38338 and external photodiode interface p. 1, ratings p. 2, package, marking and proposed layout p. 4. Adafruit Infrared Transmit and Receive on Circuit Playground Express in C++ p. 4 confirms 38 kHz demodulation.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_infrared_preamplifier_qfn_8_vishay_vsop38338)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `infrared_preamplifier` |
| 5 | `qfn_8` |
| 14 | `vishay` |
| 15 | `vsop38338` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_infrared_preamplifier_qfn_8_vishay_vsop38338.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_infrared_preamplifier_qfn_8_vishay_vsop38338.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_infrared_preamplifier_qfn_8_vishay_vsop38338)



[Browse this category](../../navigation/electronic/ic/sensor/infrared_preamplifier/qfn_8/vishay/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).