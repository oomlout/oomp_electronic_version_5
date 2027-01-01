# 4UCON 20217 micro SIM socket interface on Feather 32u4 FONA (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/micro_sim/surface_mount/6_contact/detect_switch/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`19RCTR`** or the three words **calm over drive**.






## Drawing and model handoff

- **assembly** — Hold assembly. Recheck manufacturer drawing, card latch, switch common and pin mapping before ordering. SW and VPP intentionally unused on this board.
- **board evidence** — Feather 32u4 FONA X2 named 4UCON 20217. Board evidence only. Manufacturer search s_keyword=20217 returned zero. Member session returned to login and http://www.4uconnector.com/online/object/4udrawing/20217.pdf returned no PDF after repeated waits. Photo https://www.adafruit.com/product/3027.
- **dimensions** — Source outline about 17 &#x00D7; 19. Estimate height 1.65 and internal springs. Seven lands 0.75 &#x00D7; 1.7 at EAGLE y 16.86. Shell centres (&#x2212;15.53,17.06), (&#x2212;15.86,1.42), (0,0), (&#x2212;0.33,17.06).
- **land pattern** — Original lands via ranked_intake --batch 601_1100 975 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 975. Approximate display only.
- **orientation** — MR270 on Feather underside. Local opening at low Y. Tail order CLK DATA RST VPP VCC GND SW left to right. 3027-06 photo shows arrow and six openings. Omit numeric production stamp.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 975, X2. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_micro_sim_surface_mount_6_contact_detect_switch_4ucon_20217_interface` |
| Type | Connector |
| Package / style | micro sim |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | C1 VCC VSIM 1.8V, C2 RST SIMRST, C3 CLK SIMCLK, C5 GND and four shell tabs GND, C6 VPP open, C7 I/O SIMDATA. D2 clamps the four active nets. Ratings unverified. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No manufacturer order verified. Recheck manufacturer drawing, card latch, switch common and pin mapping before ordering. SW and VPP intentionally unused on this board.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Estimated Height | 1.65 mm |
| Estimated Length | 19 mm |
| Estimated Width | 17 mm |
| Pad Length | 1.7 mm |
| Pad Width | 0.75 mm |
| Pitch | 1.27 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_micro_sim_surface_mount_6_contact_detect_switch_4ucon_20217_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `micro_sim` |
| 4 | `surface_mount` |
| 5 | `6_contact` |
| 6 | `detect_switch` |
| 7 | `4ucon_20217_interface` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_micro_sim_surface_mount_6_contact_detect_switch_4ucon_20217_interface)



[Browse this category](../../navigation/electronic/connector/micro_sim/surface_mount/6_contact/detect_switch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).