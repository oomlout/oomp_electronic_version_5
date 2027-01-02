# Texas Instruments DRV5053VAQDBZR bipolar linear Hall sensor, &#x2212;90 mV/mT, SOT-23

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/linear_hall_effect/sot_23/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1IZZJL`** or the three words **cheese dice sweet**.






## Drawing and model handoff

- **assembly** — Pin 1 to supply with &#x2265;10 nF ceramic bypass to pin 3. Check magnetic axis, polarity and ADC range before use.
- **board evidence** — Rank 24. All 64 sensors on the imaging tile have the DBZ signal sequence, 3.3 V supply and 2.1 mm row spacing. Rotate the legacy lands clockwise by 90&#x00B0; to match KiCad. SparkFun lists 64 DRV5053VA sensors at &#x2212;90 mV/mT at https://www.sparkfun.com/sparkfun-magnetic-imaging-tile-8x8.html . Commercial grade and reel size are catalogue selections.
- **dimensions** — Body 2.80&#x2013;3.04 &#x00D7; 1.20&#x2013;1.40 mm, height 1.12 mm maximum. Lead span 2.10&#x2013;2.64 mm.
- **land pattern** — KiCad SOT-23 at 0.95 mm pitch. TI p. 23 shows 1.30 &#x00D7; 0.60 mm lands with 2.10 mm row spacing.
- **marking** — TI package addendum p. 18 lists (+ALVA, 1M42) for DRV5053VAQDBZR. Show only 1M42 as one option. No extra factory, date or lot data. Orientation illustrative.
- **model reference** — KiCad SOT-23 envelope 2.50 &#x00D7; 3.00 mm. Scale height to DBZ limit 1.12 mm. Pin dot illustrative.
- **orientation** — Top view. With two leads at left, 1 upper left VCC, 2 lower left OUT, 3 right GND. Magnetic axis normal to the package.
- **package reference** — DBZ three-pin SOT-23 large reel of 3000. Commercial VAQ part. LPG has different numbering.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_sensor_linear_hall_effect_sot_23_texas_instruments_drv5053vaqdbzr` |
| Type | IC |
| Package / style | sot 23 |
| Outline | 2.80&#x2013;3.04 &#x00D7; 2.10&#x2013;2.64 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Bandwidth | 20 kHz typical |
| Operating temperature | &#x2212;40 to +125 &#x00B0;C |
| Output | Analog, 1.02 V typical at zero field, 0.2&#x2013;1.8 V typical saturation |
| Sensitivity | &#x2212;90 mV/mT typical at 3.3 V (&#x2212;140 to &#x2212;45) |
| Supply | 2.5&#x2013;38 V |
| Supply current | 2.7 mA typical at 25 &#x00B0;C |





## Engineering drawings


[![Texas Instruments DRV5053VAQDBZR bipolar linear Hall sensor, &#x2212;90 mV/mT, SOT-23 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.12 mm |
| Lead Span | 2.37 mm |
| Length | 2.92 mm |
| Terminal Pitch | 0.95 mm |
| Width | 1.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `DRV5053VAQDBZR` |
| JLCPCB | [`C962159`](https://jlcpcb.com/partdetail/C962159) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VCC | power_in |
| 2 | OUT | output |
| 3 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI DRV5053 ZHCSCR6D, February 2023 Chinese edition. DBZ pinout p. 3, operating ratings pp. 4&#x2013;6, field sign p. 9, package options and marking p. 18 (9 Nov 2025 addendum), DBZ0003A pp. 22&#x2013;24.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_linear_hall_effect_sot_23_texas_instruments_drv5053vaqdbzr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `linear_hall_effect` |
| 5 | `sot_23` |
| 14 | `texas_instruments` |
| 15 | `drv5053vaqdbzr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_linear_hall_effect_sot_23_texas_instruments_drv5053vaqdbzr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Hand-solder footprint** | — | [KICAD_MOD](data/kicad/hand_solder/electronic_ic_sensor_linear_hall_effect_sot_23_texas_instruments_drv5053vaqdbzr.kicad_mod) |
| **Hand-solder footprint drawing** | <img src="data/kicad/kicad_footprint_hand_solder.png" alt="Hand-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_hand_solder.svg) · [PNG](data/kicad/kicad_footprint_hand_solder.png) |
| **Hand-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_hand_solder_bare.png" alt="Hand-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_hand_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_hand_solder_bare.png) |
| **Hand-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_hand_solder_bare_square.png" alt="Hand-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_hand_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_hand_solder_bare_square.png) |
| **Hand-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_hand_solder_square.png" alt="Hand-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_hand_solder_square.svg) · [PNG](data/kicad/kicad_footprint_hand_solder_square.png) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_linear_hall_effect_sot_23_texas_instruments_drv5053vaqdbzr.kicad_mod) |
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
| **Sot-23** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-23.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_linear_hall_effect_sot_23_texas_instruments_drv5053vaqdbzr)



[Browse this category](../../navigation/electronic/ic/sensor/linear_hall_effect/sot_23/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).