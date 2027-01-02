# NXP PCF85063ATL/1,118 I&#x00B2;C real-time clock and calendar with alarm, DFN2626-10

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/clock_management/real_time_clock_calendar/dfn_10_ep/nxp/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6M454M`** or the three words **praise cat area**.






## Drawing and model handoff

- **assembly** — Board review required. Isolate pad 11 before reuse. Check +3V3 pull-ups versus VSYS and power sequencing, especially at high VSYS. Verify load setting for Y1.
- **board evidence** — SparkFun nRF9160 Thing Plus U8. 1/2 to Y1 pads 2/1, 3/5 grounded, 4 RTC_INT via R6 to VSYS, 6/7 SDA/SCL with R17/R18 to +3V3, 8/9 open, 10 VSYS. Source pad 11 grounded in conflict with p. 5.
- **dimensions** — Body 2.6 &#x00B1;0.1 square, 0.5 maximum height, 0.5 pitch. EP 1.25 &#x00D7; 2.15 nominal, chamfer by pin 1.
- **land pattern** — KiCad 0.80 &#x00D7; 0.25 lands at X &#x00B1;1.275 and floating 1.30 &#x00D7; 2.20 land 11. Fig. 37 uses shorter lands and reduced centre paste. Review stencil. Source X &#x00B1;1.2446 with 0.6096 &#x00D7; 0.2032 and centre 1.2446 &#x00D7; 2.159.
- **marking** — 063A per p. 2 and C404360. Ignore trace lines. Rotate photo lettering clockwise to put pin 1 at upper left.
- **model reference** — Display from p. 44 and front and back photos. Height at maximum. Index dot, type and edge radii approximate.
- **orientation** — Top view per fig. 3. OSCI at upper left. Explicit isolated pad 11 added because the stock symbol stops at 10.
- **package reference** — SOT1197-1 DFN2626-10 per figure 33. TL is the ten-pin package with CLKOE.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | NXP |
| OOMP ID | `electronic_ic_clock_management_real_time_clock_calendar_dfn_10_ep_nxp_pcf85063atl_1_118` |
| Type | IC |
| Package / style | dfn 10 ep |
| Outline | 2.6 &#x00D7; 2.6 mm |
| Documented pins | 11 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock output | Push-pull, enabled by CLKOE high |
| Clock supply | 0.9 to 5.5 V |
| Crystal | 32.768 kHz, selectable internal load 7 or 12.5 pF |
| Exposed pad | Electrically isolate. Use separate floating copper or omit land with no traces below. |
| Interface | I&#x00B2;C up to 400 kbit/s at 1.8 to 5.5 V, VIH &#x2265;0.7 VDD |
| Interrupt | Active low open drain |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![NXP PCF85063ATL/1,118 I&#x00B2;C real-time clock and calendar with alarm, DFN2626-10 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.15 mm |
| Exposed Pad Width | 1.25 mm |
| Height | 0.5 mm |
| Lead Pitch | 0.5 mm |
| Length | 2.6 mm |
| Maximum Height | 0.5 mm |
| Width | 2.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PCF85063ATL/1,118` |
| JLCPCB | [`C404360`](https://jlcpcb.com/partdetail/C404360) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OSCI | input |
| 2 | OSCO | output |
| 3 | CLKOE | input |
| 4 | ~{INT} | open_collector |
| 5 | VSS | power_in |
| 6 | SDA | bidirectional |
| 7 | SCL | input |
| 8 | NC | no_connect |
| 9 | CLKOUT | output |
| 10 | VDD | power_in |
| 11 | EP_ISOLATED | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf)



NXP PCF85063A rev 7.3 pp. 1&#x2013;5, 35, 44, 49. SparkFun exact MPN and LCSC C404360 listing and photos. Exposed pad must be isolated per p. 5 note 2.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_clock_management_real_time_clock_calendar_dfn_10_ep_nxp_pcf85063atl_1_118)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `clock_management` |
| 4 | `real_time_clock_calendar` |
| 5 | `dfn_10_ep` |
| 14 | `nxp` |
| 15 | `pcf85063atl_1_118` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_clock_management_real_time_clock_calendar_dfn_10_ep_nxp_pcf85063atl_1_118.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_clock_management_real_time_clock_calendar_dfn_10_ep_nxp_pcf85063atl_1_118.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_clock_management_real_time_clock_calendar_dfn_10_ep_nxp_pcf85063atl_1_118)



[Browse this category](../../navigation/electronic/ic/clock_management/real_time_clock_calendar/dfn_10_ep/nxp/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).