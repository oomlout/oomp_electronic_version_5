# Murata CSTCE16M0V53-R0 16 MHz ceramic resonator with 15 pF load capacitors

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/crystal/3213/surface_mount/3_pin/ceramic_resonator/16_mhz/15_pf/murata_electronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6PGQ2I`** or the three words **program dance lucky**.






## Drawing and model handoff

- **assembly** — Verify pad overlap, load and frequency on the actual board. Murata warns against washing or coating non-hermetic CERALOCK packages.
- **board evidence** — Guide rank 5. Four named boards use 1.00 mm pitch instead of 0.95 mm. Other 23 references use approximately 1.20 mm pitch. All have ground at pad 2. Do not assign those wider footprints to this order.
- **dimensions** — 3.20 &#x00D7; 1.30 &#x00D7; 1.00 mm typical. Do not use the G-series height or land pitch.
- **land pattern** — P17E-18 PDF p. 7. Three 0.30 &#x00D7; 1.60 mm lands spaced 0.95 mm. The standard KiCad CSTxExxV master inspected here uses 1.20 mm pitch.
- **marking** — No fixed text confirmed by the p. 7 family diagram or legible on the C32180 listing photograph. Leave cap free of speculative lettering.
- **model reference** — Display based on the V-series dimensions and C32180 photograph. Rounded cap, wrap width and plating are illustrative. The stock KiCad model has a different 1.20 mm terminal pitch.
- **orientation** — Oscillator connections on 1 and 3. Ground centre terminal 2. Verify the oscillator circuit with the target MCU.
- **package reference** — CSTCE V series, 14 to 20 MHz range. Use the approval drawing before production.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Murata Electronics |
| OOMP ID | `electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_16_mhz_15_pf_murata_electronics_cstce16m0v53_r0` |
| Type | Crystal |
| Package / style | 3213 |
| Outline | 3.2 &#x00D7; 1.3 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Built in load capacitance | 15 pF |
| Frequency | 16 MHz |
| Frequency tolerance | &#x00B1;0.5% |
| Mode | Thickness longitudinal |
| Operating temperature | -20 to +80 &#x00B0;C |





## Engineering drawings


[![Murata CSTCE16M0V53-R0 16 MHz ceramic resonator with 15 pF load capacitors A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.0 mm |
| Land Pitch | 0.95 mm |
| Length | 3.2 mm |
| Width | 1.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CSTCE16M0V53-R0` |
| JLCPCB | [`C32180`](https://jlcpcb.com/partdetail/C32180) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OSC1 | passive |
| 2 | GND | passive |
| 3 | OSC2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Murata P17E-18 CERALOCK application manual, 2012-10-31. PDF pp. 6&#x2013;7 for V-series code, dimensions and lands, p. 16 for tolerances, p. 31 for the exact order. Typical family data.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_16_mhz_15_pf_murata_electronics_cstce16m0v53_r0)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `crystal` |
| 3 | `3213` |
| 4 | `surface_mount` |
| 5 | `3_pin` |
| 6 | `ceramic_resonator` |
| 7 | `16_mhz` |
| 8 | `15_pf` |
| 14 | `murata_electronics` |
| 15 | `cstce16m0v53_r0` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_16_mhz_15_pf_murata_electronics_cstce16m0v53_r0.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_16_mhz_15_pf_murata_electronics_cstce16m0v53_r0.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_16_mhz_15_pf_murata_electronics_cstce16m0v53_r0)



[Browse this category](../../navigation/electronic/crystal/3213/surface_mount/3_pin/ceramic_resonator/16_mhz/15_pf/murata_electronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).