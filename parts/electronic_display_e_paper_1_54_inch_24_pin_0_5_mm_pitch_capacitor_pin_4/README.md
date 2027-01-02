# 1.54 inch e-paper panel, 24-way flex, pin 4 connected (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/e_paper/1_54_inch/24_pin/0_5_mm_pitch/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`8XP1GX`** or the three words **topic choice chief**.






## Drawing and model handoff

- **assembly** — Hold assembly. Resolve 152 vs 200 pixels and the panel colour per board. Check the controller and actual pin 4 function before selecting glass.
- **board evidence** — Two 24-way 0.5 pitch socket footprints with floating SPRT1/2. 31.8 x 37.4 outline, 27.60 square active area in Eagle. https://learn.adafruit.com/adafruit-circuit-playground-tri-color-e-ink-gizmo/arduino-code covers 152 and 200 square versions. GDEY0154Z90 rev 1.1 https://manuals.plus/m/57b1614c238ae94453f58f454fbe69d48d557db769863a859696ec80aac91d6d has 31.8 x 37.32 and 27 square, pin 4 NC versus connected N$9 on both boards. Saved rejected_GDEY0154Z90.pdf, p. 7 explicitly requires pin 4 open. The archived PDF has broken cross-references in some objects. Do not assign this panel without resolving pin 4, resolution, colour, controller, boost and contact face. Need panel SKU for Gizmo and EYESPI breakout separately.
- **dimensions** — Panel outline and socket pitch from board. Thickness, border and flex shape estimated. No resolution or contact face implied.
- **land pattern** — See ranked_intake --batch 301_600 374 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 374. Approximate illustration only.
- **orientation** — Board pin 4 runs to a capacitor. Exclude panels requiring an open pin 4. Confirm flex side and boost circuit.
- **package reference** — queue/301_600/oomp_301_600_full.json rank 374, EINK1, EINK2. See queue/301_600/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_display_e_paper_1_54_inch_24_pin_0_5_mm_pitch_capacitor_pin_4` |
| Type | Display |
| Package / style | e paper |
| Outline | 31.8 &#x00D7; 37.4 mm |





## Engineering drawings


[![1.54 inch e-paper panel, 24-way flex, pin 4 connected (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Resolve 152 vs 200 pixels and the panel colour per board. Check the controller and actual pin 4 function before selecting glass.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 0.5 mm |
| Contact Span | 11.5 mm |
| Estimated Thickness | 1.1 mm |
| Length | 31.8 mm |
| Width | 37.4 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_e_paper_1_54_inch_24_pin_0_5_mm_pitch_capacitor_pin_4)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `e_paper` |
| 4 | `1_54_inch` |
| 5 | `24_pin` |
| 6 | `0_5_mm_pitch` |
| 7 | `capacitor_pin_4` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **A4 engineering sheet** | <img src="data/drawings/a4_300.png" alt="A4 engineering sheet" width="160"> | [SVG](data/drawings/a4.svg) · [PDF](data/drawings/a4.pdf) · [PNG](data/drawings/a4.png) · [Preview](data/drawings/a4_300.png) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Package envelope dimensions** | <img src="data/drawings/dimensions_300.png" alt="Package envelope dimensions" width="160"> | [SVG](data/drawings/dimensions.svg) · [PNG](data/drawings/dimensions.png) · [Preview](data/drawings/dimensions_300.png) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_e_paper_1_54_inch_24_pin_0_5_mm_pitch_capacitor_pin_4)



[Browse this category](../../navigation/electronic/display/e_paper/1_54_inch/24_pin/0_5_mm_pitch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).