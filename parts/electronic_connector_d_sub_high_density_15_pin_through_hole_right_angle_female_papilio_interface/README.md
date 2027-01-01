# Papilio Wing right-angle high-density VGA socket interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/d_sub/high_density/15_pin/through_hole/right_angle/female/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`60UHZZ`** or the three words **omit add whisper**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check female mating face, shell retention, jack screws, setback and differential between legacy pitch and vendor drawing.
- **board evidence** — Papilio VGA Wing JP3 R90. SparkFun library identifies a right-angle through-hole VGA female. Three rows of five pins, RGB 1&#x2013;3 and sync on 13/14. Two G1/G2 3.302 mm mounting holes are 25 mm apart.
- **dimensions** — Layers 21 and 51 give 30.8 width and depth from Y &#x2212;9.65 to +12.587 including shell. Three &#x00D8;1.016 rows separated by 2.54. &#x00D8;3.302 mounting pair at X &#x00B1;12.5. Model estimates height 12.5, socket aperture and 3 through-hole projection.
- **land pattern** — Original board data via ranked_intake --batch 601_1100 1000 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 1000. Approximate display only.
- **orientation** — EAGLE R90. Local mating end +Y. Contacts 1&#x2013;5 and 11&#x2013;15 start at X &#x2212;4.32, middle row 6&#x2013;10 at &#x2212;5.46. Row Y values &#x2212;7.62, &#x2212;5.08, &#x2212;2.54 respectively for 1&#x2013;5, 6&#x2013;10 and 11&#x2013;15. Confirm front-face numbering.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 1000, JP3. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_d_sub_high_density_15_pin_through_hole_right_angle_female_papilio_interface` |
| Type | Connector |
| Package / style | d sub |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | 1 RED, 2 GREEN, 3 BLUE. Grounds 6/7/8/10/11. 13 N$2 and 14 N$3 for sync. 4/5/9/12/15, G1 and G2 unrouted. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No verified order assigned. Evidence needed &#x2014; Exact high-density DE-15 socket and installation drawing.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Estimated Body Height | 12.5 mm |
| Mount Drill | 3.302 mm |
| Mount Pitch | 25 mm |
| Outline Width | 30.8 mm |
| Overall Depth | 22.237 mm |
| Row Pitch | 2.54 mm |
| Terminal Drill | 1.016 mm |
| Terminal Pitch | 2.29 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_d_sub_high_density_15_pin_through_hole_right_angle_female_papilio_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `d_sub` |
| 4 | `high_density` |
| 5 | `15_pin` |
| 6 | `through_hole` |
| 7 | `right_angle` |
| 8 | `female` |
| 9 | `papilio_interface` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_d_sub_high_density_15_pin_through_hole_right_angle_female_papilio_interface)



[Browse this category](../../navigation/electronic/connector/d_sub/high_density/15_pin/through_hole/right_angle/female/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).