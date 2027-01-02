# Skyworks AS179-92LF 20 MHz to 4 GHz GaAs SPDT RF switch, SC-70-6

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/rf/spdt_switch/sot_363/skyworks/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4HLNKS`** or the three words **indoor gallery denial**.






## Drawing and model handoff

- **assembly** — Verify EXT_PWR stays within recommended control levels, valid switch states at startup and antenna routing. Check RF layout and impedance before reuse.
- **board evidence** — SparkFun Artemis Global Tracker U5 IC-15047. J3 via C14 to IRIDIUM, J2 via C15 to GNSS, J1 via C16 to ANTENNA. All three 100 pF per Fig. 6 above 500 MHz. V1 EXT_PWR, V2 U12 output with R31 pull-down.
- **dimensions** — 2.00 &#x00B1;0.20 &#x00D7; 1.25 &#x00B1;0.10 body, 2.20 &#x00B1;0.20 lead span, 0.65 pitch, height 0.95 &#x00B1;0.15 mm.
- **land pattern** — KiCad 1.025 &#x00D7; 0.35 lands at &#x00B1;0.8375, SparkFun 0.95 &#x00D7; 0.45 at &#x00B1;1.10. Both 0.65 pitch. Verify toe and heel before substitution.
- **marking** — C83422 photograph shows S79 and pin one dimple lower left. No lot inferred.
- **model reference** — KiCad SOT-363 2.10 span within tolerance, use max height. Index and lettering approximate.
- **orientation** — Top view Fig. 8 pin one at lower left, rotate clockwise for J3 at upper left per KiCad. J1 is common.
- **package reference** — SC-70-6 per Fig. 8 and ordering information. No exposed pad.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Skyworks |
| OOMP ID | `electronic_ic_rf_spdt_switch_sot_363_skyworks_as179_92lf` |
| Type | IC |
| Package / style | sot 363 |
| Outline | 2.0 &#x00D7; 1.25 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Control high | 2 to 5 V |
| Control low | 0 to 0.2 V |
| Frequency | 20 MHz to 4 GHz |
| Function | V1 high and V2 low connects J1 to J3. Reverse controls for J1 to J2. Other states undefined. |
| Impedance | 50 &#x03A9; |





## Engineering drawings


[![Skyworks AS179-92LF 20 MHz to 4 GHz GaAs SPDT RF switch, SC-70-6 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.1 mm |
| Lead Pitch | 0.65 mm |
| Length | 2.0 mm |
| Maximum Height | 1.1 mm |
| Maximum Lead Span | 2.4 mm |
| Minimum Lead Span | 2.0 mm |
| Nominal Height | 0.95 mm |
| Nominal Lead Span | 2.2 mm |
| Width | 1.25 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AS179-92LF` |
| JLCPCB | [`C83422`](https://jlcpcb.com/partdetail/C83422) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | J3 | passive |
| 2 | GND | power_in |
| 3 | J2 | passive |
| 4 | V1 | input |
| 5 | J1 | passive |
| 6 | V2 | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Skyworks 200176H pp. 1&#x2013;3, 5&#x2013;8. Pin names per table 1, switch states per table 4, package per Fig. 8. C83422 top photo.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_rf_spdt_switch_sot_363_skyworks_as179_92lf)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `rf` |
| 4 | `spdt_switch` |
| 5 | `sot_363` |
| 14 | `skyworks` |
| 15 | `as179_92lf` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_rf_spdt_switch_sot_363_skyworks_as179_92lf.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_rf_spdt_switch_sot_363_skyworks_as179_92lf.kicad_mod) |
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
| **Sot-363 sc-70-6** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-363_SC-70-6.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_rf_spdt_switch_sot_363_skyworks_as179_92lf)



[Browse this category](../../navigation/electronic/ic/rf/spdt_switch/sot_363/skyworks/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).