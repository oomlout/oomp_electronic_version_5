# Raspberry Pi Pico W SC0918, RP2040 wireless microcontroller module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/microcontroller/rp2040/raspberry_pi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2UH4GW`** or the three words **employ pave delay**.






## Drawing and model handoff

- **assembly** — Retain XRP shell grounding and full antenna clearance across all layers. Review stencil and edge cut before substitution. KiCad leaves shell lands floating and its keepout geometry differs. Leave TP4 and TP5 open. Check USB power path and clearance.
- **board evidence** — XRP Controller Beta U1 R180 COMP-18042. All 49 named land centres match, 41&#x2013;46 map to TP1&#x2013;TP6 and 47&#x2013;49 to D1&#x2013;D3. TP1 and D2 grounded, TP6 BOOTSEL. 30 reset, 36 3.3V, 39 V_SYS, 40 N$9. A&#x2013;D are grounded USB shell lands at matching centres. Layers 41/42 mark 14 &#x00D7; 9 mm exclusion.
- **dimensions** — 21 &#x00D7; 51 &#x00D7; 1 mm PCB plus 1.3 mm USB overhang. Height 3.7 from KiCad model. Four &#x00D8;2.1 holes at (&#x00B1;5.7, &#x00B1;23.5) from board centre. Header holes &#x00D8;1.
- **land pattern** — KiCad SMD. Custom symbol exposes D1&#x2013;D3 and TP1&#x2013;TP6 as well as 1&#x2013;40. Four USB shell lands are unnumbered. Keep full 14 &#x00D7; 9 mm antenna area clear per figure 7 starting 16.5 mm from centre. Check carrier cutout separately.
- **marking** — Figure 1 top photo. Illustrate fixed Raspberry Pi Pico W &#x00A9; 2022, BOOTSEL, DEBUG, USB and LED legends. Omit processor lot and date, logos and underside marks.
- **model reference** — Figures 1, 3, 14 and KiCad Module.3dshapes/RaspberryPi_Pico_W.step envelope. Green PCB, gold holes, metal shield. Connector internals, antenna, passive placement and silkscreen simplified.
- **orientation** — Top view USB at +Y, pin 1 upper left, 20 lower left. SWCLK, GND, SWDIO run left to right. Test points underneath.
- **package reference** — SC0918 Pico W Rev3. PDF figures 1&#x2013;7 and 14. The XRP suffix belongs to the carrier schematic.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Raspberry Pi |
| OOMP ID | `electronic_module_microcontroller_rp2040_raspberry_pi_sc0918` |
| Type | Module |
| Package / style | microcontroller |
| Outline | 21.00 &#x00D7; 51.00 mm |
| Documented pins | 49 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock max mhz | 133 |
| Flash mb | 2 |
| Io voltage v | 3.3 |
| Radio | CYW43439, 2.4 GHz |
| Vsys max v | 5.5 |
| Vsys min v | 1.8 |





## Engineering drawings


[![Raspberry Pi Pico W SC0918, RP2040 wireless microcontroller module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Antenna Keepout Length | 9.0 mm |
| Antenna Keepout Width | 14.0 mm |
| Board Length | 51.0 mm |
| Board Thickness | 1.0 mm |
| Height | 3.7 mm |
| Length | 21.0 mm |
| Mounting Hole Diameter | 2.1 mm |
| Mounting Spacing X | 11.4 mm |
| Mounting Spacing Y | 47.0 mm |
| Pitch | 2.54 mm |
| Row Spacing | 17.78 mm |
| Usb Overhang | 1.3 mm |
| Width | 52.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SC0918` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GPIO0 | bidirectional |
| 2 | GPIO1 | bidirectional |
| 3 | GND | power_in |
| 4 | GPIO2 | bidirectional |
| 5 | GPIO3 | bidirectional |
| 6 | GPIO4 | bidirectional |
| 7 | GPIO5 | bidirectional |
| 8 | GND | power_in |
| 9 | GPIO6 | bidirectional |
| 10 | GPIO7 | bidirectional |
| 11 | GPIO8 | bidirectional |
| 12 | GPIO9 | bidirectional |
| 13 | GND | power_in |
| 14 | GPIO10 | bidirectional |
| 15 | GPIO11 | bidirectional |
| 16 | GPIO12 | bidirectional |
| 17 | GPIO13 | bidirectional |
| 18 | GND | power_in |
| 19 | GPIO14 | bidirectional |
| 20 | GPIO15 | bidirectional |
| 21 | GPIO16 | bidirectional |
| 22 | GPIO17 | bidirectional |
| 23 | GND | power_in |
| 24 | GPIO18 | bidirectional |
| 25 | GPIO19 | bidirectional |
| 26 | GPIO20 | bidirectional |
| 27 | GPIO21 | bidirectional |
| 28 | GND | power_in |
| 29 | GPIO22 | bidirectional |
| 30 | RUN | input |
| 31 | GPIO26_ADC0 | bidirectional |
| 32 | GPIO27_ADC1 | bidirectional |
| 33 | AGND | power_in |
| 34 | GPIO28_ADC2 | bidirectional |
| 35 | ADC_VREF | passive |
| 36 | 3V3 | power_out |
| 37 | 3V3_EN | input |
| 38 | GND | power_in |
| 39 | VSYS | power_in |
| 40 | VBUS | passive |
| D1 | SWCLK | input |
| D2 | GND | power_in |
| D3 | SWDIO | bidirectional |
| TP1 | GND | power_in |
| TP2 | USB_DM | bidirectional |
| TP3 | USB_DP | bidirectional |
| TP4 | WL_GPIO1 | no_connect |
| TP5 | WL_GPIO0 | output |
| TP6 | BOOTSEL | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.bg/en/products/detail/raspberry-pi/SC0918/16608263)



SC0918 listing and Raspberry Pi Pico W Rev3 datasheet. PDF pages 4&#x2013;5 and 7&#x2013;12 show assembly, mechanical drawing, interface and antenna clearance. Bare castellated module without fitted headers.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_microcontroller_rp2040_raspberry_pi_sc0918)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `microcontroller` |
| 4 | `rp2040` |
| 14 | `raspberry_pi` |
| 15 | `sc0918` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_microcontroller_rp2040_raspberry_pi_sc0918.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_microcontroller_rp2040_raspberry_pi_sc0918.kicad_mod) |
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
| **Raspberrypi pico w** | — | [STEP](data/kicad_models/Module.3dshapes/RaspberryPi_Pico_W.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_microcontroller_rp2040_raspberry_pi_sc0918)



[Browse this category](../../navigation/electronic/module/microcontroller/rp2040/raspberry_pi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).