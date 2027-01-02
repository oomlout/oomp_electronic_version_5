# MCC SIL2308-TP complementary 20 V N and P MOSFET pair SOT-23-6

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/transistor/sot_23_6/mosfet/dual_n_p_channel/enhancement_mode/20_volt/micro_commercial_components/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4XCJJP`** or the three words **layer assume valid**.






## Drawing and model handoff

- **assembly** — Check N and P orientation and gate limits separately. The two channel current maxima are not a simultaneous thermal rating.
- **board evidence** — Rank 56. All four use 0.55 &#x00D7; 0.80 lands with 2.40 mm between rows. Two are mirrored on back. Named pads map G1=1 S2=2 G2=3 D2=4 S1=5 D1=6. N source grounded and drain drives P gate, P source V_RAW and drain VOUT.
- **dimensions** — Length 2.70&#x2013;3.10, body width 1.30&#x2013;1.80, lead span 2.20&#x2013;3.20, height 0.75&#x2013;1.30 mm. Midpoints tabulated for illustration. Pitch 0.95 mm.
- **land pattern** — KiCad six 1.325 &#x00D7; 0.60 mm lands on 0.95 mm pitch with 2.275 mm between rows.
- **marking** — 2038 per MCC p. 1 and https://rs.jlcpcb.com/smt-static/inner/image/component/8821972063917965312-C669010/C669010-%E7%99%BD.jpg. Omit trace field. Rotate clockwise for KiCad pin 1 upper left.
- **model reference** — KiCad SOT-23-6 adjusted to 2.70 mm lead span and 1.025 mm height at the midpoints of the p. 1 ranges. Length 2.90 mm, pitch 0.95 mm.
- **orientation** — Top view. Lower row from left G1 S2 G2, upper row D1 S1 D2. Number 1 is G1.
- **package reference** — Six-terminal SOT23-6L, N-channel 1, P-channel 2. TP reel. Use p. 1 absolute gate limits, regardless of test voltages on later pages.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Micro Commercial Components |
| OOMP ID | `electronic_transistor_sot_23_6_mosfet_dual_n_p_channel_enhancement_mode_20_volt_micro_commercial_components_sil2308_tp` |
| Type | Transistor |
| Package / style | sot 23 6 |
| Outline | 2.9 &#x00D7; 1.55 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Junction temperature | &#x2212;55 to +150 &#x00B0;C |
| N channel | 20 V, 5 A, gate &#x00B1;8 V. RDS(on) 38 m&#x03A9; max at 4.5 V, 4.5 A. |
| P channel | &#x2212;20 V, &#x2212;4 A, gate &#x00B1;12 V. RDS(on) 90 m&#x03A9; max at &#x2212;4.5 V, &#x2212;0.5 A. |





## Engineering drawings


[![MCC SIL2308-TP complementary 20 V N and P MOSFET pair SOT-23-6 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.025 mm |
| Lead Pitch | 0.95 mm |
| Lead Span | 2.7 mm |
| Length | 2.9 mm |
| Maximum Height | 1.3 mm |
| Width | 1.55 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SIL2308-TP` |
| JLCPCB | [`C669010`](https://jlcpcb.com/partdetail/C669010) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | G1 | input |
| 2 | S2 | passive |
| 3 | G2 | input |
| 4 | D2 | passive |
| 5 | S1 | passive |
| 6 | D1 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



MCC SIL2308 Rev.3-2-01012019. Ratings, internal structure, dimensions and marking p. 1, channel specifications pp. 2&#x2013;3, packaging p. 6.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_transistor_sot_23_6_mosfet_dual_n_p_channel_enhancement_mode_20_volt_micro_commercial_components_sil2308_tp)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `transistor` |
| 3 | `sot_23_6` |
| 4 | `mosfet` |
| 5 | `dual_n_p_channel` |
| 6 | `enhancement_mode` |
| 7 | `20_volt` |
| 14 | `micro_commercial_components` |
| 15 | `sil2308_tp` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_transistor_sot_23_6_mosfet_dual_n_p_channel_enhancement_mode_20_volt_micro_commercial_components_sil2308_tp.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_transistor_sot_23_6_mosfet_dual_n_p_channel_enhancement_mode_20_volt_micro_commercial_components_sil2308_tp.kicad_mod) |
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
| **Sot-23-6** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-23-6.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_transistor_sot_23_6_mosfet_dual_n_p_channel_enhancement_mode_20_volt_micro_commercial_components_sil2308_tp)



[Browse this category](../../navigation/electronic/transistor/sot_23_6/mosfet/dual_n_p_channel/enhancement_mode/20_volt/micro_commercial_components/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).