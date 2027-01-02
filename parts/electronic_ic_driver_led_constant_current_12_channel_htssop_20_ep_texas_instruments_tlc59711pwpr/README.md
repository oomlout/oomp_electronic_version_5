# Texas Instruments TLC59711PWPR 12-channel 16-bit RGB LED driver HTSSOP-20 PowerPAD

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/led_constant_current_12_channel/htssop_20_ep/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2KQOOE`** or the three words **dragon cotton chase**.






## Drawing and model handoff

- **assembly** — Solder PowerPAD to the grounded thermal land on this board. Check mask, paste and heat spreading. Fit 1 &#x00B5;F on VREG and keep the IREF resistor close. Do not bridge the two supply nets in the high-voltage circuit.
- **board evidence** — Adafruit TLC59711 breakout IC1 HTSSOP20DAP. IREF N$2, pin 2 GND, RGB0/1 on 3&#x2013;8, SDTI/SCKI/SCKO/SDTO on 9&#x2013;12, RGB2/3 on 13&#x2013;18. VCC pin 19 on +15V and VREG pin 20 on board VCC. EXP to GND maps to 21. Host pads 0.30 &#x00D7; 1.55, 5.60 row centres, pitch 0.65, centre copper 3.4 &#x00D7; 6.5.
- **dimensions** — PWP R-PDSO-G20 top view. Body length 6.40&#x2013;6.60 mm (maximum used here), width 4.30&#x2013;4.50, span 6.20&#x2013;6.60. Lead width 0.19&#x2013;0.30, pitch 0.65, foot 0.50&#x2013;0.75. PowerPAD width 1.83&#x2013;2.75 and length 2.50&#x2013;3.43 mm.
- **land pattern** — TI p. 38 shows 0.30 &#x00D7; 1.60 lands on 5.60 mm row centres, central copper 3.40 &#x00D7; 6.50 and mask 2.75 &#x00D7; 3.43. KiCad 0.40 &#x00D7; 1.575 lands on 5.725 centres with matching central mask. Review stencil and thermal vias separately.
- **marking** — Package option addendum p. 31 and C116842 photo agree on TLC59711 along the long axis, first row. Omit logo, finish and production lines.
- **model reference** — KiCad HTSSOP-20 STEP with 6.6 mm body length at the drawing limit. Exposed metal underside and text placement illustrative. Use the masked land master for PCB work.
- **orientation** — Pin 1 IREF beside the dimple, lower left when reading the part code. Upper left on the KiCad land pattern.
- **package reference** — PWP 20, device on 2000-piece reel. Tube and reel use identical silicon. The board gives no carrier suffix.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_driver_led_constant_current_12_channel_htssop_20_ep_texas_instruments_tlc59711pwpr` |
| Type | IC |
| Package / style | htssop 20 ep |
| Outline | 6.6 &#x00D7; 4.4 mm |
| Documented pins | 21 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | Two-wire serial cascade, clock up to 10 MHz |
| Outputs | 12 current sinks, up to 60 mA each subject to thermal limits, maximum operating output voltage 17 V |
| Resolution | 16-bit grayscale and 7-bit brightness per colour group |
| Supply | 4&#x2013;17 V with internal regulator or 3&#x2013;5.5 V with VCC and VREG tied |
| Temperature | &#x2212;40 to +85 &#x00B0;C ambient |





## Engineering drawings


[![Texas Instruments TLC59711PWPR 12-channel 16-bit RGB LED driver HTSSOP-20 PowerPAD A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.65 mm |
| Length | 6.6 mm |
| Maximum Height | 1.2 mm |
| Overall Width Across Leads | 6.4 mm |
| Width | 4.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TLC59711PWPR` |
| JLCPCB | [`C116842`](https://jlcpcb.com/partdetail/C116842) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | IREF | bidirectional |
| 2 | GND | power_in |
| 3 | OUTR0 | open_collector |
| 4 | OUTG0 | open_collector |
| 5 | OUTB0 | open_collector |
| 6 | OUTR1 | open_collector |
| 7 | OUTG1 | open_collector |
| 8 | OUTB1 | open_collector |
| 9 | SDTI | input |
| 10 | SCKI | input |
| 11 | SCKO | output |
| 12 | SDTO | output |
| 13 | OUTR2 | open_collector |
| 14 | OUTG2 | open_collector |
| 15 | OUTB2 | open_collector |
| 16 | OUTR3 | open_collector |
| 17 | OUTG3 | open_collector |
| 18 | OUTB3 | open_collector |
| 19 | VCC | power_in |
| 20 | VREG | bidirectional |
| 21 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI SBVS181A pp. 1&#x2013;4, 8, 31&#x2013;33, 35&#x2013;38. LCSC TLC59711PWPR C116842 front photo in queue/301_600/evidence/567/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_led_constant_current_12_channel_htssop_20_ep_texas_instruments_tlc59711pwpr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `led_constant_current_12_channel` |
| 5 | `htssop_20_ep` |
| 14 | `texas_instruments` |
| 15 | `tlc59711pwpr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_led_constant_current_12_channel_htssop_20_ep_texas_instruments_tlc59711pwpr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_led_constant_current_12_channel_htssop_20_ep_texas_instruments_tlc59711pwpr.kicad_mod) |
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
| **Htssop-20-1ep 4.4x6.5mm p0.65mm ep3.4x6.5mm mask2.75x3.43mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/HTSSOP-20-1EP_4.4x6.5mm_P0.65mm_EP3.4x6.5mm_Mask2.75x3.43mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_led_constant_current_12_channel_htssop_20_ep_texas_instruments_tlc59711pwpr)



[Browse this category](../../navigation/electronic/ic/driver/led_constant_current_12_channel/htssop_20_ep/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).