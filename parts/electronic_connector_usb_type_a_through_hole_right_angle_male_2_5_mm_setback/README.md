# USB Type A plug, 2.5 mm contact setback (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/usb/type_a/through_hole/right_angle/male/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`MT97OZ`** or the three words **awake under swim**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify shell staking, insertion depth and contact alignment. AM90 has a different setback.
- **board evidence** — SparkFun WRL-11697 XBee Explorer Dongle JP4 CONN-08367 is a male plug per photo and guide, despite jack title. Need exact drawing for &#x00D8;2.20 shell holes at &#x00B1;5.80, &#x00D8;1.10 pegs at &#x00B1;2.25 and &#x00D8;0.9144 signals at &#x00B1;3.50 and &#x00B1;1.127, 2.50 back from pegs. AM90 rank 701 places that row 2.00 back. Molex 0480370001, Adam Tech USB-AP-S-RA and Assmann A-USB/2-A-LP also differ in spacing and shell slots. See evidence/761/excluded. Do not substitute a receptacle.
- **dimensions** — Board drills and pitch from USB-A-H. Housing and tongue envelope estimated from Type A geometry.
- **land pattern** — See ranked_intake --batch 601_1100 761 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 761. Approximate illustration only.
- **orientation** — Plug projects toward negative X. VBUS and GND outside the data pair.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 761, JP4. See queue/601_1100/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_usb_type_a_through_hole_right_angle_male_2_5_mm_setback` |
| Type | Connector |
| Package / style | usb |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Verify shell staking, insertion depth and contact alignment. AM90 has a different setback.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Drill | 0.9144 mm |
| Contact Setback | 2.5 mm |
| Locator Drill | 1.1 mm |
| Locator Spacing | 4.5 mm |
| Shell Drill | 2.2 mm |
| Shell Spacing | 11.6 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_usb_type_a_through_hole_right_angle_male_2_5_mm_setback)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `usb` |
| 4 | `type_a` |
| 5 | `through_hole` |
| 6 | `right_angle` |
| 7 | `male` |
| 8 | `2_5_mm_setback` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_usb_type_a_through_hole_right_angle_male_2_5_mm_setback)



[Browse this category](../../navigation/electronic/connector/usb/type_a/through_hole/right_angle/male/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).