# Maxim DS1337+ I&#x00B2;C real-time clock and calendar DIP-8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/clock_management/real_time_clock_calendar/dip_8/maxim_integrated/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`998F3M`** or the three words **unfold ten tomato**.






## Drawing and model handoff

- **assembly** — Check crystal loading, short isolated traces, bypass and pull-ups for I&#x00B2;C. Interrupt pins may float if unused. Check finished hole tolerance.
- **board evidence** — Adafruit Timesquare IC1 DIL08-ROUND, 1.6764 pads with 0.8128 drills on matching pitch and rows. X1/X2 N$2/N$3, 3 and 7 open, 4 GND, 5 I2C_SDA, 6 I2C_SCL, 8 VCC. Plus suffix selected from order table.
- **dimensions** — ADI 21-0043 Rev F variation AB, 8 pins. 8.84&#x2013;9.91 &#x00D7; 6.10&#x2013;7.87 body. 4.572 max seated height, leads extend 2.921&#x2013;3.81 below seating plane. Pitch 2.54 and rows 7.62.
- **land pattern** — KiCad default DIP-8, 1.60 lands with 0.80 drills on 2.54 &#x00D7; 7.62 grid.
- **marking** — Ordering table p. 1 DS1337 with + allowed anywhere for lead-free. Show DS1337+ as one line with pin 1 lower left. Position of + and typography illustrative. No production code or exact photo.
- **model reference** — KiCad DIP-8 STEP. 6.98 overall model height includes through-hole leads. Keep the seated package limit separate.
- **orientation** — Pin 1 X1 by notch upper left in KiCad, lower left on board footprint. Pin 3 INTA, no battery input.
- **package reference** — DS1337+ order p. 1. P8+8 300 mil DIP, p. 15. Excludes S and U surface mount and C with integrated crystal.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Maxim Integrated |
| OOMP ID | `electronic_ic_clock_management_real_time_clock_calendar_dip_8_maxim_integrated_ds1337_plus` |
| Type | IC |
| Package / style | dip 8 |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Crystal | 32.768 kHz, 6 pF load |
| Interface | I&#x00B2;C, two time-of-day alarms, programmable square wave |
| Supply | 1.8&#x2013;5.5 V full operation, timekeeping down to 1.3 V |
| Temperature | &#x2212;40 to 85 &#x00B0;C |





## Engineering drawings


[![Maxim DS1337+ I&#x00B2;C real-time clock and calendar DIP-8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 2.54 mm |
| Maximum Length | 9.91 mm |
| Maximum Seated Height | 4.572 mm |
| Maximum Width | 7.87 mm |
| Minimum Length | 8.84 mm |
| Minimum Width | 6.1 mm |
| Row Spacing | 7.62 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `DS1337+` |
| JLCPCB | [`C1520578`](https://jlcpcb.com/partdetail/C1520578) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | X1 | input |
| 2 | X2 | output |
| 3 | ~{INTA} | open_collector |
| 4 | GND | power_in |
| 5 | SDA | bidirectional |
| 6 | SCL | input |
| 7 | SQW/~{INTB} | open_collector |
| 8 | VCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Maxim DS1337 19-4652 4/15 pp. 1&#x2013;2, 5, 15 via ADI. ADI 21-0043 Rev F saved under queue/301_600/evidence/599/. LCSC C1520578 order listing.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_clock_management_real_time_clock_calendar_dip_8_maxim_integrated_ds1337_plus)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `clock_management` |
| 4 | `real_time_clock_calendar` |
| 5 | `dip_8` |
| 14 | `maxim_integrated` |
| 15 | `ds1337_plus` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_clock_management_real_time_clock_calendar_dip_8_maxim_integrated_ds1337_plus.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_clock_management_real_time_clock_calendar_dip_8_maxim_integrated_ds1337_plus.kicad_mod) |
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
| **Dip-8 w7.62mm** | — | [STEP](data/kicad_models/Package_DIP.3dshapes/DIP-8_W7.62mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_clock_management_real_time_clock_calendar_dip_8_maxim_integrated_ds1337_plus)



[Browse this category](../../navigation/electronic/ic/clock_management/real_time_clock_calendar/dip_8/maxim_integrated/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).