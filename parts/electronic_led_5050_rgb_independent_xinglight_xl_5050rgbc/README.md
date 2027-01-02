# XINGLIGHT XL-5050RGBC discrete 5050 RGB LED with independent channels

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/led/5050/rgb/independent/xinglight/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6YZ67L`** or the three words **razor good short**.






## Drawing and model handoff

- **assembly** — Alternate only. Align by polarity and net, not EAGLE chamfer (upper left versus lower right). Check optical output, current, solder wetting and height (1.6 versus EAGLE comment 2.6) on first assembly.
- **board evidence** — LP55231 LED1&#x2013;3. Original pads 1&#x2013;6 correspond to XINGLIGHT 4,5,6,1,2,3. Left GRB outputs feed anodes, right cathodes tied through defeat jumper to GND. Original 2 &#x00D7; 1.1 lands on 4.8 centres, pitch 1.7.
- **dimensions** — Page 9. Body 5 square, lead span 5.4, overall height 1.6. Terminal width 0.9, outer span 4.1, pitch 1.6. Terminal length 1.0 from underside gap 3.4.
- **land pattern** — Manufacturer p.9 recommended 1.3 &#x00D7; 1.2 lands, total 5.7 by 4.6, pitch 1.7 and column centres 4.4. Lead pitch differs from land pitch.
- **marking** — No visible lettering on C2843868 image. Preserve the corner bevel.
- **model reference** — Pale housing and circular optical well. Approximate taper, bend radii, aperture, translucent fill and internal leadframe. Omit unverified die details.
- **orientation** — Top view clipped pin 1 corner lower right. Green 4+ 3&#x2212;, red 5+ 2&#x2212;, blue 6+ 1&#x2212;.
- **package reference** — XL-5050RGBC individual GRB pairs and six wraparound contacts. Exact order candidate, original source order unknown.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | XINGLIGHT |
| OOMP ID | `electronic_led_5050_rgb_independent_xinglight_xl_5050rgbc` |
| Type | LED |
| Package / style | 5050 |
| Outline | 5.4 &#x00D7; 5.0 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Dominant wavelength | R 620&#x2013;630 nm, G 515&#x2013;530 nm, B 460&#x2013;470 nm |
| Forward voltage | At 20 mA, R 1.9&#x2013;2.3 V, G and B 2.8&#x2013;3.4 V |
| Interface | Three independent anode and cathode pairs |
| Viewing angle deg | 120 |





## Engineering drawings


[![XINGLIGHT XL-5050RGBC discrete 5050 RGB LED with independent channels A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 5.0 mm |
| Foot Length | 1.0 mm |
| Height | 1.6 mm |
| Lead Pitch | 1.6 mm |
| Lead Width | 0.9 mm |
| Length | 5.4 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `XL-5050RGBC` |
| JLCPCB | [`C2843868`](https://jlcpcb.com/partdetail/C2843868) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | BK | passive |
| 2 | RK | passive |
| 3 | GK | passive |
| 4 | GA | passive |
| 5 | RA | passive |
| 6 | BA | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



XINGLIGHT XL-5050RGBC pp. 4 and 9 via LCSC C2843868. Separate LED pairs, no internal driver. Alternative to unconfirmed DIO-10298.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_5050_rgb_independent_xinglight_xl_5050rgbc)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `5050` |
| 4 | `rgb` |
| 5 | `independent` |
| 14 | `xinglight` |
| 15 | `xl_5050rgbc` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_led_5050_rgb_independent_xinglight_xl_5050rgbc.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_led_5050_rgb_independent_xinglight_xl_5050rgbc.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_5050_rgb_independent_xinglight_xl_5050rgbc)



[Browse this category](../../navigation/electronic/led/5050/rgb/independent/xinglight/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).