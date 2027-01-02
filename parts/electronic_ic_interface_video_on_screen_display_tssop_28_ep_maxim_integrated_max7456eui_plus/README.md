# Maxim Integrated MAX7456EUI+ monochrome video overlay, TSSOP-28 with exposed pad

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/video_on_screen_display/tssop_28_ep/maxim_integrated/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`PUGNDC`** or the three words **bar crisp wood**.






## Drawing and model handoff

- **assembly** — Hold assembly on the original PCB. Review traces under the body for shorting, add appropriate analogue ground copper per pp. 9 and 42, and check cumulative pitch mismatch. Verify 27 MHz clock, pull-ups and video termination. JP1 pins 7, 10 and 9 expose LOS, nVSYNC and nHSYNC without pull-ups. Add 1 k&#x03A9; to a compatible rail on each used output per p. 9. Connect SAG input 25 to VOUT when unused.
- **board evidence** — SparkFun On-Screen Display U3 MAX7456 TSSOP28. All 28 lead assignments match, including 5 V rails on 3/21/24, clock 5&#x2013;7, sync 17/18 and VIN/VOUT 22/26. Board uses ~0.6604 mm pitch and short 0.80 &#x00D7; 0.25 mm lands on 5.842 mm centres. No EP land.
- **dimensions** — Drawing 21-0108 Rev. F AET 28-lead row. Body 9.6&#x2013;9.8 &#x00D7; 4.3&#x2013;4.5 mm. Lead span 6.25&#x2013;6.50 mm, EP 5.35&#x2013;5.65 &#x00D7; 2.85&#x2013;3.15 mm. The p. 43 summary label says 20 but U28E-5, ordering, pinout and AET drawing all specify 28.
- **land pattern** — Stock KiCad footprint cites the same drawing 21-0108. 0.65 mm pitch and 1.475 &#x00D7; 0.40 mm leads on 5.725 mm centres, EP29 2.85 &#x00D7; 5.4 mm within AET drawing limits. Check paste coverage.
- **marking** — The AA placeholders on p. 43 are for orientation only. Omit text until the fixed code is verified. Pin 1 indicated by a dot.
- **model reference** — Nominal U28E-5 drawing-based illustration. Lead bends and mould finish approximate. No production text.
- **orientation** — Upper left pin 1 NC. Route EP29 to AGND. Never depend on EP as sole ground. Sync outputs and LOS require pull-ups.
- **package reference** — Maxim Integrated MAX7456. Ordering p. 1, operating range pp. 2&#x2013;3, terminals p. 9, grounding p. 42, package drawing 21-0108 Rev. F and U28E-5 p. 43.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Maxim Integrated |
| OOMP ID | `electronic_ic_interface_video_on_screen_display_tssop_28_ep_maxim_integrated_max7456eui_plus` |
| Type | IC |
| Package / style | tssop 28 ep |
| Outline | 6.4 &#x00D7; 9.7 mm |
| Documented pins | 29 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | 27 MHz |
| Interface | PAL or NTSC composite video, serial register control |
| Supply voltage | 4.75 to 5.25 V on all three supplies |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Maxim Integrated MAX7456EUI+ monochrome video overlay, TSSOP-28 with exposed pad A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 9.7 mm |
| Body Width | 4.4 mm |
| Exposed Pad Length | 5.5 mm |
| Exposed Pad Width | 3 mm |
| Height | 1.0 mm |
| Lead Pitch | 0.65 mm |
| Length | 6.4 mm |
| Maximum Height | 1.1 mm |
| Overall Width Across Leads | 6.4 mm |
| Width | 9.7 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MAX7456EUI+` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC | no_connect |
| 2 | NC | no_connect |
| 3 | DVDD | power_in |
| 4 | DGND | power_in |
| 5 | CLKIN | input |
| 6 | XFB | output |
| 7 | CLKOUT | output |
| 8 | nCS | input |
| 9 | SDIN | input |
| 10 | SCLK | input |
| 11 | SDOUT | output |
| 12 | LOS | open_collector |
| 13 | NC | no_connect |
| 14 | NC | no_connect |
| 15 | NC | no_connect |
| 16 | NC | no_connect |
| 17 | nVSYNC | open_collector |
| 18 | nHSYNC | open_collector |
| 19 | nRESET | input |
| 20 | AGND | power_in |
| 21 | AVDD | power_in |
| 22 | VIN | input |
| 23 | PGND | power_in |
| 24 | PVDD | power_in |
| 25 | SAG | passive |
| 26 | VOUT | output |
| 27 | NC | no_connect |
| 28 | NC | no_connect |
| 29 | AGND_EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.analog.com/en/products/max7456.html)



Maxim Integrated MAX7456. Ordering p. 1, operating range pp. 2&#x2013;3, terminals p. 9, grounding p. 42, package drawing 21-0108 Rev. F and U28E-5 p. 43.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_video_on_screen_display_tssop_28_ep_maxim_integrated_max7456eui_plus)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `video_on_screen_display` |
| 5 | `tssop_28_ep` |
| 14 | `maxim_integrated` |
| 15 | `max7456eui_plus` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_video_on_screen_display_tssop_28_ep_maxim_integrated_max7456eui_plus.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_video_on_screen_display_tssop_28_ep_maxim_integrated_max7456eui_plus.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_video_on_screen_display_tssop_28_ep_maxim_integrated_max7456eui_plus)



[Browse this category](../../navigation/electronic/ic/interface/video_on_screen_display/tssop_28_ep/maxim_integrated/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).