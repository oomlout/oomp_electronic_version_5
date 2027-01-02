# Texas Instruments LMR33630BRNXR 3 A 1.4 MHz adjustable synchronous buck converter, VQFN-HR-12

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/buck_converter/vqfn_hr_12/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2GFFDB`** or the three words **discover patch hat**.






## Drawing and model handoff

- **assembly** — Confirm frequency and pack. L2 agrees with B in TI Table 9-4 but board image and library do not establish suffix. Verify loop, switching current, paste, clearance and dissipation. Keep 12 off ground.
- **board evidence** — QwiicBus MidPoint COM-18000 U3 VREG-15445. 1/6/11 GND, 2/9/10 VREG_IN. C9 100 nF to SW from BOOT. 3 and 12 SW to L2 2.2 &#x00B5;H. FB via 100 k&#x03A9; and 43 k&#x03A9; gives about 3.33 V. PG via R3 100 k&#x03A9; to VCC with C5 1 &#x00B5;F.
- **dimensions** — 2.00 &#x00D7; 3.00 &#x00B1;0.10 mm, height 0.8&#x2013;1.0. Terminals 0.25 &#x00D7; 0.40 nominal. SW 0.25 &#x00D7; 1.625. Mixed 0.65 and 0.50 pitch.
- **land pattern** — KiCad RNX0012C has 12 numbered pads despite VQFN-14 in filename. TI and KiCad 0.60 &#x00D7; 0.25, switch 0.25 &#x00D7; 1.825 at Y &#x2212;0.7875. Separate KiCad stencil 0.23 &#x00D7; 1.71. EAGLE switch 0.25 &#x00D7; 1.824 at &#x2212;0.788, full paste.
- **marking** — 33630B per p. 41 and C2071384 upper line. Rotate clockwise with index upper left. Omit TI and production codes.
- **model reference** — RNX0012C outline p. 51. C2071384 reverse confirms long switch contact and rounded ends. Wall metal and index illustrative. No local STEP.
- **orientation** — PGND 1 top left. Pad 12 long SW at top centre. Per Table 6-1 NC 3 is internally open but MUST connect to SW 12 on PCB, so 3 is passive. AGND 6 joins system ground.
- **package reference** — TI RNX0012C VQFN-HR per pp. 51&#x2013;53. Also check RNX0012B pp. 48&#x2013;50 for actual lot.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_power_management_buck_converter_vqfn_hr_12_texas_instruments_lmr33630brnxr` |
| Type | IC |
| Package / style | vqfn hr 12 |
| Outline | 2.0 &#x00D7; 3.0 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Enable | Active high. Do not float. |
| Input voltage | 3.8 to 36 V |
| Output current | 3 A maximum with thermal and ripple limits |
| Output voltage | 1 to 24 V adjustable, subject to duty cycle |
| Power good | Open drain, high when pulled up and output good |
| Switching frequency | 1.4 MHz nominal |
| Temperature | &#x2212;40 to +125 &#x00B0;C |





## Engineering drawings


[![Texas Instruments LMR33630BRNXR 3 A 1.4 MHz adjustable synchronous buck converter, VQFN-HR-12 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.9 mm |
| Length | 2.0 mm |
| Maximum Height | 1.0 mm |
| Sw Terminal Length | 1.625 mm |
| Sw Terminal Width | 0.25 mm |
| Terminal Length | 0.4 mm |
| Terminal Width | 0.25 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LMR33630BRNXR` |
| JLCPCB | [`C2071384`](https://jlcpcb.com/partdetail/C2071384) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PGND | power_in |
| 2 | VIN | power_in |
| 3 | NC | passive |
| 4 | BOOT | passive |
| 5 | VCC | power_out |
| 6 | AGND | power_in |
| 7 | FB | input |
| 8 | PG | open_collector |
| 9 | EN | input |
| 10 | VIN | power_in |
| 11 | PGND | power_in |
| 12 | SW | power_out |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI SNVSAN3F pp. 4&#x2013;6, 31, 41 and 51&#x2013;53. RNX 12-terminal package. B frequency inferred for board from Table 9-4. TI marking and C2071384 confirm the catalogue order only.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_buck_converter_vqfn_hr_12_texas_instruments_lmr33630brnxr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `buck_converter` |
| 5 | `vqfn_hr_12` |
| 14 | `texas_instruments` |
| 15 | `lmr33630brnxr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_power_management_buck_converter_vqfn_hr_12_texas_instruments_lmr33630brnxr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_buck_converter_vqfn_hr_12_texas_instruments_lmr33630brnxr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_buck_converter_vqfn_hr_12_texas_instruments_lmr33630brnxr)



[Browse this category](../../navigation/electronic/ic/power_management/buck_converter/vqfn_hr_12/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).