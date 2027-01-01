# Parallel camera module, 24-way flex (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/camera/module/24_pin/0_5_mm_pitch/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`5TXIHT`** or the three words **nice palm enhance**.






## Drawing and model handoff

- **assembly** — Hold assembly. Match the actual flex, autofocus option and lens. The OV2640 library name conflicts with OV5640 documentation.
- **board evidence** — Reject CAMERA_OV2640 as an order. https://learn.adafruit.com/adafruit-memento-camera-board?view=all and https://www.adafruit.com/product/5945 both specify OV5640 autofocus 72 degrees. https://learn.adafruit.com/adafruit-ov5640-camera-breakout/downloads supplies sensor documents only, several lens versions use this breakout. Three 24 x 0.50 mm sockets with grounded supports, slim differs. Pin 1 open MEMENTO, pin 24 open PiCowbell. 2.8/1.5/3.3 V on pins 4/10/11. Need exact camera flex order and OEM drawing, separately identify socket. No board, sensor or lens substitution.
- **dimensions** — Pitch from board sockets. Camera head and flex length estimated for illustration. Socket variants differ.
- **land pattern** — See ranked_intake --batch 301_600 360 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 360. Approximate illustration only.
- **orientation** — Check the flex contact side. Board pins 4, 10 and 11 carry 2.8, 1.5 and 3.3 V respectively.
- **package reference** — queue/301_600/oomp_301_600_full.json rank 360, X1, X2. See queue/301_600/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_camera_module_24_pin_0_5_mm_pitch_parallel_flex` |
| Type | Camera |
| Package / style | module |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Match the actual flex, autofocus option and lens. The OV2640 library name conflicts with OV5640 documentation.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 0.5 mm |
| Contact Span | 11.5 mm |
| Estimated Head Height | 6 mm |
| Estimated Head Width | 8.5 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_camera_module_24_pin_0_5_mm_pitch_parallel_flex)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `camera` |
| 3 | `module` |
| 4 | `24_pin` |
| 5 | `0_5_mm_pitch` |
| 6 | `parallel_flex` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_camera_module_24_pin_0_5_mm_pitch_parallel_flex)



[Browse this category](../../navigation/electronic/camera/module/24_pin/0_5_mm_pitch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).