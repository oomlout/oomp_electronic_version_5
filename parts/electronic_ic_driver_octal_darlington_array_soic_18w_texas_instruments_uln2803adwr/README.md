# Texas Instruments ULN2803ADWR octal Darlington low-side driver, wide SOIC-18

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/octal_darlington_array/soic_18w/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`54P0JD`** or the three words **lock topic success**.






## Drawing and model handoff

- **assembly** — COM is the clamp cathode. Check VCC and LED load path, logic drive voltage, per-row limiting, duty and shared package dissipation.
- **board evidence** — SparkFun RG medium matrix ULN1 SO18L. ROW1&#x2013;8 inputs on 1&#x2013;8, 9 ground, 10 VCC, outputs ROW_8 through ROW_1 on 11&#x2013;18. Existing 2.032 &#x00D7; 0.6604 pads at 9.8044 row spacing cover model feet.
- **dimensions** — TI DW p. 19. Body 11.35&#x2013;11.75 &#x00D7; 7.40&#x2013;7.60, span 9.97&#x2013;10.63, height 2.65 max, pitch 1.27. Do not use N package.
- **land pattern** — KiCad 2.05 &#x00D7; 0.60 on 9.30 row centres. Confirm stencil for chosen process. TI p. 19 outline, no land pattern assumed.
- **marking** — Addendum p. 14 specifies ULN2803A. C9683 photo.jpg shows this middle row parallel to long side with index at lower left when read. Omit logo, production string and G4 suffix.
- **model reference** — KiCad SOIC-18W measured 10.30 &#x00D7; 11.55 &#x00D7; 2.75. Scale display Z to 2.65 max. Foot 0.578 &#x00D7; 0.41 and pin-one recess verified.
- **orientation** — Top index pin 1 at upper left, GND 9 lower left. KiCad I1&#x2013;8 correspond to TI 1B&#x2013;8B. O8&#x2013;1 are collectors 8C&#x2013;1C.
- **package reference** — TI DW 18-pin wide SOIC reel of 2000 per PDF p. 14. Selected for SO18L board. Manufacturer and reel suffix not explicit in source design.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_driver_octal_darlington_array_soic_18w_texas_instruments_uln2803adwr` |
| Type | IC |
| Package / style | soic 18w |
| Outline | 11.55 &#x00D7; 7.5 mm |
| Documented pins | 18 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Collector current | 500 mA single output rating, derate for duty cycle and active outputs |
| Collector emitter voltage | 0 to 50 V |
| Interface | Eight 2.7 k&#x03A9; inputs for TTL or 5 V CMOS, high turns corresponding sink on |
| Temperature | &#x2212;40 to 85 &#x00B0;C |





## Engineering drawings


[![Texas Instruments ULN2803ADWR octal Darlington low-side driver, wide SOIC-18 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.65 mm |
| Lead Pitch | 1.27 mm |
| Length | 11.55 mm |
| Maximum Height | 2.65 mm |
| Overall Width Across Leads | 10.3 mm |
| Width | 7.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ULN2803ADWR` |
| JLCPCB | [`C9683`](https://jlcpcb.com/partdetail/C9683) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | I1 | input |
| 2 | I2 | input |
| 3 | I3 | input |
| 4 | I4 | input |
| 5 | I5 | input |
| 6 | I6 | input |
| 7 | I7 | input |
| 8 | I8 | input |
| 9 | GND | power_in |
| 10 | COM | passive |
| 11 | O8 | open_collector |
| 12 | O7 | open_collector |
| 13 | O6 | open_collector |
| 14 | O5 | open_collector |
| 15 | O4 | open_collector |
| 16 | O3 | open_collector |
| 17 | O2 | open_collector |
| 18 | O1 | open_collector |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI SLRS049H pp. 1, 3&#x2013;5, 14, 19 and C9683 front image in queue/301_600/evidence/592/. Historical datasheet from LCSC. Verify lifecycle before purchase.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_octal_darlington_array_soic_18w_texas_instruments_uln2803adwr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `octal_darlington_array` |
| 5 | `soic_18w` |
| 14 | `texas_instruments` |
| 15 | `uln2803adwr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_octal_darlington_array_soic_18w_texas_instruments_uln2803adwr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_octal_darlington_array_soic_18w_texas_instruments_uln2803adwr.kicad_mod) |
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
| **Soic-18w 7.5x11.6mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-18W_7.5x11.6mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_octal_darlington_array_soic_18w_texas_instruments_uln2803adwr)



[Browse this category](../../navigation/electronic/ic/driver/octal_darlington_array/soic_18w/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).