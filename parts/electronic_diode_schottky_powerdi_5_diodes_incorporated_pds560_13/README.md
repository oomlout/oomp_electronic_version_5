# Diodes Incorporated PDS560-13 60 V 5 A Schottky barrier rectifier PowerDI5

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/diode/schottky/powerdi_5/diodes_incorporated/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9J73SI`** or the three words **violin oven cheap**.






## Drawing and model handoff

- **assembly** — Route copper to both anode pads. Check cathode heat spreading and current derating. Avoid importing raw pin numbers from a three-pin library.
- **board evidence** — Adafruit Qualia Driver D1 value PDS560-13. Cathode C connects to 20V. Both anodes share switch net N$25 with Q1 pad 4 and L1 P$2.
- **dimensions** — Lead span 6.40&#x2013;6.60, body 5.30&#x2013;5.45 &#x00D7; 3.90&#x2013;4.05, height 1.05&#x2013;1.15. Anode pair on 1.84 centres.
- **land pattern** — KiCad large pad 4.86 &#x00D7; 3.36 and two 1.40 &#x00D7; 1.39 on 1.84 centres. Gap 0.852 as p. 4. Matches the Adafruit POWERDI-5 lands after rotation and origin translation.
- **marking** — Page 1 and C96109 show S560 near the paired anodes and a central manufacturer mark. Omit YYWW and the factory designator. No cathode stripe.
- **model reference** — Typical PowerDI5 dimensions on p. 4 with separate plated leads, exposed paddle and drafted moulding. Lead tip relief, standoff, edge breaks and maker mark strokes are illustrative.
- **orientation** — KiCad pad 1 K is the large underside heatsink, pad 2 A occurs twice. With S560 upright both anodes are at the top. Join both on the PCB. Map EAGLE C to 1 and A1/A2 to 2 by function.
- **package reference** — PowerDI5 single rectifier, matte tin over copper. Order -13 is a 5000 piece reel.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Diodes Incorporated |
| OOMP ID | `electronic_diode_schottky_powerdi_5_diodes_incorporated_pds560_13` |
| Type | Diode |
| Package / style | powerdi 5 |
| Outline | 6.51 &#x00D7; 3.966 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Average forward current | 5 A single phase half wave at 60 Hz. Derate 20% for capacitive load. |
| Forward voltage | 0.67 V max at 5 A and TS = +25 &#x00B0;C per p. 2. The p. 1 summary gives a conflicting 0.60 V. |
| Reverse current | 150 &#x00B5;A max at 60 V and TS = +25 &#x00B0;C, short pulse |
| Reverse voltage | 60 V repetitive peak |
| Surge current | 150 A non-repetitive 8.3 ms half sine superimposed on rated load |





## Engineering drawings


[![Diodes Incorporated PDS560-13 60 V 5 A Schottky barrier rectifier PowerDI5 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Anode Width | 0.89 mm |
| Body Length | 5.37 mm |
| Cathode Width | 1.78 mm |
| Exposed Pad Length | 3.549 mm |
| Exposed Pad Width | 3.054 mm |
| Height | 1.1 mm |
| Length | 6.51 mm |
| Maximum Height | 1.15 mm |
| Terminal Pitch | 1.84 mm |
| Width | 3.966 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PDS560-13` |
| JLCPCB | [`C96109`](https://jlcpcb.com/partdetail/C96109) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | K | passive |
| 2 | A | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Diodes Incorporated DS30480 Rev. 17-2, September 2018, pp. 1, 2 and 4. LCSC C96109 photograph in queue/301_600/evidence/565/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_diode_schottky_powerdi_5_diodes_incorporated_pds560_13)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `diode` |
| 3 | `schottky` |
| 4 | `powerdi_5` |
| 14 | `diodes_incorporated` |
| 15 | `pds560_13` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_diode_schottky_powerdi_5_diodes_incorporated_pds560_13.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_diode_schottky_powerdi_5_diodes_incorporated_pds560_13.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_diode_schottky_powerdi_5_diodes_incorporated_pds560_13)



[Browse this category](../../navigation/electronic/diode/schottky/powerdi_5/diodes_incorporated/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).