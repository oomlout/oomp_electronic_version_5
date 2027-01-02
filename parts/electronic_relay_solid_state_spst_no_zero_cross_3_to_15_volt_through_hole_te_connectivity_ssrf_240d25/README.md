# TE Connectivity SSRF-240D25 zero-cross AC solid state relay, 3&#x2013;15 V control, integral heatsink

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/relay/solid_state/spst_no/zero_cross/3_to_15_volt/through_hole/te_connectivity/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6YND5W`** or the three words **raven main erase**.






## Drawing and model handoff

- **assembly** — Verify &#x2265;3 V across input under load after resistor and driver losses. Only 0.3 V nominal headroom. Review creepage, protection, PCB and terminal limits and thermal derating independently. No board-level 25 A claim.
- **board evidence** — SparkFun Qwiic Dual Solid State Relay K1/K2 COM-15155, 44.45 mm apart. Pins 1/2 to J4/J5 P2/P1 respectively. Pin 3 to 3.3 V, pin 4 through R2/R5 47 &#x03A9; to Q1/Q2.
- **dimensions** — 43.1 &#x00D7; 22.8, height 34.3 max plus 7.6 typical free leads. Drawing labels heatsink 1.6 inch and 38.1 mm inconsistently. Use 38.1 for illustration only.
- **land pattern** — P. 2 inch chain from pin 4 gives 5.08, 17.78, 27.94 mm. Retain EAGLE &#x00D8;1.651 drills and &#x00D8;2.8194 lands for &#x00D8;1 leads. Outline dimensions are reference only.
- **marking** — Tyco p. 1 photo confirms SSRF-240D25 on vertical face. Lettering modelled as separate solids. No top print, approvals, logo or batch codes. Series reference has a different artwork layout.
- **model reference** — Black epoxy case with four fins, side profile and spacing approximate. 18.3 mm from pin row to fin tips. Use a current mechanical print before release.
- **orientation** — Facing fins, 4 3 2 1 from left. PCB top with fins towards negative Y has 1 2 3 4 from left, DC plus on 3. Display shows the fin face.
- **package reference** — SSRF-240D25, ordinary zero-cross version. Suffix R denotes a different trigger.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | TE Connectivity |
| OOMP ID | `electronic_relay_solid_state_spst_no_zero_cross_3_to_15_volt_through_hole_te_connectivity_ssrf_240d25` |
| Type | Relay |
| Package / style | solid state |
| Outline | 43.1 &#x00D7; 22.8 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Control | 3&#x2013;15 V DC, 3 V must operate, 1 V release, 15 mA at 5 V |
| Current | 0.06&#x2013;25 A RMS with forced air and heatsink at or below 85 &#x00B0;C. Convection 10 A max through 25 &#x00B0;C ambient, derate above per p. 2. |
| Isolation | 4000 V RMS input to output |
| Load | 12&#x2013;280 V AC RMS, 47&#x2013;63 Hz |
| Switching | SPST NO paired SCR zero cross |
| Temperature | &#x2212;30 to +80 &#x00B0;C operating |





## Engineering drawings


[![TE Connectivity SSRF-240D25 zero-cross AC solid state relay, 3&#x2013;15 V control, integral heatsink A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 34.3 mm |
| Fin Span Reference | 38.1 mm |
| Height | 41.9 mm |
| Lead Diameter | 1.0 mm |
| Length | 43.1 mm |
| Tail Length | 7.6 mm |
| Width | 22.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SSRF-240D25` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | AC1 | passive |
| 2 | AC2 | passive |
| 3 | DC+ | passive |
| 4 | DC&#x2212; | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/sparkfun-qwiic-dual-solid-state-relay-hookup-guide/hardware-overview)



Tyco Electronics SSRF April 2009 pp. 1&#x2013;2 via SparkFun Qwiic Dual SSR guide. Order named in guide. See queue/601_1100/evidence/747/ for guide, board and DigiKey 2126937 series reference.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_relay_solid_state_spst_no_zero_cross_3_to_15_volt_through_hole_te_connectivity_ssrf_240d25)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `relay` |
| 3 | `solid_state` |
| 4 | `spst_no` |
| 5 | `zero_cross` |
| 6 | `3_to_15_volt` |
| 7 | `through_hole` |
| 14 | `te_connectivity` |
| 15 | `ssrf_240d25` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_relay_solid_state_spst_no_zero_cross_3_to_15_volt_through_hole_te_connectivity_ssrf_240d25.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_relay_solid_state_spst_no_zero_cross_3_to_15_volt_through_hole_te_connectivity_ssrf_240d25.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_relay_solid_state_spst_no_zero_cross_3_to_15_volt_through_hole_te_connectivity_ssrf_240d25)



[Browse this category](../../navigation/electronic/relay/solid_state/spst_no/zero_cross/3_to_15_volt/through_hole/te_connectivity/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).