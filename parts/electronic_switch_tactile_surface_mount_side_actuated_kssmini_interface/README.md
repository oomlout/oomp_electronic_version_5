# Microtouch KSSMINI side-actuated switch interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/tactile/surface_mount/side_actuated/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`8N5H6K`** or the three words **talk bridge return**.






## Drawing and model handoff

- **assembly** — Hold assembly. Measure initial and steady contact current during battery and USB operation, including MCU PF0 drive or clamp paths. Confirm reliable dry-circuit switching with the supplier or identify a lower-minimum switch. Check actuator clearance, force and rest state.
- **board evidence** — Adafruit Microtouch U2. Binary EAGLE KSSMINI / KSSMINISWITCH, converted board front placement &#x2212;90&#x00B0;. P$1 LIPO and P$2 REGEN. Two 1.70 &#x00D7; 3.70 mm lands at local X &#x2212;2.85 and +3.05. Littelfuse C&K KSS sheet pp. 1&#x2013;3 identifies a mechanically plausible KSS221G LFS (Y39A22110FP) SPST normally open momentary silver variant, 2.0 &#x00B1;0.5 N, 0.30 &#x00B1;0.15 mm travel. Adafruit's separate NeoKey Trinkey library lists KSS221GLFS only for its BTN_CK_KSS package. Neither proves the original Microtouch order.
- **dimensions** — Original silk body 6.0 &#x00D7; 4.2 mm and actuator end Y +2.90. Board centreline 2.00 mm from the left edge, X 186.9945 vs 184.9945 mm. Candidate body 5.5 &#x00D7; 3.5 mm, total 7.0 &#x00D7; 4.4 &#x00D7; 1.70 mm, nominal housing setback 0.25 mm and tip projects 0.65 mm beyond the edge. Candidate tip 2.50 mm wide vs 2.20 mm silk. Vendor p. 1 two 1.55 &#x00D7; 3.20 mm pads on 5.75 mm centres would fit within original lands at local X offset +0.10 mm. Check enclosure, actuator height, overtravel and force.
- **land pattern** — Original board data via ranked_intake --batch 601_1100 1003 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 1003. Approximate display only.
- **orientation** — Front at &#x2212;90&#x00B0;. Converted local actuator extends in +Y. Land P$1 at X &#x2212;2.85, P$2 at +3.05.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 1003, U2. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_switch_tactile_surface_mount_side_actuated_kssmini_interface` |
| Type | Switch |
| Package / style | tactile |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | P$1 LIPO and P$2 REGEN. REGEN connects LP298XS LDO0 pin 3, ATmega32U4 U$1 pin 41 PF0, R6 100 k&#x03A9; to ground, R14 10 k&#x03A9; to 5V and R16 10 k&#x03A9; to VCC. At an illustrative 4.2 V LIPO, R6 draws 42 &#x00B5;A. Even with both other rails at zero the resistor paths total just 882 &#x00B5;A. Actual load also depends on MCU state, regulator input, supply rails and population. The KSS minimum is 1 mA for both silver and gold contacts, with maxima of 50 and 10 mA respectively (p. 1). Reliable switching at the board load is unproven. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No verified order assigned. Exact KSS suffix, enclosure fit, switch force and guaranteed contact operation at low current.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Actuator Projection | 0.8 mm |
| Actuator Width | 2.2 mm |
| Estimated Height | 1.85 mm |
| Land Pitch | 5.9 mm |
| Outline Depth | 4.2 mm |
| Outline Width | 6 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_tactile_surface_mount_side_actuated_kssmini_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `tactile` |
| 4 | `surface_mount` |
| 5 | `side_actuated` |
| 6 | `kssmini_interface` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_tactile_surface_mount_side_actuated_kssmini_interface)



[Browse this category](../../navigation/electronic/switch/tactile/surface_mount/side_actuated/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).