# Everlight IRM-H638T/TR2 38 kHz top-view infrared remote receiver

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/infrared_receiver/smd_4/everlight/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`20OIWJ`** or the three words **crisp vanish autumn**.






## Drawing and model handoff

- **assembly** — Verify 38 kHz protocol, optical access, RC supply filter near Vcc per p. 2 and paste coverage before substitution. Check pin 1 and corrected orientation.
- **board evidence** — Five Adafruit O1 sites use IRM-H6XXT with GND/GND/OUT/supply. All use 0.7 &#x00D7; 1.4 pads centred at X &#x00B1;1.27 Y &#x00B1;2.90, smaller and closer together. No exact suffix in board values.
- **dimensions** — Rotate p. 6 into KiCad frame. Body 4 &#x00D7; 5 &#x00B1;0.2, base height 2.5 &#x00B1;0.2, overall height 4 &#x00B1;0.3, span 7 &#x00B1;0.3. Lens 3.4 &#x00D7; 3 ref, centre 3.38 from bottom. Feet 0.50 &#x00B1;0.1 wide.
- **land pattern** — KiCad default roundrect 1.50 &#x00D7; 1.10 centred at X &#x00B1;3.15 Y &#x00B1;1.27. Matches p. 6 suggestions with 4.80 and 1.44 inner gaps.
- **marking** — C91447 images show differing four-character legends on the flat strip below the lens. No invariant order marking established. Omit changing codes.
- **model reference** — Dark glossy IR-filter epoxy, offset lens and formed leads per p. 6 and C91447 photos. Dome curvature, mould draft and lead radii illustrative. Installed KiCad lacks the referenced STEP.
- **orientation** — Lens toward top in KiCad. Pin 1 upper left, 2 lower left, 3 lower right, 4 upper right per p. 1. Rotate clockwise 90&#x00B0; to align with EAGLE local coordinates.
- **package reference** — Everlight IRM-H6xxT top-facing epoxy receiver. H638T/TR2 is the 38 kHz entry on p. 2. Do not substitute a side-view variant.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Everlight |
| OOMP ID | `electronic_ic_sensor_infrared_receiver_smd_4_everlight_irm_h638t_tr2` |
| Type | IC |
| Package / style | smd 4 |
| Outline | 7.0 &#x00D7; 5.0 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Carrier frequency khz | 38 |
| Half angle deg | 45 |
| Operating temperature | &#x2212;20 to +80 &#x00B0;C |
| Peak wavelength nm | 940 |
| Protocols | NEC, RC5, Sony 12-bit and others per p. 7. No continuous code. |
| Supply current | 0.4 mA typical, 0.7 mA maximum at 3 V without signal |
| Supply voltage v | 2.7&#x2013;5.5 |





## Engineering drawings


[![Everlight IRM-H638T/TR2 38 kHz top-view infrared remote receiver A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 2.5 mm |
| Body Length | 4.0 mm |
| Height | 4.0 mm |
| Lead Thickness | 0.2 mm |
| Lead Width | 0.5 mm |
| Length | 7.0 mm |
| Lens Offset | 0.88 mm |
| Lens Radius | 1.5 mm |
| Pitch | 2.54 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `IRM-H638T/TR2` |
| JLCPCB | [`C91447`](https://jlcpcb.com/partdetail/C91447) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | GND | passive |
| 3 | OUT | output |
| 4 | Vcc | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Everlight DMO-0000008 rev 3 pp. 1&#x2013;3, 6&#x2013;7. Exact order on p. 2, package and solder pads on p. 6. LCSC C91447 front and overhead images under queue/601_1100/evidence/618/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_infrared_receiver_smd_4_everlight_irm_h638t_tr2)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `infrared_receiver` |
| 5 | `smd_4` |
| 14 | `everlight` |
| 15 | `irm_h638t_tr2` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_infrared_receiver_smd_4_everlight_irm_h638t_tr2.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_infrared_receiver_smd_4_everlight_irm_h638t_tr2.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_infrared_receiver_smd_4_everlight_irm_h638t_tr2)



[Browse this category](../../navigation/electronic/ic/sensor/infrared_receiver/smd_4/everlight/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).