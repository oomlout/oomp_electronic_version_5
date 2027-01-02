# 4 mm surface-mount electret microphone with concentric terminals (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/sensor/microphone/electret/4_mm_diameter/surface_mount/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`6Z6BQC`** or the three words **ready mail razor**.






## Drawing and model handoff

- **assembly** — Hold assembly. Find a reflow-qualified concentric part. Check polarity, switched return bias, current, sensitivity and stencil. Do not short the case to ground.
- **board evidence** — SparkFun ISD1932 BOB-10653 U2 R90. Core Electronics photo shows round silver can with dark mesh. EAGLE MIC_ELECTRET_SMD has &#x00D8;1.6 central pad, pad 2 &#x00D8;0.75 at radius 1.6 tied to continuous ring on layers 1 and 31. CUI CMC-4015-40T rejected per pp.1&#x2013;2. Split semicircles would bridge, hand solder specified.
- **dimensions** — &#x00D8;4 inferred from source copper, estimated height 1.6 and mesh/can detail from BOB-10653 photo. Annulus radius 1.625 stroke 0.75. Mask radius 1.626 stroke 1.0.
- **land pattern** — Original lands via ranked_intake --batch 601_1100 953 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 953. Approximate display only.
- **orientation** — Sound opening and dark mesh on top. Terminal 1 centre likely positive from R3 bias. Terminal 2 outer ring on switched return, not a direct ground.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 953, U2. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_sensor_microphone_electret_4_mm_diameter_surface_mount_concentric` |
| Type | Sensor |
| Package / style | microphone |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | 1 N$2 through C8 to MIC+, 4.7 k&#x03A9; R3 to R2/C10 bias. 2 N$3 through C9 to MIC&#x2212;, 4.7 k&#x03A9; R4 to U1 _LED. No confirmed capsule specifications. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No manufacturer order verified. Find a reflow-qualified concentric part. Check polarity, switched return bias, current, sensitivity and stencil. Do not short the case to ground.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Annulus Inside Diameter | 2.5 mm |
| Annulus Outside Diameter | 4 mm |
| Centre Pad Diameter | 1.6 mm |
| Estimated Diameter | 4 mm |
| Estimated Height | 1.6 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_sensor_microphone_electret_4_mm_diameter_surface_mount_concentric)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `sensor` |
| 3 | `microphone` |
| 4 | `electret` |
| 5 | `4_mm_diameter` |
| 6 | `surface_mount` |
| 7 | `concentric` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_sensor_microphone_electret_4_mm_diameter_surface_mount_concentric)



[Browse this category](../../navigation/electronic/sensor/microphone/electret/4_mm_diameter/surface_mount/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).