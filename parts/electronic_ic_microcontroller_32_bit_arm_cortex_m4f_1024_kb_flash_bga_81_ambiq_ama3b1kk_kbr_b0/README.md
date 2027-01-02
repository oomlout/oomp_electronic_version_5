# Ambiq Apollo3 Blue AMA3B1KK-KBR-B0 Cortex-M4F Bluetooth LE SoC

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_arm_cortex_m4f_1024_kb_flash/bga_81/ambiq/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`759GZT`** or the three words **rescue cover water**.






## Drawing and model handoff

- **assembly** — Confirm silicon revision, firmware, bootloader and errata before substitution. Keep E4 open. Check converter networks, local decoupling, RF matching and crystal layout against reference design.
- **board evidence** — SparkFun Artemis U1 R90 IC-14228 AMBIQ-APOLLO3KBR. Checked all 81 names and locations against Fig. 1 including E4 NC, G3 NRST, A6 ADC_VREF, F7 SWDIO and G6 SWDCK. J2 grounded on this design. Source omits silicon revision.
- **dimensions** — 5 &#x00D7; 5 mm. Height 0.535&#x2013;0.800 nominal 0.665, standoff 0.155 nominal. 9 &#x00D7; 9 full grid, span 4.0 each way. Ball width 0.225&#x2013;0.325.
- **land pattern** — Replicate source BGA-81-5X5MM circular &#x00D8;0.254 lands at 0.50 pitch. Figure 106 ball opening refers to the package. Check PCB mask, escape routing and stencil independently.
- **marking** — A1 dot per p. 830. B0 bottom text row starts F per p. 941. Remaining characters unknown. DigiKey graphic has an illustrative family legend. Omit text and lot data.
- **model reference** — Nominal stack per pp. 830&#x2013;831. Green substrate and dark mould from listing illustration. Flattened balls, edge radius and dot size illustrative.
- **orientation** — Top view with A1 upper left at SIMOBUCK_SW. Rows A through H then J, columns 1&#x2013;9 left to right. Bottom drawing flips row order.
- **package reference** — Ambiq KBR 81-ball BGA on tape and reel. No exposed pad. Use the BGA column of Table 1, never CSP.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Ambiq |
| OOMP ID | `electronic_ic_microcontroller_32_bit_arm_cortex_m4f_1024_kb_flash_bga_81_ambiq_ama3b1kk_kbr_b0` |
| Type | IC |
| Package / style | bga 81 |
| Outline | 5.00 &#x00D7; 5.00 mm |
| Documented pins | 81 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Cpu | Arm Cortex-M4F |
| Flash | 1 MB |
| Gpio count | 50 |
| Main supply | 1.755&#x2013;3.63 V on VDDP, VDDH, VDDA, VDDB and VCC per Table 1174 |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Radio | Bluetooth Low Energy |
| Ram | 384 kB |





## Engineering drawings


[![Ambiq Apollo3 Blue AMA3B1KK-KBR-B0 Cortex-M4F Bluetooth LE SoC A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Ball Diameter | 0.25 mm |
| Height | 0.665 mm |
| Length | 5.0 mm |
| Maximum Height | 0.8 mm |
| Mould Height | 0.3 mm |
| Pitch | 0.5 mm |
| Standoff | 0.155 mm |
| Substrate Height | 0.21 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AMA3B1KK-KBR-B0` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A1 | SIMOBUCK_SW | power_out |
| A2 | SIMOBUCK_SWSEL | passive |
| A3 | VDDC | power_out |
| A4 | XO | output |
| A5 | GPIO29 | bidirectional |
| A6 | ADCVREF | passive |
| A7 | GPIO12 | bidirectional |
| A8 | GPIO25 | bidirectional |
| A9 | GPIO28 | bidirectional |
| B1 | VDDB | power_in |
| B2 | VDDP | power_in |
| B3 | VSSP | power_in |
| B4 | XI | input |
| B5 | GPIO11 | bidirectional |
| B6 | GPIO33 | bidirectional |
| B7 | GPIO13 | bidirectional |
| B8 | GPIO26 | bidirectional |
| B9 | GPIO27 | bidirectional |
| C1 | VDDBH | power_out |
| C2 | VSSB | power_in |
| C3 | GPIO19 | bidirectional |
| C4 | VDDA | power_in |
| C5 | GPIO18 | bidirectional |
| C6 | GPIO34 | bidirectional |
| C7 | GPIO15 | bidirectional |
| C8 | GPIO24 | bidirectional |
| C9 | GPIO22 | bidirectional |
| D1 | VDDBH_SW | passive |
| D2 | VDDF | power_out |
| D3 | GPIO17 | bidirectional |
| D4 | GPIO16 | bidirectional |
| D5 | GPIO31 | bidirectional |
| D6 | GPIO35 | bidirectional |
| D7 | GPIO14 | bidirectional |
| D8 | GPIO23 | bidirectional |
| D9 | GPIO4 | bidirectional |
| E1 | VDDS | power_in |
| E2 | VSS | power_in |
| E3 | VSSA | power_in |
| E4 | NC | no_connect |
| E5 | GPIO41 | bidirectional |
| E6 | GPIO32 | bidirectional |
| E7 | GPIO46 | bidirectional |
| E8 | GPIO6 | bidirectional |
| E9 | GPIO5 | bidirectional |
| F1 | XO32MP | output |
| F2 | VSSBA | power_in |
| F3 | VDDH | power_in |
| F4 | GPIO2 | bidirectional |
| F5 | GPIO45 | bidirectional |
| F6 | GPIO30 | bidirectional |
| F7 | GPIO21/SWDIO | bidirectional |
| F8 | GPIO8 | bidirectional |
| F9 | GPIO7 | bidirectional |
| G1 | XO32MM | input |
| G2 | VDCDCRF | power_in |
| G3 | ~{RSTN} | bidirectional |
| G4 | GPIO1 | bidirectional |
| G5 | GPIO3 | bidirectional |
| G6 | GPIO20/SWDCK | bidirectional |
| G7 | GPIO9 | bidirectional |
| G8 | GPIO10 | bidirectional |
| G9 | GPIO48 | bidirectional |
| H1 | VSSVCO | power_in |
| H2 | VSSS | power_in |
| H3 | DVDD | passive |
| H4 | GPIO0 | bidirectional |
| H5 | GPIO42 | bidirectional |
| H6 | GPIO36 | bidirectional |
| H7 | GPIO37 | bidirectional |
| H8 | GPIO49 | bidirectional |
| H9 | GPIO47 | bidirectional |
| J1 | RFIOP | bidirectional |
| J2 | RFIOM | bidirectional |
| J3 | TXEN | output |
| J4 | VCC | power_in |
| J5 | GPIO43 | bidirectional |
| J6 | GPIO38 | bidirectional |
| J7 | GPIO44 | bidirectional |
| J8 | GPIO39 | bidirectional |
| J9 | GPIO40 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/ambiq-micro-inc/AMA3B1KK-KBR-B0/20380328)



Ambiq DS-A3-1p2p0 Rev 1.2.0 from SparkFun Artemis. Figure 1 p. 49 BGA map, Table 1 pp. 51&#x2013;67, operating conditions p. 804, Figure 106 pp. 830&#x2013;831, Table 1536 p. 941. B0 is the listed KBR order and a candidate for the revision-unspecified source.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_32_bit_arm_cortex_m4f_1024_kb_flash_bga_81_ambiq_ama3b1kk_kbr_b0)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `32_bit_arm_cortex_m4f_1024_kb_flash` |
| 5 | `bga_81` |
| 14 | `ambiq` |
| 15 | `ama3b1kk_kbr_b0` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_32_bit_arm_cortex_m4f_1024_kb_flash_bga_81_ambiq_ama3b1kk_kbr_b0.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_32_bit_arm_cortex_m4f_1024_kb_flash_bga_81_ambiq_ama3b1kk_kbr_b0.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_32_bit_arm_cortex_m4f_1024_kb_flash_bga_81_ambiq_ama3b1kk_kbr_b0)



[Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_arm_cortex_m4f_1024_kb_flash/bga_81/ambiq/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).