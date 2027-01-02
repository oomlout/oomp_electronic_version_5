# NXP PCF8523TK/1,118 I2C real-time clock and calendar, HVSON8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/clock_management/real_time_clock_calendar/hvson_8_ep_4x4/nxp/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1WITZP`** or the three words **cotton dress sick**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check exposed pad soldering/isolation, clock load, backup supply and stencil. Do not fit the SO8 part. Verify isolated pad 9 with no external net or via tie. Do not use a stacked ground symbol.
- **board evidence** — Rank 1023. Adafruit HVSON PCF8523 breakout IC2 RTC_PCF8523/TK R270 uses 0.8 mm pitch and unconnected 2 &#x00D7; 3 mm PAD. XI/XO on 1/2, VBAT 3, VSS 4, SDA/SCL 5/6, SQW 7, VDD 8. Existing PCF8523T is SOIC. Board lands 0.80 &#x00D7; 0.40 mm on 3.90 mm centres. Board supports the package class, not proof of order suffix.
- **dimensions** — Body 4.0 &#x00B1;0.1 &#x00D7; 4.0 &#x00B1;0.1 mm, nominal height 0.85 mm, 1.0 mm maximum. Pitch 0.80 mm, terminals 0.30&#x2013;0.40 &#x00D7; 0.40&#x2013;0.65 mm. Paddle 2.05&#x2013;2.35 &#x00D7; 2.95&#x2013;3.25 mm.
- **land pattern** — Official KiCad HVSON 0.80 mm pitch, eight 1.00 &#x00D7; 0.35 mm lands on 3.75 mm centres and 2.20 &#x00D7; 3.10 mm pad 9. Custom symbol isolates 9. KiCad Timer_RTC:PCF8523TK stacks hidden 9 with pin 4 contrary to NXP p. 5 note 3.
- **marking** — Table 3 p. 2 specifies 8523 for PCF8523TK. Pin 1 index shape and text position illustrative. Omit logo and lot.
- **model reference** — NXP Fig. 40 nominal body and exposed paddle. Display-only terminal thickness, standoff, edge rounding and index. No exact KiCad STEP installed.
- **orientation** — Pin 1 OSCI upper left per top view. Number counter-clockwise. Pins 1&#x2013;2 use short crystal traces. Connect ground on pin 4 only. Electrically isolate the exposed paddle, internally connected to VSS.
- **package reference** — HVSON8 SOT909-1, 12NC 935293573118. Do not select SO8 or TSSOP14.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | NXP |
| OOMP ID | `electronic_ic_clock_management_real_time_clock_calendar_hvson_8_ep_4x4_nxp_pcf8523tk_1_118` |
| Type | IC |
| Package / style | hvson 8 ep 4x4 |
| Outline | 4.0 &#x00D7; 4.0 mm |
| Documented pins | 9 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock operating voltage | Inactive bus, 1.2 to 5.5 V from &#x2212;40 to +85 &#x00B0;C or 1.0 to 5.5 V from +10 to +85 &#x00B0;C. Allow at least 1.5 V for startup. Power management requires 1.8 to 5.5 V on VDD and VBAT. |
| Crystal | 32.768 kHz |
| Idle supply current | 150 nA typical at 3 V and 25 &#x00B0;C with bus idle, interrupts, CLKOUT and power management disabled. See NXP tables 48&#x2013;49. |
| Interface | Active I&#x00B2;C requires at least 1.6 V. Fm+ at 1 MHz requires 3.0 V < VDD < 5.5 V. |





## Engineering drawings


[![NXP PCF8523TK/1,118 I2C real-time clock and calendar, HVSON8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Sales item 935293573118. 13 inch tape and reel, HVSON8. DigiKey UK marks this order obsolete. Check stock and lifecycle.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.1 mm |
| Exposed Pad Width | 2.2 mm |
| Height | 0.85 mm |
| Lead Pitch | 0.8 mm |
| Length | 4.0 mm |
| Maximum Height | 1.0 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PCF8523TK/1,118` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OSCI | input |
| 2 | OSCO | output |
| 3 | VBAT | power_in |
| 4 | VSS | power_in |
| 5 | SDA | bidirectional |
| 6 | SCL | input |
| 7 | ~{INT1}/CLKOUT | open_collector |
| 8 | VDD | power_in |
| 9 | EP_ISOLATE | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.co.uk/en/products/detail/nxp-usa-inc/PCF8523TK-1-118/2606089)



NXP PCF8523 Rev. 7, 28 April 2015. Tables 1&#x2013;3 on p. 2 identify order, package and marking. Pin functions pp. 4&#x2013;5 including Table 5 note 3. Fig. 40 p. 57 SOT909-1.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_clock_management_real_time_clock_calendar_hvson_8_ep_4x4_nxp_pcf8523tk_1_118)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `clock_management` |
| 4 | `real_time_clock_calendar` |
| 5 | `hvson_8_ep_4x4` |
| 14 | `nxp` |
| 15 | `pcf8523tk_1_118` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_clock_management_real_time_clock_calendar_hvson_8_ep_4x4_nxp_pcf8523tk_1_118.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_clock_management_real_time_clock_calendar_hvson_8_ep_4x4_nxp_pcf8523tk_1_118.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_clock_management_real_time_clock_calendar_hvson_8_ep_4x4_nxp_pcf8523tk_1_118)



[Browse this category](../../navigation/electronic/ic/clock_management/real_time_clock_calendar/hvson_8_ep_4x4/nxp/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).