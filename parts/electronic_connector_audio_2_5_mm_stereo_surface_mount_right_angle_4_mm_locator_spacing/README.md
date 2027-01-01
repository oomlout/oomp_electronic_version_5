# 2.5 mm stereo jack, 4 mm post spacing (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/audio/2_5_mm/stereo/surface_mount/right_angle/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`6WL6DP`** or the three words **rail situate exchange**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check plug continuity and unused switch contacts. Exclude the 3.5 mm catalogue link.
- **board evidence** — PicoBoard U3&#x2013;U6 STEREOJACK2.5MM. EAGLE AUDIO-JACK device summary PRT-08032 points to 3.5 mm, see guides.json. Need original 2.5 mm side-entry jack or verified alternate with entry at x&#x2212;2.5, 9.4 &#x00D7; 5 housing, two &#x00D8;1.2 holes on 4 mm centres, GND 5 at (1,&#x2212;2.95), A unused opposite, GND 1 at (5.9,&#x2212;2.54), RA&#x2013;RD on 4 at (5.95,2.54), unused 3 at (8.55,0). Check inserted plug continuity. Excluded SJ-2523-SMT-TR, SJ2-2524A-SMT-TR, PJ-242 and PJ-2065-SMT have incompatible post spacing or terminal layout. See evidence/736/excluded.
- **dimensions** — Board outline and posts from STEREOJACK2.5MM. Height and barrel profile estimated.
- **land pattern** — See ranked_intake --batch 601_1100 736 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 736. Approximate illustration only.
- **orientation** — Entry at negative X. Board pads 1 and 5 grounded, pad 4 carries the input.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 736, U3, U4, U5, U6. See queue/601_1100/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_audio_2_5_mm_stereo_surface_mount_right_angle_4_mm_locator_spacing` |
| Type | Connector |
| Package / style | audio |
| Outline | 9.4 &#x00D7; 5 mm |





## Engineering drawings


[![2.5 mm stereo jack, 4 mm post spacing (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Check plug continuity and unused switch contacts. Exclude the 3.5 mm catalogue link.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Length | 9.4 mm |
| Locator Drill | 1.2 mm |
| Locator Spacing | 4 mm |
| Projection | 2.5 mm |
| Width | 5 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_audio_2_5_mm_stereo_surface_mount_right_angle_4_mm_locator_spacing)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `audio` |
| 4 | `2_5_mm` |
| 5 | `stereo` |
| 6 | `surface_mount` |
| 7 | `right_angle` |
| 8 | `4_mm_locator_spacing` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_audio_2_5_mm_stereo_surface_mount_right_angle_4_mm_locator_spacing)



[Browse this category](../../navigation/electronic/connector/audio/2_5_mm/stereo/surface_mount/right_angle/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).