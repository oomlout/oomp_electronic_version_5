# RP-SMA recessed edge jack (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/rp_sma/edge_mount/recessed/surface_mount/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`3DVTVD`** or the three words **fine climb siege**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify polarity, launch impedance, board thickness and copper clearance around both reliefs. Exclude straddle legs.
- **board evidence** — MicroMod LoRa WRL-18573 E1 CONN-15101. SparkFun guide and photo.jpg confirm RP-SMA jack with external thread, centre pin and recessed block. Same SMA-EDGE-SMD routing as #641 but opposite centre gender. Two explicit 0.8 mm PCB notes. From edge inward, shell lands 1.15 &#x00D7; 7 at X &#x00B1;4.25 and signal 0.90 &#x00D7; 2.20 at Y 8.10, all top without paste. Layer 46 routes 7.20 wide by 7 deep with reliefs to 8. Check copper clearance on all layers. Reject WRL-30232 in reference.jpg with straddle legs despite thickness match. Need actual mid-mount drawing with compatible launch and rout before assigning.
- **dimensions** — Route and land locations from board. Block height, thread profile and projection estimated. Board notes specify 0.8 mm.
- **land pattern** — See ranked_intake --batch 601_1100 794 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 794. Approximate illustration only.
- **orientation** — Thread faces out over board edge. Centre pin visible in product photo.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 794, E1. See queue/601_1100/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_rp_sma_edge_mount_recessed_surface_mount_jack` |
| Type | Connector |
| Package / style | rp sma |
| Documented pins | 2 |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Verify polarity, launch impedance, board thickness and copper clearance around both reliefs. Exclude straddle legs.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Estimated Block Width | 7 mm |
| Ground Land Spacing | 8.5 mm |
| Relief Depth | 8 mm |
| Routed Depth | 7 mm |
| Routed Width | 7.2 mm |
| Signal Offset | 8.1 mm |






## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | In | passive |
| 2 | Ext | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_rp_sma_edge_mount_recessed_surface_mount_jack)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `rp_sma` |
| 4 | `edge_mount` |
| 5 | `recessed` |
| 6 | `surface_mount` |
| 7 | `jack` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_rp_sma_edge_mount_recessed_surface_mount_jack.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_rp_sma_edge_mount_recessed_surface_mount_jack)



[Browse this category](../../navigation/electronic/connector/rp_sma/edge_mount/recessed/surface_mount/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).