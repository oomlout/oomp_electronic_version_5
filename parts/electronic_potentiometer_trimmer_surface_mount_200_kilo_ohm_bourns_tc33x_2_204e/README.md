# Bourns TC33X-2-204E 200 k&#x03A9; 3 mm SMT top-adjust trimmer with rotational stop

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/potentiometer/trimmer/surface_mount/200_kilo_ohm/bourns/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`61O8VH`** or the three words **online retire subway**.






## Drawing and model handoff

- **assembly** — Allow access for 1.7 mm cross tool. Verify stop, initial setting and wiper direction before applying power. Reflow only, avoid aqueous cleaning and excessive force.
- **board evidence** — Adafruit TPL5110 and TPL5111 VR1 both specify 200k, TC33X-2. Pin 1 open, 2 N$1, 3 GND. E packaging proposed. LCSC description says 100 mW while Bourns p.1 gives 150 mW. Confirm applicable power rating.
- **dimensions** — Drawing p1 right. 3.0 &#x00D7; 3.8 mm plan, 1.2 mm nominal height, allow 3.6 mm diameter rotor sweep. General tolerance &#x00B1;0.3 mm.
- **land pattern** — TC33X-2 land drawing. Two 1.2 mm squares on 2 mm pitch and 1.6 &#x00D7; 1.5 mm wiper land with 1.9 mm between rows. Wiper inner edge 0.7 mm from centreline. KiCad TC33X rotated 90&#x00B0; CCW to match both source sites.
- **marking** — C5361820 front shows a dark 2 on the ceramic by the wiper. Model it directly on the substrate. Do not print the unconfirmed full ordering code.
- **model reference** — Drawing and C5361820 photos. Ceramic base, dark track, silver rotor with recessed cross and central eyelet. Shown at a single setting. Rotor pressings, track, film thicknesses and clips illustrative.
- **orientation** — Top view, 1 CCW lower left and 3 CW lower right in drawing, 2 wiper above. Rotate clockwise 90&#x00B0; into KiCad so 1 is upper left.
- **package reference** — Bourns TC33X-2 rotational stop, code 204, E 2500 per 7 inch reel. Surface mount, top adjustment.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Bourns |
| OOMP ID | `electronic_potentiometer_trimmer_surface_mount_200_kilo_ohm_bourns_tc33x_2_204e` |
| Type | Potentiometer |
| Package / style | trimmer |
| Outline | 3.8 &#x00D7; 3 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Adjustment angle | 270&#x00B0; &#x00B1;20&#x00B0; |
| Operating temperature | &#x2212;40 to +100 &#x00B0;C |
| Power rating | 0.15 W at 70 &#x00B0;C, 50 V DC maximum |
| Resistance ohm | 200000 |
| Temperature coefficient | &#x00B1;250 ppm/&#x00B0;C |
| Tolerance percent | 25 |





## Engineering drawings


[![Bourns TC33X-2-204E 200 k&#x03A9; 3 mm SMT top-adjust trimmer with rotational stop A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.2 mm |
| Length | 3.8 mm |
| Rotation Envelope Diameter | 3.6 mm |
| Slot Width | 0.5 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TC33X-2-204E` |
| JLCPCB | [`C5361820`](https://jlcpcb.com/partdetail/C5361820) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CCW | passive |
| 2 | Wiper | passive |
| 3 | CW | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TC33 rev. 08/19 page 1 right column TC33X-2, page 2 resistance code and ordering. LCSC C5361820 top and underside in queue/601_1200/evidence/722/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_potentiometer_trimmer_surface_mount_200_kilo_ohm_bourns_tc33x_2_204e)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `potentiometer` |
| 3 | `trimmer` |
| 4 | `surface_mount` |
| 5 | `200_kilo_ohm` |
| 14 | `bourns` |
| 15 | `tc33x_2_204e` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_potentiometer_trimmer_surface_mount_200_kilo_ohm_bourns_tc33x_2_204e.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_potentiometer_trimmer_surface_mount_200_kilo_ohm_bourns_tc33x_2_204e.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_potentiometer_trimmer_surface_mount_200_kilo_ohm_bourns_tc33x_2_204e)



[Browse this category](../../navigation/electronic/potentiometer/trimmer/surface_mount/200_kilo_ohm/bourns/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).