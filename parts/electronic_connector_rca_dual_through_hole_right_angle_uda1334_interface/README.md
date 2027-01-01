# UDA1334 Bonnet dual RCA output socket interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/rca/dual/through_hole/right_angle/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`6VBJXP`** or the three words **quote music icon**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check which hole set the supplier part uses. Verify channel order, shielding, enclosure and panel edge.
- **board evidence** — Adafruit UDA1334 bonnet CONN2 AUDIO_DUAL_RCA uses eight holes. Both channel signals and returns have alternate plated locations, OUTL and OUTR each appear twice and AGND four times. Drill sizes range from 1.2 to 2.5 mm.
- **dimensions** — Layer 21 spans X &#x00B1;13.5 and Y 0 to +13. Round fronts drawn roughly &#x00D8;8.35 at &#x00B1;7, projecting 8.2. Estimated height 12 and lead projection 3.5. Model depicts only the primed alternative lead set.
- **land pattern** — Original board data via ranked_intake --batch 601_1100 1016 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 1016. Approximate display only.
- **orientation** — Face toward EAGLE &#x2212;Y. Left output on &#x2212;X. Primed ground pair X &#x00B1;7 at Y 5.5, signals &#x2212;3 and +11 at Y 10.25. Unprimed grounds X &#x2212;10.55/+3.55 at Y 5.5 and signals &#x2212;10.75/+3.55 at Y 12.75.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 1016, CONN2. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_rca_dual_through_hole_right_angle_uda1334_interface` |
| Type | Connector |
| Package / style | rca |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | L_SIG and L_SIG' OUTL, R_SIG and R_SIG' OUTR. Sleeve lands L_G, R_G, L_G' and R_G' all AGND. Primed pair drills &#x00D8;2.5 ground and &#x00D8;1.2 signal. Alternate drills &#x00D8;1.8 ground and &#x00D8;1.3 signal. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No verified order assigned. Evidence needed &#x2014; Dual jack drawing and manufacturer order distinguishing alternative pin sets.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Depth | 13 mm |
| Body Width | 27 mm |
| Channel Pitch | 14 mm |
| Estimated Front Projection | 8.2 mm |
| Estimated Height | 12 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_rca_dual_through_hole_right_angle_uda1334_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `rca` |
| 4 | `dual` |
| 5 | `through_hole` |
| 6 | `right_angle` |
| 7 | `uda1334_interface` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_rca_dual_through_hole_right_angle_uda1334_interface)



[Browse this category](../../navigation/electronic/connector/rca/dual/through_hole/right_angle/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).