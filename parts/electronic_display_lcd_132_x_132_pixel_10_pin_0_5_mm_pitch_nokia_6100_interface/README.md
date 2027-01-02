# SparkFun Color LCD Shield Nokia 6100 panel interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/lcd/132_x_132_pixel/10_pin/0_5_mm_pitch/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`5CTV2W`** or the three words **matter defense mango**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm the actual driver, socket, stack height and flex orientation. Check backlight current limiting and voltage before applying power. The ten solder lands belong to LCD-00570, not the bare panel.
- **board evidence** — U$1 on sparkfun_color_lcdshield_color_lcd_shield. Original binary Eagle library text identifies Nokia 6100 Color LCD SparkFun SKU LCD-00569 with separate mating SMD connector LCD-00570. https://github.com/sparkfun/ColorLCDShield README for LCD-09363 explicitly permits a 132 &#x00D7; 132 panel with either Philips PCF8833 or Epson S1D15G10. Schematic text and converted pad inspection cannot distinguish the fitted controller. Original converted PCB U1 MC34063SMD boosts 5 V via L1 and D1. Pin 5 feedback N$9 uses R1 3.3 kohm to ground and R2 15 kohm to VLED. Socket pads 9 and 10 connect directly to GND and VLED respectively.
- **dimensions** — Converted Eagle front silkscreen 35.56 &#x00D7; 40.132 panel, 27.94 &#x00D7; 26.924 inner window and 5.08 square connector. Two rows of five 0.30 &#x00D7; 1.60 lands at 0.50 pitch and 5.134 row spacing. Estimated 3.0 thickness. Flex route and socket heights illustrative.
- **land pattern** — Original board data via ranked_intake --batch 601_1100 1036 --pads. No production footprint assigned. Pins 1 to 5 run in increasing KiCad Y. Opposite pins 6 to 10 run in decreasing Y. The original second row has a 0.008 mm longitudinal offset. Do not substitute a single-row 10-pin FPC.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 1036. Approximate display only.
- **orientation** — Front R180. In local KiCad coordinates, pin 1 at 24.2554,&#x2212;44.311 and pin 10 at 29.3894,&#x2212;44.303. Verify stack and flex face against sample.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 1036, U$1. See queue/601_1100/research.json. Board calculation reference config/zcode_part_details/electronic_ic_power_management_dc_dc_converter_soic_8_onsemi_mc34063adr2g/datsheet.pdf pp. 3, 11. Specific U1 manufacturer unconfirmed.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_display_lcd_132_x_132_pixel_10_pin_0_5_mm_pitch_nokia_6100_interface` |
| Type | Display |
| Package / style | lcd |
| Documented pins | 10 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Host backlight | Estimated 6.93 V nominal from 1.25 x (1 + 15/3.3) per onsemi MC34063A p. 11 figure 17. This is a board estimate only. No panel voltage or LED current rating is inferred. |
| Host logic | D8 RESET, D9 CS, D11 DIO, D13 SCK use 1.8 kohm series and 3.3 kohm to ground. A 5 V high gives about 3.24 V unloaded. |
| Pinout | 1 VDIGITAL and 6 VDISPLAY on 3.3 V. 2 RESET, 3 DIO, 4 SCK, 5 CS, 7 open, 8 GND, 9 LED return, 10 VLED. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No verified order assigned. Evidence needed &#x2014; Exact LCD-00569 panel vendor, driver variant and flex/socket stack drawing for LCD-00570.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 0.5 mm |
| Contact Span | 2.0 mm |
| Estimated Thickness | 3.0 mm |
| Outline Height | 40.132 mm |
| Outline Width | 35.56 mm |
| Pad Length | 1.6 mm |
| Pad Width | 0.3 mm |
| Row Spacing | 5.134 mm |
| Window Height | 26.924 mm |
| Window Width | 27.94 mm |






## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDIGITAL | passive |
| 2 | RESET | passive |
| 3 | DIO | passive |
| 4 | SCK | passive |
| 5 | CS | passive |
| 6 | VDISPLAY | passive |
| 7 | PAD_7 | passive |
| 8 | GND | passive |
| 9 | LEDGND | passive |
| 10 | VLED | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_lcd_132_x_132_pixel_10_pin_0_5_mm_pitch_nokia_6100_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `lcd` |
| 4 | `132_x_132_pixel` |
| 5 | `10_pin` |
| 6 | `0_5_mm_pitch` |
| 7 | `nokia_6100_interface` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_lcd_132_x_132_pixel_10_pin_0_5_mm_pitch_nokia_6100_interface)



[Browse this category](../../navigation/electronic/display/lcd/132_x_132_pixel/10_pin/0_5_mm_pitch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).