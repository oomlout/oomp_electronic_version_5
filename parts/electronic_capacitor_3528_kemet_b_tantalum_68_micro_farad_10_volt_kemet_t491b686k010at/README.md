# KEMET T491B686K010AT solid tantalum capacitor, 68 &#x00B5;F &#x00B1;10%, 10 V, EIA 3528-21

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/capacitor/3528_kemet_b/tantalum/68_micro_farad/10_volt/kemet/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`952BKU`** or the three words **tumble cactus auction**.






## Drawing and model handoff

- **assembly** — Check polarity and land overlap per side, converter ESR stability and inrush. Verify voltage and required dielectric on four generic sites. 5 V already reaches 50% of rating before transients. Confirm VCC and VOUT limits and 2.1 mm height clearance.
- **board evidence** — Five 68 &#x00B5;F sites with grounded cathodes. Only Red Stick CAP-10790 explicitly calls for 10 V &#x00B1;10% tantalum. Two NCP1402 sites, Mr Roboto and LilyPad are generic. EAGLE 1.2 &#x00D7; 2.5 lands on 3.3 centres. Four packages have anode at right, LilyPad below in KiCad plan view. Mr Roboto uses mirrored placement.
- **dimensions** — 3.50 &#x00D7; 2.80 &#x00D7; 1.90 mm each &#x00B1;0.20. Terminal width 2.2 &#x00B1;0.1.
- **land pattern** — P. 15 median 1.80 &#x00D7; 2.23 with 1.12 gap. KiCad 1.34 &#x00D7; 2.39 with 1.74 gap. Review toe and heel coverage.
- **marking** — P. 17 and C1953132 photo show 686 over 10 with a KEMET emblem. Rotate 90&#x00B0; CCW from stripe at top to stripe left. Omit KEMET emblem and date.
- **model reference** — KiCad Kemet B, adjust 2.10 mm maximum height to 1.90 nominal. Epoxy and ink shades approximate.
- **orientation** — Positive stripe and bevel at left, KiCad pad 1 anode. Right pad 2 cathode.
- **package reference** — Industrial MnO&#x2082; T491 B. K tolerance, T matte tin. Red Stick explicitly requests 10 V.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | KEMET |
| OOMP ID | `electronic_capacitor_3528_kemet_b_tantalum_68_micro_farad_10_volt_kemet_t491b686k010at` |
| Type | Capacitor |
| Package / style | 3528 kemet b |
| Outline | 3.50 &#x00D7; 2.80 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Application voltage | 50% of rating through 85 &#x00B0;C, 33% at 125 &#x00B0;C recommended |
| Capacitance | 68 &#x00B5;F &#x00B1;10% at 120 Hz |
| Esr | 1.0 &#x03A9; maximum at 100 kHz |
| Leakage current | 6.8 &#x00B5;A maximum |
| Operating temperature | &#x2212;55 to +125 &#x00B0;C with derating |
| Rated voltage | 10 V DC |





## Engineering drawings


[![KEMET T491B686K010AT solid tantalum capacitor, 68 &#x00B5;F &#x00B1;10%, 10 V, EIA 3528-21 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.9 mm |
| Length | 3.5 mm |
| Termination Width | 2.2 mm |
| Width | 2.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `T491B686K010AT` |
| JLCPCB | [`C1953132`](https://jlcpcb.com/partdetail/C1953132) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | + | passive |
| 2 | - | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



KEMET T2005_T491 5/8/2017. Order p. 2, B dimensions p. 4, T491B686 010 row p. 8, derating p. 14, lands p. 15 and markings p. 17. LCSC C1953132 photo in queue/601_1100/evidence/615/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_capacitor_3528_kemet_b_tantalum_68_micro_farad_10_volt_kemet_t491b686k010at)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `capacitor` |
| 3 | `3528_kemet_b` |
| 4 | `tantalum` |
| 5 | `68_micro_farad` |
| 6 | `10_volt` |
| 14 | `kemet` |
| 15 | `t491b686k010at` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_capacitor_3528_kemet_b_tantalum_68_micro_farad_10_volt_kemet_t491b686k010at.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_capacitor_3528_kemet_b_tantalum_68_micro_farad_10_volt_kemet_t491b686k010at.kicad_mod) |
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
| **Cp eia-3528-21 kemet-b** | — | [STEP](data/kicad_models/Capacitor_Tantalum_SMD.3dshapes/CP_EIA-3528-21_Kemet-B.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_capacitor_3528_kemet_b_tantalum_68_micro_farad_10_volt_kemet_t491b686k010at)



[Browse this category](../../navigation/electronic/capacitor/3528_kemet_b/tantalum/68_micro_farad/10_volt/kemet/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).