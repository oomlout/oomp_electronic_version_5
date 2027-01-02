# QT154H2201 1.54 inch 240 &#x00D7; 240 TFT panel with 22-pin flex

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/1_54_inch/240_x_240_pixel/22_pin/qin_tang_sheng_shi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4BAZRH`** or the three words **hub lobster sing**.






## Drawing and model handoff

- **board evidence** — Rank 37. Eight socket patterns, all use four-wire SPI with IM2/1 high, IM0, RD and DB0&#x2013;7 grounded. Hold-downs SUPPORT1 and SUPPORT2 are board sockets only. Seven have 14.1 mm anchor spacing, one 16.3 mm. Verify actual socket, backlight limiting, Gizmo V+ and flex fold separately. Assembly unconfirmed.
- **dimensions** — 31.52 &#x00D7; 35.10 &#x00D7; 1.72 mm nominal, active 27.72 square. Displayed flat with 25.00 mm tail. End width 10.01 &#x00B1;0.1 mm on p. 14 conflicts with 10.50 mm contact centre span. Verify against sample.
- **land pattern** — Off-board display with bottom contacts. Adafruit suggests Molex 5051102291. No board footprint assigned to the panel itself.
- **marking** — No front legend in https://cdn-shop.adafruit.com/970x728/4421-02.jpg. Rear https://cdn-shop.adafruit.com/970x728/4421-01.jpg has a different apparent flex prefix, contact numbers, backlight codes and date. Do not transfer them to the QT panel.
- **model reference** — Unfolded, front up, unpowered. Panel outline and active area position from p. 14. Flex taper, 11.50 mm assumed width, copper routes, layers and finish illustrative. No claim of connector fit.
- **orientation** — Tail down in front view. Contacts on rear, pad 1 right from front, left when viewed from the rear. LEDA 1, LEDK 2. SPI straps IM2:0 = 110.
- **package reference** — Bare TFT with flexible tail for 22-way bottom-contact connector. The board receptacle is a separate part.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Shenzhen Qin Tang Sheng Shi |
| OOMP ID | `electronic_display_tft_1_54_inch_240_x_240_pixel_22_pin_qin_tang_sheng_shi_qt154h2201` |
| Type | Display |
| Package / style | tft |
| Outline | 31.52 &#x00D7; 60.1 mm |
| Documented pins | 22 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backlight | 45 mA total typical at 3.0 V, 60 mA maximum per drawing. Current limiting required. Three parallel LEDs per p. 7 and circuit. Drawing note says two, confirm before design. |
| Driver | ST7789V, 240 &#x00D7; RGB &#x00D7; 240. Normally black transmissive TFT. |
| Interface | 8-bit MCU or four-line SPI |
| Supply | VCI 2.6 to 3.3 V, typical 2.8 V |
| Temperature | &#x2212;20 to +70 &#x00B0;C operating |





## Engineering drawings


[![QT154H2201 1.54 inch 240 &#x00D7; 240 TFT panel with 22-pin flex A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Adafruit 4421 links this exact specification. Confirm the shipped revision and exposed contact orientation. No socket included.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Height | 27.72 mm |
| Active Width | 27.72 mm |
| Contact Length | 3.5 mm |
| Height | 1.72 mm |
| Lead Pitch | 0.5 mm |
| Length | 31.52 mm |
| Panel Length | 35.1 mm |
| Panel Width | 31.52 mm |
| Tail Length | 25.0 mm |
| Tail Thickness | 0.3 mm |
| Viewing Width | 28.32 mm |
| Width | 60.1 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `QT154H2201` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | LEDA | power_in |
| 2 | LEDK | power_in |
| 3 | IM2 | input |
| 4 | IM1 | input |
| 5 | IM0 | input |
| 6 | VCI | power_in |
| 7 | DB7 | bidirectional |
| 8 | DB6 | bidirectional |
| 9 | DB5 | bidirectional |
| 10 | DB4 | bidirectional |
| 11 | DB3 | bidirectional |
| 12 | DB2 | bidirectional |
| 13 | DB1 | bidirectional |
| 14 | DB0 | bidirectional |
| 15 | RD | input |
| 16 | WR | input |
| 17 | RS | input |
| 18 | CS | input |
| 19 | TE | output |
| 20 | RESET | input |
| 21 | SDA | bidirectional |
| 22 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.adafruit.com/product/4421)



&#x6DF1;&#x5733;&#x79E6;&#x5510;&#x76DB;&#x4E16;&#x79D1;&#x6280;&#x6709;&#x9650;&#x516C;&#x53F8; QT154H2201 V1.0 via Adafruit 4421. Specs p. 3, pins p. 4, power pp. 5 and 7. Dimensions, contact side, SPI and MCU connections p. 14.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_1_54_inch_240_x_240_pixel_22_pin_qin_tang_sheng_shi_qt154h2201)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `1_54_inch` |
| 5 | `240_x_240_pixel` |
| 6 | `22_pin` |
| 14 | `qin_tang_sheng_shi` |
| 15 | `qt154h2201` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_1_54_inch_240_x_240_pixel_22_pin_qin_tang_sheng_shi_qt154h2201)



[Browse this category](../../navigation/electronic/display/tft/1_54_inch/240_x_240_pixel/22_pin/qin_tang_sheng_shi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).