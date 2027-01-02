# Texas Instruments TPA2005D1DRBR mono filter-free Class D audio amplifier, VSON-8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/audio/mono_class_d_amplifier/vson_8_ep_3x3/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7VLRGB`** or the three words **size danger crawl**.






## Drawing and model handoff

- **assembly** — Verify thermal path and via treatment. Do not ground either speaker output. Check gain resistors and enable polarity. DRBR selected as active reel order for DRB.
- **board evidence** — Both SparkFun U1s use DRB rotated relative to TI. 10&#x2013;13 are EP ground extensions. Qwiic MP3 Trigger ties 9 to ground. Mono Audio Amp breakout shows no explicit net on 9 despite grounded extensions. Check actual copper and paste. Pin 2 unused on both.
- **dimensions** — Nominal 3 &#x00D7; 3 mm, 1.00 max height. 0.65 pitch. Ground slug 1.50 &#x00D7; 1.75. Tab width 0.23.
- **land pattern** — KiCad Texas_DRB0008A. Eight 0.60 &#x00D7; 0.31 pads at 2.8 row centres per p.37, centre and four spokes all pad 9 with thermal vias. Provide isolated land and trace for 2 per p.3.
- **marking** — BIQ per DRBR row on p.30 and C88033 top view. Rotate clockwise from readable dot lower left. Exclude TI, date and assembly codes.
- **model reference** — Drawing p.36 at max height. Approximate exposed copper depth, edge radii and index recess. Exact KiCad DRB0008A STEP absent locally.
- **orientation** — Pin 1 upper left, count down left side. 2 NC, 3 and 4 differential inputs, 5 and 8 bridge outputs. Centre and all four side tabs connect to ground per p.3.
- **package reference** — DRB0008A 8-pin VSON with exposed conductive pad 9 and four integral ground tabs, p.36.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_audio_mono_class_d_amplifier_vson_8_ep_3x3_texas_instruments_tpa2005d1drbr` |
| Type | IC |
| Package / style | vson 8 ep 3x3 |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 9 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Output | Differential bridge, mono 1.4 W into 8 ohms at 5 V and 10% THD+N |
| Shutdown | active low |
| Supply max v | 5.5 |
| Supply min v | 2.5 |





## Engineering drawings


[![Texas Instruments TPA2005D1DRBR mono filter-free Class D audio amplifier, VSON-8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 1.5 mm |
| Exposed Pad Width | 1.75 mm |
| Height | 1.0 mm |
| Length | 3.0 mm |
| Pitch | 0.65 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TPA2005D1DRBR` |
| JLCPCB | [`C88033`](https://jlcpcb.com/partdetail/C88033) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{SHUTDOWN} | input |
| 2 | NC | no_connect |
| 3 | IN+ | input |
| 4 | IN- | input |
| 5 | VO+ | output |
| 6 | VDD | power_in |
| 7 | GND | power_in |
| 8 | VO- | output |
| 9 | EP_GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI SLOS369G, pinout and operation pp.3&#x2013;4, DRBR ordering and marking p.30, DRB0008A pp.36&#x2013;38. Exact photo LCSC C88033.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_audio_mono_class_d_amplifier_vson_8_ep_3x3_texas_instruments_tpa2005d1drbr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `audio` |
| 4 | `mono_class_d_amplifier` |
| 5 | `vson_8_ep_3x3` |
| 14 | `texas_instruments` |
| 15 | `tpa2005d1drbr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_audio_mono_class_d_amplifier_vson_8_ep_3x3_texas_instruments_tpa2005d1drbr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_audio_mono_class_d_amplifier_vson_8_ep_3x3_texas_instruments_tpa2005d1drbr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_audio_mono_class_d_amplifier_vson_8_ep_3x3_texas_instruments_tpa2005d1drbr)



[Browse this category](../../navigation/electronic/ic/audio/mono_class_d_amplifier/vson_8_ep_3x3/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).