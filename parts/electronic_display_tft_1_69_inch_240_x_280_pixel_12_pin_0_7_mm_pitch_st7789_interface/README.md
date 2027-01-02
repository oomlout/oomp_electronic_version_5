# 1.69 inch 240 &#x00D7; 280 rounded TFT, ST7789 interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/1_69_inch/240_x_280_pixel/12_pin/0_7_mm_pitch/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`9G2SFX`** or the three words **velvet suggest sign**.






## Drawing and model handoff

- **assembly** — Hold assembly. Match the 12 contacts, exposed face, two alignment holes, controller variant and backlight current before selecting the panel.
- **board evidence** — Rank 948 Adafruit DISP1 TFT_1.69IN_240X280_12P. 12 direct solder pads 0.4 &#x00D7; 2 on 0.7 pitch Y &#x2212;9. &#x00D8;1 NPTH X &#x00B1;5 Y &#x2212;13. Adafruit 5206 identifies the assembled ST7789 breakout, not the glass. Guide download page and breakout image saved. Guide PDF capture failed. Controller data and generic 12-pin marketplace displays do not establish tail identity.
- **dimensions** — Source layer 21 30 &#x00D7; 37.5, layer 51 28 &#x00D7; 32.6 window. R3.5. Estimate thickness 2.4 and free tail 11, fold radius and backlight not specified.
- **land pattern** — Original lands via ranked_intake --batch 601_1100 948 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 948. Approximate display only.
- **orientation** — Bottom-side MR180. In package coordinates 1 at X +3.85, 12 at &#x2212;3.85. Do not mirror twice. Tail wraps under carrier.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 948, DISP1. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_display_tft_1_69_inch_240_x_280_pixel_12_pin_0_7_mm_pitch_st7789_interface` |
| Type | Display |
| Package / style | tft |


## Electrical specifications

| Property | Value |
| --- | --- |
| Controller | ST7789 family SPI per Adafruit 5206, 240 &#x00D7; 280 |
| Pinout | 1 GND, 2 LEDK via R5, 3 LEDA and 4 VDD +3V3, 5/6 GND, 7 D/C, 8 CS, 9 SCK, 10 MOSI, 11 RESET, 12 GND. Logic on 3.3 V side. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No manufacturer order verified. Match the 12 contacts, exposed face, two alignment holes, controller variant and backlight current before selecting the panel.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 0.7 mm |
| Contact Span | 7.7 mm |
| Corner Radius | 3.5 mm |
| Estimated Length | 37.5 mm |
| Estimated Thickness | 2.4 mm |
| Estimated Width | 30 mm |
| Window Length | 32.6 mm |
| Window Width | 28 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_1_69_inch_240_x_280_pixel_12_pin_0_7_mm_pitch_st7789_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `1_69_inch` |
| 5 | `240_x_280_pixel` |
| 6 | `12_pin` |
| 7 | `0_7_mm_pitch` |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_1_69_inch_240_x_280_pixel_12_pin_0_7_mm_pitch_st7789_interface)



[Browse this category](../../navigation/electronic/display/tft/1_69_inch/240_x_280_pixel/12_pin/0_7_mm_pitch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).