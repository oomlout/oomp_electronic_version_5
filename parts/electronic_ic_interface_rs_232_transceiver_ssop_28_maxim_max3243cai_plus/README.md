# Maxim MAX3243CAI+ RS-232 transceiver with AutoShutdown, SSOP-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/rs_232_transceiver/ssop_28/maxim/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7BTKEG`** or the three words **rookie merge novel**.






## Drawing and model handoff

- **assembly** — Confirm FORCEOFF and FORCEON logic for shutdown mode and charge-pump capacitor sizes for the selected supply.
- **board evidence** — Rank 190 board order MAX3243CAI+ resolves the transposed MAX3243AIC value. R2OUTB open. Eagle lands 1.5 &#x00D7; 0.4 mm at &#x00B1;3.625 vs KiCad 1.9 &#x00D7; 0.4 at &#x00B1;3.5 mm.
- **dimensions** — Approximate 7.8 &#x00D7; 10.2 mm lead envelope and 2 mm height. Pitch 0.65 mm.
- **land pattern** — KiCad SSOP-28. Verify against Maxim 90-0095 before fabrication.
- **marking** — Legend unresolved. Pages 1 and 15 specify order and outline only. C1543823 has no readable device photograph. Preserve index and leave text blank.
- **model reference** — KiCad SSOP-28, Z scaled from 2.1 to 2.0 mm as an illustration. Check Maxim 21-0056 before mechanical use.
- **orientation** — C2+ pin 1 upper left in top view. Pin 28 C1+ is opposite.
- **package reference** — A28+1 SSOP. Exclude CUI TSSOP and CWI wide SO.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Maxim Integrated |
| OOMP ID | `electronic_ic_interface_rs_232_transceiver_ssop_28_maxim_max3243cai_plus` |
| Type | IC |
| Package / style | ssop 28 |
| Outline | 7.8 &#x00D7; 10.2 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Channels | 3 drivers, 5 receivers and always-active complementary R2OUTB |
| Supply voltage | 3.0 to 5.5 V |
| Temperature | 0 to +70 &#x00B0;C |





## Engineering drawings


[![Maxim MAX3243CAI+ RS-232 transceiver with AutoShutdown, SSOP-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 5.3 mm |
| Height | 2 mm |
| Lead Pitch | 0.65 mm |
| Length | 7.8 mm |
| Width | 10.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MAX3243CAI+` |
| JLCPCB | [`C1543823`](https://jlcpcb.com/partdetail/C1543823) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | C2+ | passive |
| 2 | C2- | passive |
| 3 | V- | power_out |
| 4 | R1IN | input |
| 5 | R2IN | input |
| 6 | R3IN | input |
| 7 | R4IN | input |
| 8 | R5IN | input |
| 9 | T1OUT | output |
| 10 | T2OUT | output |
| 11 | T3OUT | output |
| 12 | T3IN | input |
| 13 | T2IN | input |
| 14 | T1IN | input |
| 15 | R5OUT | output |
| 16 | R4OUT | output |
| 17 | R3OUT | output |
| 18 | R2OUT | output |
| 19 | R1OUT | output |
| 20 | R2OUTB | output |
| 21 | ~INVALID | output |
| 22 | ~FORCEOFF | input |
| 23 | FORCEON | input |
| 24 | C1- | passive |
| 25 | GND | power_in |
| 26 | VCC | power_in |
| 27 | V+ | power_out |
| 28 | C1+ | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Maxim 19-0306 Rev 10. MAX3243CAI commercial grade p. 1, pinout p. 14, A28+1 package p. 15. C1543823 lists the + order.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_rs_232_transceiver_ssop_28_maxim_max3243cai_plus)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `rs_232_transceiver` |
| 5 | `ssop_28` |
| 14 | `maxim` |
| 15 | `max3243cai_plus` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout and scale reference** | <img src="data/display_render/pinout_preview.webp" alt="Pinout and scale reference" width="160"> | [BLEND](data/display_render/pinout.blend) · [PNG](data/display_render/pinout.png) · [Preview](data/display_render/pinout_preview.webp) |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_rs_232_transceiver_ssop_28_maxim_max3243cai_plus.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_rs_232_transceiver_ssop_28_maxim_max3243cai_plus.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Pinout sources and scene settings** | — | [JSON](data/display_render/pinout_manifest.json) |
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
| **Ssop-28 5.3x10.2mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SSOP-28_5.3x10.2mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_rs_232_transceiver_ssop_28_maxim_max3243cai_plus)



[Browse this category](../../navigation/electronic/ic/interface/rs_232_transceiver/ssop_28/maxim/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).