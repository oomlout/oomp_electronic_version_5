# Univision UG-2864HSWEG01 0.96 inch white 128 &#x00D7; 64 OLED

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/oled/0_96_inch/128_x_64_pixel/white/30_pin/univision/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`847FVZ`** or the three words **source crystal tell**.






## Drawing and model handoff

- **dimensions** — Glass 26.70 &#x00D7; 19.26 &#x00D7; 1.45 mm, active area 21.744 &#x00D7; 10.864 mm. Flex spans 20.30 &#x00B1;0.05 mm between outer contact centres.
- **land pattern** — Flex contacts 0.40 &#x00B1;0.03 mm on 0.70 mm pitch. Sample 0.96IN_WRAPAROUND artwork uses 0.35 &#x00D7; 2.20 mm pads plus holes.
- **model reference** — Use p. 7 for panel and flex.
- **open questions** — Confirm fold, registration and contact orientation per board. The 1.3 inch footprint name conflicts with the panel size. No universal footprint selected.
- **orientation** — Follow contact-side view p. 7. Ground support terminals 1 and 30, leave pin 7 open and tie VLSS to VSS. VCC is the panel supply.
- **package reference** — Bare 0.96 inch OLED with 30-way flex, not a PCB module.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Univision Technology |
| OOMP ID | `electronic_display_oled_0_96_inch_128_x_64_pixel_white_30_pin_univision_ug_2864hsweg01` |
| Type | Display |
| Package / style | oled |
| Outline | 19.26 &#x00D7; 26.7 mm |
| Documented pins | 30 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Display type | White passive matrix OLED, 128 &#x00D7; 64, 1/64 duty |
| Driver | SSD1306 |
| Interface | I&#x00B2;C, 3/4-wire SPI or 8-bit parallel |
| Segment current reference | Below 12.5 &#x00B5;A |





## Engineering drawings


[![Univision UG-2864HSWEG01 0.96 inch white 128 &#x00D7; 64 OLED A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Exact family code on the supplier listing. Check active area before substitution.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Height | 10.864 mm |
| Active Width | 21.744 mm |
| Contact Width | 0.4 mm |
| Lead Pitch | 0.7 mm |
| Length | 19.26 mm |
| Pixel Pitch | 0.17 mm |
| Thickness | 1.45 mm |
| Width | 26.7 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `UG-2864HSWEG01` |
| JLCPCB | [`C37634973`](https://jlcpcb.com/partdetail/C37634973) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC_GND | passive |
| 2 | C2P | passive |
| 3 | C2N | passive |
| 4 | C1P | passive |
| 5 | C1N | passive |
| 6 | VBAT | power_in |
| 7 | NC | no_connect |
| 8 | VSS | power_in |
| 9 | VDD | power_in |
| 10 | BS0 | input |
| 11 | BS1 | input |
| 12 | BS2 | input |
| 13 | ~{CS} | input |
| 14 | ~{RES} | input |
| 15 | D/C | input |
| 16 | R/W | input |
| 17 | E/RD | input |
| 18 | D0 | bidirectional |
| 19 | D1 | bidirectional |
| 20 | D2 | bidirectional |
| 21 | D3 | bidirectional |
| 22 | D4 | bidirectional |
| 23 | D5 | bidirectional |
| 24 | D6 | bidirectional |
| 25 | D7 | bidirectional |
| 26 | IREF | passive |
| 27 | VCOMH | passive |
| 28 | VCC | passive |
| 29 | VLSS | power_in |
| 30 | NC_GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Univision SAS1-9046-B via Adafruit OLED downloads. PDF pp. 6&#x2013;7 panel and flex, pp. 8&#x2013;9 pin definitions and interface strapping.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_oled_0_96_inch_128_x_64_pixel_white_30_pin_univision_ug_2864hsweg01)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `oled` |
| 4 | `0_96_inch` |
| 5 | `128_x_64_pixel` |
| 6 | `white` |
| 7 | `30_pin` |
| 14 | `univision` |
| 15 | `ug_2864hsweg01` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **A4 engineering sheet** | <img src="data/drawings/a4_300.png" alt="A4 engineering sheet" width="160"> | [SVG](data/drawings/a4.svg) · [PDF](data/drawings/a4.pdf) · [PNG](data/drawings/a4.png) · [Preview](data/drawings/a4_300.png) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Package envelope dimensions** | <img src="data/drawings/dimensions_300.png" alt="Package envelope dimensions" width="160"> | [SVG](data/drawings/dimensions.svg) · [PNG](data/drawings/dimensions.png) · [Preview](data/drawings/dimensions_300.png) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_oled_0_96_inch_128_x_64_pixel_white_30_pin_univision_ug_2864hsweg01)



[Browse this category](../../navigation/electronic/display/oled/0_96_inch/128_x_64_pixel/white/30_pin/univision/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).