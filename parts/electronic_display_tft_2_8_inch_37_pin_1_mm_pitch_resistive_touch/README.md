# 2.8 inch resistive touch TFT, 37-way flex (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/2_8_inch/37_pin/1_mm_pitch/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`5FFZNV`** or the three words **menu budget spoil**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm controller version, tail and connector. Exclude 50-way MI0283QT-11.
- **board evidence** — Original Adafruit 2.8 TFT Breakout CN1 and Shield CN2 use a 37-way 1.00 mm interface. Pins 12&#x2013;15 X+/Y+/X&#x2212;/Y&#x2212;, 16 common anode, 17&#x2013;20 four cathodes, 23&#x2013;30 eight data lines. Saved Adafruit 335 listing identifies a breakout with ILI9325 or ILI9328 controller, no panel order or flex drawing. Verify original 37-way panel, contact side and tail dimensions. Exclude 50-pin 0.50 mm MI0283QT-11 at rank 700. Do not assign socket lands to glass.
- **dimensions** — Contact span from board. Envelope estimated around a 2.8 inch 4:3 panel. Socket mounting holes belong to the board.
- **land pattern** — See ranked_intake --batch 601_1100 713 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 713. Approximate illustration only.
- **orientation** — Board 12 to 15 touch, 16 common anode, 17 to 20 LED cathodes. Verify flex face.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 713, CN1, CN2. See queue/601_1100/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_display_tft_2_8_inch_37_pin_1_mm_pitch_resistive_touch` |
| Type | Display |
| Package / style | tft |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Confirm controller version, tail and connector. Exclude 50-way MI0283QT-11.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 1 mm |
| Contact Span | 36 mm |
| Estimated Length | 69 mm |
| Estimated Thickness | 3.2 mm |
| Estimated Width | 50 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_2_8_inch_37_pin_1_mm_pitch_resistive_touch)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `2_8_inch` |
| 5 | `37_pin` |
| 6 | `1_mm_pitch` |
| 7 | `resistive_touch` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_2_8_inch_37_pin_1_mm_pitch_resistive_touch)



[Browse this category](../../navigation/electronic/display/tft/2_8_inch/37_pin/1_mm_pitch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).