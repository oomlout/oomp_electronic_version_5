# Micro Crystal RV-3028-C7 32.768 kHz 1 ppm I2C real-time clock with crystal, commercial grade

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/clock_management/real_time_clock/son_8/micro_crystal/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`63M3VN`** or the three words **affair salad throw**.






## Drawing and model handoff

- **assembly** — Check backup source and charging configuration before enabling trickle charge. Review interrupt polarity and pull-up. Keep exposed signals clear of conductive lid.
- **board evidence** — SparkFun gator RTC U3 IC-14378. Pin 2 interrupt to reset net, 3/4 SCL/SDA, 6 backup, 7 at 3.3 V, pin 8 external event. CLKOUT unused. Grade inferred.
- **dimensions** — 1.5 x 3.2 mm, 0.8 maximum height. Pads 0.5 x 0.4. Lid electrically tied to VSS.
- **land pattern** — P. 107 recommends 0.8 x 0.5 at 1.2 between rows. KiCad uses 0.95 x 0.65 at 1.3. Source 0.8 x 0.5 at 1.6. Pitch 0.9 in all three. Check joint overlap.
- **marking** — P. 108 &#x00A7;8.2 confirms 3028 and index dot. Omit variable product date line including batch. Datasheet cover illustration uses a different legend.
- **model reference** — Application manual fig. 8.1 with palette from v1.3 datasheet. Corner relief, lid radii, plating thickness approximate.
- **orientation** — Rotate manual p. 108 top view clockwise for KiCad pin 1 northwest. Text on left towards pin 4.
- **package reference** — SON-8 ceramic C7. TA QC standard commercial. No assumption about proprietary reel number or automotive qualification.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Micro Crystal |
| OOMP ID | `electronic_ic_clock_management_real_time_clock_son_8_micro_crystal_rv_3028_c7_32_768khz_1ppm_ta_qc` |
| Type | IC |
| Package / style | son 8 |
| Outline | 1.5 &#x00D7; 3.2 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Calibration | &#x00B1;1 ppm at 25 C |
| Current | 45 nA typical at 3 V |
| Finish | Au flash |
| Interface | I2C |
| Supply | 1.1 to 5.5 V timekeeping |
| Temperature | -40 to +85 C |





## Engineering drawings


[![Micro Crystal RV-3028-C7 32.768 kHz 1 ppm I2C real-time clock with crystal, commercial grade A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.8 mm |
| Lead Pitch | 0.9 mm |
| Length | 1.5 mm |
| Width | 3.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RV-3028-C7 32.768KHZ 1PPM-TA-QC` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CLKOUT | output |
| 2 | ~{INT} | open_collector |
| 3 | SCL | input |
| 4 | SDA | bidirectional |
| 5 | VSS | power_in |
| 6 | VBACKUP | power_in |
| 7 | VDD | power_in |
| 8 | EVI | input |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microcrystal.com/en/products/real-time-clock-rtc-modules/rv-3028-c7)



Micro Crystal application manual pp. 7, 107&#x2013;108. Datasheet v1.3 in queue/301_600/evidence/484/summary.pdf. Commercial order https://www.digikey.com/en/products/detail/micro-crystal-ag/RV-3028-C7-32-768KHZ-1PPM-TA-QC/10431070 captured in product.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_clock_management_real_time_clock_son_8_micro_crystal_rv_3028_c7_32_768khz_1ppm_ta_qc)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `clock_management` |
| 4 | `real_time_clock` |
| 5 | `son_8` |
| 14 | `micro_crystal` |
| 15 | `rv_3028_c7_32_768khz_1ppm_ta_qc` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_clock_management_real_time_clock_son_8_micro_crystal_rv_3028_c7_32_768khz_1ppm_ta_qc.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_clock_management_real_time_clock_son_8_micro_crystal_rv_3028_c7_32_768khz_1ppm_ta_qc.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_clock_management_real_time_clock_son_8_micro_crystal_rv_3028_c7_32_768khz_1ppm_ta_qc)



[Browse this category](../../navigation/electronic/ic/clock_management/real_time_clock/son_8/micro_crystal/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).