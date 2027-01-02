# Simon optical tilt assembly, V5 (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/sensor/tilt/optical/ball/discrete/through_hole/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`585VBR`** or the three words **magnet pizza stick**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check optical pair polarity and wavelength, ball travel and snap retention. This is a multipart assembly.
- **board evidence** — Simon Tilts U$4/5/6. SparkFun news 1410 and photo.jpg show custom tapered snap-in cylinder and loose ball interrupting a discrete IR beam, not a single sensor. Original EAGLE TILT_SENSOR_V5 emitter E+/E&#x2212; at x&#x2212;4.064 and detector D&#x2212;/D+ at x+4.064, y&#x00B1;1.397, drill &#x00D8;1.016, kit mask. Preserve keyed 5.08 &#x00D7; 7.4168 routed outline and site rotations 45&#x00B0;,315&#x00B0;,135&#x00B0;. Article's emitter/detector link /products/241 now unavailable. Need exact optical pair and polarity, cylinder drawing and ball size before preparing assembly. Do not substitute RPI-1031 or AT407.
- **dimensions** — Board route envelope and lead positions from V5. Cylinder taper, height, optical elements and loose ball estimated.
- **land pattern** — See ranked_intake --batch 601_1100 744 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 744. Approximate illustration only.
- **orientation** — Emitter at negative X, detector at positive X. Retain the three site rotations and the keyed cut.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 744, U$4, U$5, U$6. See queue/601_1100/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_sensor_tilt_optical_ball_discrete_through_hole_v5` |
| Type | Sensor |
| Package / style | tilt |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Check optical pair polarity and wavelength, ball travel and snap retention. This is a multipart assembly.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Board Drill | 1.016 mm |
| Lead Pitch | 2.794 mm |
| Pair Spacing | 8.128 mm |
| Route Length | 7.4168 mm |
| Route Width | 5.08 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_sensor_tilt_optical_ball_discrete_through_hole_v5)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `sensor` |
| 3 | `tilt` |
| 4 | `optical` |
| 5 | `ball` |
| 6 | `discrete` |
| 7 | `through_hole` |
| 8 | `v5` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_sensor_tilt_optical_ball_discrete_through_hole_v5)



[Browse this category](../../navigation/electronic/sensor/tilt/optical/ball/discrete/through_hole/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).