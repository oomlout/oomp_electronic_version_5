# Pixie common-anode RGB emitter interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/led/high_power/rgb/common_anode/3_watt/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`51OI9J`** or the three words **life ritual flat**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check bottom-side channel orientation, thermal interface, heatsinking and separate current limits.
- **board evidence** — Pixie LED1 RGBLED3W4PIN MR180 connects common anode to 5 V and R/G/B to N$1/N$2/N$3. Four 5 &#x00D7; 2 mm pads on 12 &#x00D7; 3 mm centres. No named order or thermal pad among contacts.
- **dimensions** — Layer 51 curved body is 8 across, truncated at X &#x00B1;3.6. Four 5 &#x00D7; 2 lands on a 12 &#x00D7; 3 rectangle. Model estimates 5.4 height and &#x00D8;5.5 lens. No thermal pad dimensions inferred.
- **land pattern** — Original board data via ranked_intake --batch 601_1100 1020 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 1020. Approximate display only.
- **orientation** — MR180. In unmirrored EAGLE package view anode upper right and blue lower right at X +6. Red upper left and green lower left at X &#x2212;6. Y &#x00B1;1.5.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 1020, LED1. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_led_high_power_rgb_common_anode_3_watt_pixie_interface` |
| Type | LED |
| Package / style | high power |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | Common anode to 5 V rail. Separate red N$1, green N$2 and blue N$3 cathodes on Pixie. 3 W is board family nomenclature. Forward voltages and current ratings unverified. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No verified order assigned. Evidence needed &#x2014; Common-anode emitter exact order, thermal path and forward ratings.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Depth | 8 mm |
| Body Width | 7.2 mm |
| Estimated Height | 5.4 mm |
| Land Depth | 2 mm |
| Land Pitch X | 12 mm |
| Land Pitch Y | 3 mm |
| Land Width | 5 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_high_power_rgb_common_anode_3_watt_pixie_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `high_power` |
| 4 | `rgb` |
| 5 | `common_anode` |
| 6 | `3_watt` |
| 7 | `pixie_interface` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_high_power_rgb_common_anode_3_watt_pixie_interface)



[Browse this category](../../navigation/electronic/led/high_power/rgb/common_anode/3_watt/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).