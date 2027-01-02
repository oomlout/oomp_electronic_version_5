# SparkFun Run Spot Run SPOT Connect docking interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/satellite/spot_connect/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`Y3FRYY`** or the three words **blue connect shy**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm whether the board receives salvaged hardware. Check antenna clearance, ground straps, power sequencing and UART direction.
- **board evidence** — SparkFun Run Spot Run U4 SPOT-CONNECT module has 36 named pads plus 11 unnumbered drill features. BT-RX receives SPOT-TX-3V, BT-TX on SPOT-RX-3V, multiple 3.3 V and GPS power nets. No module revision.
- **dimensions** — Four banks centred on X &#x00B1;23. Bank pairs separated by 4.3 and rows by 2. Three &#x00D8;2.5 board holes at (0,30) and (&#x00B1;17,&#x2212;30) and eight &#x00D8;1.2 holes. Display shows only a 56 &#x00D7; 65 &#x00D7; 1.6 example coupon with 0.035 lands. No assumed donor outline.
- **land pattern** — Original board data via ranked_intake --batch 601_1100 1015 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 1015. Approximate display only.
- **orientation** — Original R0. Local upper banks have 3 pairs each, lower left 4 pairs and lower right 8 pairs. EAGLE Y up. Lower right is the UART bank.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 1015, U4. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_module_satellite_spot_connect_run_spot_run_interface` |
| Type | Module |
| Package / style | satellite |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | BT-RX at +20.85,&#x2212;18 on SPOT-TX-3V and BT-TX at +25.15,&#x2212;18 on SPOT-RX-3V. 3.3V@1&#x2013;4, 3VMSP and BATT on 3.3V, five GND. Separate 1.8V-GPS, 3V-GPS and 3V-PIC. ON/OFF on active-low ON-3V. Remaining pads unrouted. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No verified order assigned. Evidence needed &#x2014; Module revision, donor order, detailed mating drawing and RF restrictions.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Alignment Drill | 1.2 mm |
| Contact Count | 36 mm |
| Contact Pitch | 2 mm |
| Land Length | 2.7 mm |
| Land Width | 0.8 mm |
| Mount Drill | 2.5 mm |
| Paired Spacing | 4.3 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_satellite_spot_connect_run_spot_run_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `satellite` |
| 4 | `spot_connect` |
| 5 | `run_spot_run_interface` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_satellite_spot_connect_run_spot_run_interface)



[Browse this category](../../navigation/electronic/module/satellite/spot_connect/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).