# 1.44 inch TFT, 14-way ST7735 interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/1_44_inch/14_pin/0_8_mm_pitch/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`95M6NW`** or the three words **turkey dutch that**.






## Drawing and model handoff

- **assembly** — Hold assembly. Require a matching 14-way flex. Reject the 16-way drawing with grounded supply pins.
- **board evidence** — Both sites require 14 contacts on 0.80 pitch with LEDK 3, LEDA 4, 3.3 V on 10 and 11. Adafruit guide links FPC1441609. Reject, pp. 4 and 10 show 16 contacts including GND on 4 and 11. See evidence/388/rejected_FPC1441609.pdf. GoldenMorning GMT144-01 lists 10P. Need actual 14-way tail marking and pin drawing. Do not substitute similar ST7735 glass.
- **dimensions** — Pitch and contact count from board. Estimated glass envelope around a roughly 26 mm square active area.
- **land pattern** — See ranked_intake --batch 301_600 388 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 388. Approximate illustration only.
- **orientation** — Board 3 LEDK, 4 LEDA, 10 and 11 supply. Confirm contact face.
- **package reference** — queue/301_600/oomp_301_600_full.json rank 388, TFT0, TFT2. See queue/301_600/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_display_tft_1_44_inch_14_pin_0_8_mm_pitch_st7735_interface` |
| Type | Display |
| Package / style | tft |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Require a matching 14-way flex. Reject the 16-way drawing with grounded supply pins.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 0.8 mm |
| Contact Span | 10.4 mm |
| Estimated Length | 33 mm |
| Estimated Thickness | 2.4 mm |
| Estimated Width | 29 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_1_44_inch_14_pin_0_8_mm_pitch_st7735_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `1_44_inch` |
| 5 | `14_pin` |
| 6 | `0_8_mm_pitch` |
| 7 | `st7735_interface` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_1_44_inch_14_pin_0_8_mm_pitch_st7735_interface)



[Browse this category](../../navigation/electronic/display/tft/1_44_inch/14_pin/0_8_mm_pitch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).