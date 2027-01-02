# Texas Instruments TLC5947DAP 24-channel 12-bit PWM LED current sink HTSSOP-32

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/led_constant_current_24_channel/htssop_32/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5HI2ZZ`** or the three words **milk stone wolf**.






## Drawing and model handoff

- **assembly** — Solder EP to GND. Add board-specific thermal vias per p. 37 and review paste for foil thickness. Verify R1 current and thermal dissipation before driving all channels.
- **board evidence** — Adafruit IC1 matches. GND and EXP grounded, BLANK/SCLK/SIN, OUT0&#x2013;23 go to JP2&#x2013;9 pins 2/4/6 in sequence. SOUT/XLAT, IREF to 3.3k R1 and VCC match.
- **dimensions** — 6.0&#x2013;6.2 &#x00D7; 10.9&#x2013;11.1, 7.9&#x2013;8.3 span. PowerPAD 2.46&#x2013;3.04 &#x00D7; 3.16&#x2013;3.74. Height 1.2 maximum.
- **land pattern** — DAP0032C 1.50 &#x00D7; 0.45 on 7.50 centres, exposed 3.04 &#x00D7; 3.74 on 5.2 &#x00D7; 11 copper with full opening for 0.125 stencil. Host 1.8 &#x00D7; 0.3, same centres, mask polygon 4.4 &#x00D7; 4.2 plus 0.127 stroke, paste 3.6 &#x00D7; 2.4 before rotation. Stock KiCad mask 4.11 &#x00D7; 4.36 differs.
- **marking** — TI p. 23 TLC5947. Omit lot and factory codes.
- **model reference** — KiCad HTSSOP32 display proxy scaled to nominal 8.1 span and illustrative 1.1 height. Hidden underside paddle differs. Use DAP0032C for PCB dimensions.
- **orientation** — Pin 1 GND upper left in vertical view. Text direction with 1 lower left illustrative.
- **package reference** — DAP 32 with underside PowerPAD. Tube selected, DAPR reel also exists. Exclude RHB QFN.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_driver_led_constant_current_24_channel_htssop_32_texas_instruments_tlc5947dap` |
| Type | IC |
| Package / style | htssop 32 |
| Outline | 11.0 &#x00D7; 6.1 mm |
| Documented pins | 33 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Led supply | Up to 30 V |
| Output current | Up to 30 mA per channel subject to dissipation |
| Pwm | 12-bit per channel |
| Supply | 3&#x2013;5.5 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Texas Instruments TLC5947DAP 24-channel 12-bit PWM LED current sink HTSSOP-32 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.45 mm |
| Exposed Pad Width | 2.75 mm |
| Height | 1.1 mm |
| Lead Pitch | 0.65 mm |
| Length | 11.0 mm |
| Maximum Height | 1.2 mm |
| Overall Width Across Leads | 8.1 mm |
| Width | 6.1 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TLC5947DAP` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | BLANK | input |
| 3 | SCLK | input |
| 4 | SIN | input |
| 5 | OUT0 | open_collector |
| 6 | OUT1 | open_collector |
| 7 | OUT2 | open_collector |
| 8 | OUT3 | open_collector |
| 9 | OUT4 | open_collector |
| 10 | OUT5 | open_collector |
| 11 | OUT6 | open_collector |
| 12 | OUT7 | open_collector |
| 13 | OUT8 | open_collector |
| 14 | OUT9 | open_collector |
| 15 | OUT10 | open_collector |
| 16 | OUT11 | open_collector |
| 17 | OUT12 | open_collector |
| 18 | OUT13 | open_collector |
| 19 | OUT14 | open_collector |
| 20 | OUT15 | open_collector |
| 21 | OUT16 | open_collector |
| 22 | OUT17 | open_collector |
| 23 | OUT18 | open_collector |
| 24 | OUT19 | open_collector |
| 25 | OUT20 | open_collector |
| 26 | OUT21 | open_collector |
| 27 | OUT22 | open_collector |
| 28 | OUT23 | open_collector |
| 29 | SOUT | output |
| 30 | XLAT | input |
| 31 | IREF | passive |
| 32 | VCC | power_in |
| 33 | PowerPAD | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/TLC5947/part-details/TLC5947DAP)



TI TLC5947 SBVS114B pp. 1, 3&#x2013;5, 23, 36&#x2013;38. DAP0032C 4223691/A.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_led_constant_current_24_channel_htssop_32_texas_instruments_tlc5947dap)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `led_constant_current_24_channel` |
| 5 | `htssop_32` |
| 14 | `texas_instruments` |
| 15 | `tlc5947dap` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_led_constant_current_24_channel_htssop_32_texas_instruments_tlc5947dap.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_led_constant_current_24_channel_htssop_32_texas_instruments_tlc5947dap.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_led_constant_current_24_channel_htssop_32_texas_instruments_tlc5947dap)



[Browse this category](../../navigation/electronic/ic/driver/led_constant_current_24_channel/htssop_32/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).