# Renesas DA16200MOD-AAC4WA32 Wi-Fi module with chip antenna and 4 MB flash

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/renesas/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6XDR8U`** or the three words **ranch execute collect**.






## Drawing and model handoff

- **assembly** — Leave 16&#x2013;21 for internal flash, check both I/O rails and power key, decouple supply and verify antenna ground and keepout on every PCB layer. Review EP stencil before fabrication.
- **board evidence** — Guide 68. All three source devices specify AAC4WA32 and match all 37 edge pad centres. Source ANT_GND is bottom copper only. It is a board feature. Centre land GND maps to 38. Source centre paste is absent. Confirm stencil windows with assembler.
- **dimensions** — 22.10 &#x00B1;0.20 &#x00D7; 13.80 &#x00B1;0.20 mm. 3.30 &#x00B1;0.10 high including 1 mm PCB. Shield has a stepped corner for antenna clearance.
- **land pattern** — Top copper per fig. 11 rotated clockwise. Central GND given pad 38. Board designer must implement antenna ground and keepout separately per figs. 11&#x2013;13. In footprint axes, keep X &#x2212;6.95 to +3.05 and Y &#x2212;11.05 to &#x2212;5.85 clear of ground except on bottom. Provide bottom GND 9 &#x00D7; 3.7 mm at (&#x2212;2.45, &#x2212;9.2).
- **marking** — M/N : DA16200MOD-AAC4WA32 per shield diagram p. 17. Keep model line only. Omit date code, logos and certification identifiers. Font and placement approximate.
- **model reference** — Figure 8 AAC outline, edge contacts and centre ground. Figure 14 stepped shield with representative antenna and matching components. Board and finish colours illustrative.
- **orientation** — Pin 1 upper left with antenna at top per p. 7. Turn clockwise 90&#x00B0; for the horizontal legend and right-side antenna of fig. 10.
- **package reference** — DA16200MOD-AAC4WA32, 37 edge contacts plus GND, integral ceramic chip antenna. AAE uses u.FL and is excluded.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Renesas |
| OOMP ID | `electronic_module_wifi_renesas_da16200mod_aac4wa32` |
| Type | Module |
| Package / style | wifi |
| Outline | 22.1 &#x00D7; 13.8 mm |
| Documented pins | 38 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | Integrated chip antenna |
| Flash | 4 MB |
| Io voltage | 1.62 to 3.6 V on VDD_DIO1 and VDD_DIO2 |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Radio | 2.4 GHz IEEE 802.11 b/g/n |
| Supply voltage | 2.1 to 3.6 V at VBAT_3V3 |





## Engineering drawings


[![Renesas DA16200MOD-AAC4WA32 Wi-Fi module with chip antenna and 4 MB flash A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Board Thickness | 1.0 mm |
| Height | 3.3 mm |
| Lead Pitch | 1.0 mm |
| Length | 22.1 mm |
| Maximum Height | 3.4 mm |
| Width | 13.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `DA16200MOD-AAC4WA32` |
| JLCPCB | [`C1870173`](https://jlcpcb.com/partdetail/C1870173) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC | no_connect |
| 2 | GND | power_in |
| 3 | RTC_PWR_KEY | input |
| 4 | RTC_WAKE_UP | input |
| 5 | RTC_SENSOR | output |
| 6 | NC | no_connect |
| 7 | JTAG_TMS | bidirectional |
| 8 | JTAG_TCLK | input |
| 9 | GPIOC8 | bidirectional |
| 10 | GPIOC7 | bidirectional |
| 11 | GPIOC6 | bidirectional |
| 12 | UART_TXD | output |
| 13 | UART_RXD | input |
| 14 | RTC_WAKE_UP2 | input |
| 15 | VDD_DIO2 | power_in |
| 16 | F_CSN | no_connect |
| 17 | F_IO1 | no_connect |
| 18 | F_IO2 | no_connect |
| 19 | F_IO0 | no_connect |
| 20 | F_IO3 | no_connect |
| 21 | F_CLK | no_connect |
| 22 | GPIOA11 | bidirectional |
| 23 | GPIOA10 | bidirectional |
| 24 | GPIOA9 | bidirectional |
| 25 | GPIOA8 | bidirectional |
| 26 | GPIOA7 | bidirectional |
| 27 | GPIOA6 | bidirectional |
| 28 | GPIOA5 | bidirectional |
| 29 | GPIOA4 | bidirectional |
| 30 | GPIOA3 | bidirectional |
| 31 | GPIOA2 | bidirectional |
| 32 | GPIOA1 | bidirectional |
| 33 | GPIOA0 | bidirectional |
| 34 | VDD_DIO1 | power_in |
| 35 | VBAT_3V3 | power_in |
| 36 | NC | no_connect |
| 37 | NC | no_connect |
| 38 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Renesas R19DS0151EK0390 Rev 3.9 September 2025. Pins and operating conditions pp. 7&#x2013;9, AAC dimensions p. 16, shield p. 17, land and keepout pp. 18&#x2013;20, ordering p. 25.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_renesas_da16200mod_aac4wa32)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 14 | `renesas` |
| 15 | `da16200mod_aac4wa32` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_renesas_da16200mod_aac4wa32.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_renesas_da16200mod_aac4wa32.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_renesas_da16200mod_aac4wa32)



[Browse this category](../../navigation/electronic/module/wifi/renesas/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).