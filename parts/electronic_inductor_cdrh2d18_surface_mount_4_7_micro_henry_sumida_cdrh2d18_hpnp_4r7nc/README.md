# Sumida CDRH2D18/HPNP-4R7NC 4.7 &#x00B5;H shielded high-power inductor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/inductor/cdrh2d18/surface_mount/4_7_micro_henry/sumida/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`35PGRQ`** or the three words **extend off since**.






## Drawing and model handoff

- **assembly** — Verify clearance for taller 2.0 mm maximum body and diagonal envelope before fitting. Check boost peak, RMS current, DCR, ambient and thermal rise. The 1.20 A value is not a guaranteed continuous limit over temperature. Account for saturation at 0.90 A at 100 &#x00B0;C.
- **board evidence** — SparkFun LiPower Boost Converter L1 R270 labelled 4.7uH, 1.2A. Original EAGLE CDRH2D09 P$1 N$2, P$2 VIN at X &#x00B1;1.50 mm. The footprint description also identifies CDRH2D18. Original lands match Sumida p. 2 exactly. The HP order meets both stated values at 20 &#x00B0;C. Original purchasing suffix unknown.
- **dimensions** — Body 3.0 &#x00B1;0.2 mm square excluding terminals, oriented 45&#x00B0; to the land axis. Height 1.8 mm reference, 2.0 maximum. Electrode span 3.3 &#x00B1;0.2 mm, width 1.0 &#x00B1;0.1 mm, perpendicular diagonal 4.5 mm maximum. Display envelope in terminal axes, nominal Y span estimated from drawing.
- **land pattern** — Sumida p. 2. Copper lands 1.30 mm square, 1.70 mm clear gap, overall 4.30 mm, centres X &#x00B1;1.50 mm. Rectangular fabrication envelope conservatively includes the 4.5 mm maximum cross-axis diagonal.
- **marking** — Exact 4R7NC row on p. 3 specifies G. No production codes. Letter orientation and style illustrative.
- **model reference** — Sumida pp. 1&#x2013;2. Display model with chamfered shield, round ferrite cap and folded contacts in the horizontal land axes. Local radii, top disc, sidewalls, exposed metal and diagonal Y extent approximated from drawing.
- **orientation** — Top view, rotate p. 2 counterclockwise 45&#x00B0; for horizontal lands. Use the 4.7 to 15 &#x00B5;H connection drawing. Nonpolar. Number 1 left and 2 right for board reference.
- **package reference** — Sumida CDRH2D18/HP, 2022-02-15. PDF p. 1 dimensions and package, p. 2 land pattern and connections, p. 3 model row, stamp and current criteria.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Sumida |
| OOMP ID | `electronic_inductor_cdrh2d18_surface_mount_4_7_micro_henry_sumida_cdrh2d18_hpnp_4r7nc` |
| Type | Inductor |
| Package / style | cdrh2d18 |
| Outline | 3.3 &#x00D7; 3.65 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Dc resistance | 140 m&#x03A9; maximum, 110 m&#x03A9; typical at 20 &#x00B0;C |
| Inductance | 4.7 &#x00B5;H &#x00B1;30% at 100 kHz |
| Operating temperature | &#x2212;40 to +105 &#x00B0;C including self heating |
| Packaging | 7 inch reel, 1000 pieces, MSL 1, heat endurance peak 260 &#x00B0;C. The soldering temperature chart peaks at 245 &#x00B0;C on p. 3. |
| Saturation current | 1.20 A at 20 &#x00B0;C, 0.90 A at 100 &#x00B0;C at 65% retained inductance |
| Temperature rise current | 1.20 A typical at 40 &#x00B0;C rise from 20 &#x00B0;C ambient |





## Engineering drawings


[![Sumida CDRH2D18/HPNP-4R7NC 4.7 &#x00B5;H shielded high-power inductor A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 3.0 mm |
| Body Width | 3.0 mm |
| Electrode Span | 3.3 mm |
| Electrode Width | 1.0 mm |
| Height | 1.8 mm |
| Length | 3.3 mm |
| Maximum Diagonal | 4.5 mm |
| Maximum Height | 2.0 mm |
| Width | 3.65 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CDRH2D18/HPNP-4R7NC` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | L1 | passive |
| 2 | L2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://products.sumida.com/products/pdf/CDRH2D18HP_Ver2.0_E.pdf)



Sumida CDRH2D18/HP, 2022-02-15. PDF p. 1 dimensions and package, p. 2 land pattern and connections, p. 3 model row, stamp and current criteria.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_inductor_cdrh2d18_surface_mount_4_7_micro_henry_sumida_cdrh2d18_hpnp_4r7nc)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `inductor` |
| 3 | `cdrh2d18` |
| 4 | `surface_mount` |
| 5 | `4_7_micro_henry` |
| 14 | `sumida` |
| 15 | `cdrh2d18_hpnp_4r7nc` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_inductor_cdrh2d18_surface_mount_4_7_micro_henry_sumida_cdrh2d18_hpnp_4r7nc.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_inductor_cdrh2d18_surface_mount_4_7_micro_henry_sumida_cdrh2d18_hpnp_4r7nc.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **A4 engineering sheet** | <img src="data/drawings/a4_300.png" alt="A4 engineering sheet" width="160"> | [SVG](data/drawings/a4.svg) · [PDF](data/drawings/a4.pdf) · [PNG](data/drawings/a4.png) · [Preview](data/drawings/a4_300.png) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Package envelope dimensions** | <img src="data/drawings/dimensions_300.png" alt="Package envelope dimensions" width="160"> | [SVG](data/drawings/dimensions.svg) · [PNG](data/drawings/dimensions.png) · [Preview](data/drawings/dimensions_300.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **PCB pad numbers** | <img src="data/drawings/pad_map_300.png" alt="PCB pad numbers" width="160"> | [SVG](data/drawings/pad_map.svg) · [PNG](data/drawings/pad_map.png) · [Preview](data/drawings/pad_map_300.png) |
| **KiCad footprint coordinates in mm** | — | [CSV](data/drawings/pads.csv) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Front PCB placement** | <img src="data/drawings/placement_300.png" alt="Front PCB placement" width="160"> | [SVG](data/drawings/placement.svg) · [PNG](data/drawings/placement.png) · [Preview](data/drawings/placement_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_inductor_cdrh2d18_surface_mount_4_7_micro_henry_sumida_cdrh2d18_hpnp_4r7nc)



[Browse this category](../../navigation/electronic/inductor/cdrh2d18/surface_mount/4_7_micro_henry/sumida/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).