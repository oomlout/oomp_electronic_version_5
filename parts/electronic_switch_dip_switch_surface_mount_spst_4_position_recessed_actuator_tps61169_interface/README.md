# Adafruit 6354 four-way half-pitch LED current selector (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/dip_switch/surface_mount/spst_4_position/recessed_actuator/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`6QOK0I`** or the three words **proud charge credit**.






## Drawing and model handoff

- **assembly** — Hold assembly. Require verified rating at least 200 mA on pole 1 including live switching, thermal margin, low contact resistance, body and land check.
- **board evidence** — Adafruit https://www.adafruit.com/product/6354 and 6354-00 photo reference.jpg show recessed actuator and labeled positions. Reject CHS-04B (C132839 photo.jpg and rejected_candidate.pdf pp.3,8,11), mechanically close at 7.62 centres but only 100 mA carry and 100 mA at 6 V switching. Maker unknown.
- **dimensions** — Layer 21 case 6.6 &#x00D7; 5.4. Rows y &#x2212;3.8 and +3.9 in EAGLE with 0.76 &#x00D7; 1.27 lands. Estimate 8 lead span and 2.5 height from comparable CHS.
- **land pattern** — Original lands via ranked_intake --batch 601_1100 986 --pads. No production footprint assigned.
- **marking** — White ON and position numbers 1&#x2013;4 per 6354-00 photo, modelled in geometry. No maker or production code.
- **model reference** — kicad_agents/ranked_reference_models.py rank 986. Approximate display only.
- **orientation** — SW2 R90. Local ON side positive EAGLE Y. Numbers 1 to 4 left to right along opposite edge. White ON and numbers per reference.jpg, no maker or lot text.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 986, SW2. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_switch_dip_switch_surface_mount_spst_4_position_recessed_actuator_tps61169_interface` |
| Type | Switch |
| Package / style | dip switch |
| Outline | 8 &#x00D7; 6.6 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Application | Adds nominal 200, 100, 50, 25 mA respectively over fixed 25 mA. These are circuit requirements, not verified switch ratings. |
| Pinout | Four independent SPST. OFF lands common LEDK FB. ON lands 1 N$4 R4 1 &#x03A9;, 2 N$1 R5 2.1 &#x03A9;, 3 N$3 R2 4.2 &#x03A9;, 4 N$2 R3 8.2 &#x03A9;. |





## Engineering drawings


[![Adafruit 6354 four-way half-pitch LED current selector (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No manufacturer order verified. Require verified rating at least 200 mA on pole 1 including live switching, thermal margin, low contact resistance, body and land check.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 5.4 mm |
| Height | 2.5 mm |
| Land Row Spacing | 7.7 mm |
| Length | 8 mm |
| Pitch | 1.27 mm |
| Width | 6.6 mm |






## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1OFF | 1OFF | passive |
| 1ON | 1ON | passive |
| 2OFF | 2OFF | passive |
| 2ON | 2ON | passive |
| 3OFF | 3OFF | passive |
| 3ON | 3ON | passive |
| 4OFF | 4OFF | passive |
| 4ON | 4ON | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_dip_switch_surface_mount_spst_4_position_recessed_actuator_tps61169_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `dip_switch` |
| 4 | `surface_mount` |
| 5 | `spst_4_position` |
| 6 | `recessed_actuator` |
| 7 | `tps61169_interface` |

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
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_dip_switch_surface_mount_spst_4_position_recessed_actuator_tps61169_interface)



[Browse this category](../../navigation/electronic/switch/dip_switch/surface_mount/spst_4_position/recessed_actuator/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).