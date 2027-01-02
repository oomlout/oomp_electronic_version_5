# 1.9 inch 170 &#x00D7; 320 TFT, ST7789 interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/1_9_inch/170_x_320_pixel/30_pin/0_5_mm_pitch/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`281FPY`** or the three words **decline surface glove**.






## Drawing and model handoff

- **assembly** — Hold assembly. Find a panel drawing matching the entire flex, confirm 26&#x2013;29, LED current and fold. Do not order the socket or breakout as the glass.
- **board evidence** — Adafruit RP2040 Tester Brains TFT1, TFT_1.9IN_170X320_30P_SS R90. C262671 is JUSHUO AFC01-S30FCA-00 bottom contact socket only. Browser listing and photo saved. Socket PDF failed to download. Adafruit 5394 comparison photo is an assembled breakout, its guide links a controller sheet only. No verified glass order. Pads 0.28 &#x00D7; 1.25, 0.5 pitch, grounded tabs at X &#x2212;8.92 and 9.42. Four cathode resistors R6&#x2013;9.
- **dimensions** — EAGLE layer 21 shows 26 &#x00D7; 50 and 23 &#x00D7; 43 window. Thickness, radii, flat tail projection 9 mm and termination details estimated.
- **land pattern** — Original lands via ranked_intake --batch 601_1100 936 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 936. Approximate display only.
- **orientation** — Contact 1 left, 30 right in board package coordinates. Bottom-contact socket. Verify fold and exposed face before connection.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 936, TFT1. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_display_tft_1_9_inch_170_x_320_pixel_30_pin_0_5_mm_pitch_st7789_interface` |
| Type | Display |
| Package / style | tft |


## Electrical specifications

| Property | Value |
| --- | --- |
| Controller | ST7789 interface per design. 170 &#x00D7; 320 pixels. |
| Pinout | 1 GND, 2 VDD 3.3 V, 3 IM2 and 4 IM1 high, 5 RESET active low, 6 CS active low, 7 D/C, 8 WR, 9 RD grounded, 10 SDI, 11&#x2013;18 D0&#x2013;7 grounded, 19 SDO, 20 LEDA 3.3 V, 21&#x2013;24 LEDK1&#x2013;4, 25 GND, 26&#x2013;29 unassigned, 30 GND. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No manufacturer order verified. Find a panel drawing matching the entire flex, confirm 26&#x2013;29, LED current and fold. Do not order the socket or breakout as the glass.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 0.5 mm |
| Contact Span | 14.5 mm |
| Estimated Length | 50 mm |
| Estimated Thickness | 2.4 mm |
| Estimated Width | 26 mm |
| Window Length | 43 mm |
| Window Width | 23 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_1_9_inch_170_x_320_pixel_30_pin_0_5_mm_pitch_st7789_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `1_9_inch` |
| 5 | `170_x_320_pixel` |
| 6 | `30_pin` |
| 7 | `0_5_mm_pitch` |
| 8 | `st7789_interface` |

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
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_1_9_inch_170_x_320_pixel_30_pin_0_5_mm_pitch_st7789_interface)



[Browse this category](../../navigation/electronic/display/tft/1_9_inch/170_x_320_pixel/30_pin/0_5_mm_pitch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).