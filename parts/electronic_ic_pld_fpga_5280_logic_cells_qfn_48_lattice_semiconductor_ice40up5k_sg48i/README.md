# Lattice iCE40 UltraPlus ICE40UP5K-SG48I FPGA, 5280 logic cells, QFN-48

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/pld/fpga_5280_logic_cells/qfn_48/lattice_semiconductor/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`28JNBP`** or the three words **deer roof text**.






## Drawing and model handoff

- **assembly** — Ground paddle. Sequence power per pp. 30&#x2013;31. VPP on 3V3 supports SPI operation but exceeds NVCM programming maximum 3.00 V. Check PLL filtering. No assembly assignment.
- **board evidence** — No matching schematic. PCB nets agree with KiCad pin roles for 1/22/33 IO, 5/30 core, 7/8 CDONE/reset, 14&#x2013;17 configuration SPI, 24 VPP and 29 PLL via R2. Flash on user IO 45&#x2013;48. Verify constraints, PLL filter and exact FPGA against design files.
- **dimensions** — 7 &#x00D7; 7 mm at 0.50 pitch per family data. Height 0.77 and underside geometry from the KiCad proxy pending SG48 package diagram.
- **land pattern** — Feather U1 uses sixteen adjacent 1.2875 squares on GND 49. Use continuous 5.15 with divided paste. KiCad outer lands 0.875 &#x00D7; 0.25 at 3.4375 vs source 0.70 &#x00D7; 0.25 at 3.4. KiCad symbol suggests 5.6 EP. Check actual SG48 package diagram before manufacture.
- **marking** — LCSC C2678152 top photo shows ICE40UP5 above SG48I. Omit logo and two production rows. P. 43 establishes the full order code, including K absent from print.
- **model reference** — KiCad 7 mm QFN using the Feather EP size. Physical paddle and height need the manufacturer drawing. Photo supports orientation and general finish.
- **orientation** — Pin one upper left with lettering upright. Pin 49 is the mandatory ground paddle.
- **package reference** — SG48 industrial, default reel. KiCad SG48ITR symbol represents same pinout. Exclude UWG30 BGA.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Lattice Semiconductor |
| OOMP ID | `electronic_ic_pld_fpga_5280_logic_cells_qfn_48_lattice_semiconductor_ice40up5k_sg48i` |
| Type | IC |
| Package / style | qfn 48 |
| Outline | 7.0 &#x00D7; 7.0 mm |
| Documented pins | 49 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core | 1.14&#x2013;1.26 V VCC and VCCPLL |
| Io | 1.20&#x2013;3.46 V subject to selected standards |
| Logic | 5280 LUTs |
| Programming | VPP_2V5 2.30&#x2013;3.00 V for NVCM programming |
| Temperature | Industrial junction -40 to +100 &#x00B0;C |





## Engineering drawings


[![Lattice iCE40 UltraPlus ICE40UP5K-SG48I FPGA, 5280 logic cells, QFN-48 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Board Land Side | 5.15 mm |
| Height | 0.77 mm |
| Length | 7.0 mm |
| Pitch | 0.5 mm |
| Width | 7.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ICE40UP5K-SG48I` |
| JLCPCB | [`C2678152`](https://jlcpcb.com/partdetail/C2678152) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VCCIO_2 | passive |
| 2 | IOB_6a | passive |
| 3 | IOB_9b | passive |
| 4 | IOB_8a | passive |
| 5 | VCC | passive |
| 6 | IOB_13b | passive |
| 7 | CDONE | passive |
| 8 | ~{CRESET} | passive |
| 9 | IOB_16a | passive |
| 10 | IOB_18a | passive |
| 11 | IOB_20a | passive |
| 12 | IOB_22a | passive |
| 13 | IOB_24a | passive |
| 14 | IOB_32a_SPI_SO | passive |
| 15 | IOB_34a_SPI_SCK | passive |
| 16 | IOB_35b_SPI_SS | passive |
| 17 | IOB_33b_SPI_SI | passive |
| 18 | IOB_31b | passive |
| 19 | IOB_29b | passive |
| 20 | IOB_25b_G3 | passive |
| 21 | IOB_23b | passive |
| 22 | SPI_VCCIO1 | passive |
| 23 | IOT_37a | passive |
| 24 | VPP_2V5 | passive |
| 25 | IOT_36b | passive |
| 26 | IOT_39a | passive |
| 27 | IOT_38b | passive |
| 28 | IOT_41a | passive |
| 29 | VCCPLL | passive |
| 30 | VCC | passive |
| 31 | IOT_42b | passive |
| 32 | IOT_43a | passive |
| 33 | VCCIO_0 | passive |
| 34 | IOT_44b | passive |
| 35 | IOT_46b_G0 | passive |
| 36 | IOT_48b | passive |
| 37 | IOT_45a_G1 | passive |
| 38 | IOT_50b | passive |
| 39 | RGB0 | passive |
| 40 | RGB1 | passive |
| 41 | RGB2 | passive |
| 42 | IOT_51a | passive |
| 43 | IOT_49a | passive |
| 44 | IOB_3b_G6 | passive |
| 45 | IOB_5b | passive |
| 46 | IOB_0a | passive |
| 47 | IOB_2a | passive |
| 48 | IOB_4a | passive |
| 49 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Lattice FPGA-DS-02008-2.4 February 2025 pp. 9, 29&#x2013;31, 40&#x2013;43. LCSC C2678152 exact package photographs saved in queue/301_600/evidence/507/photo.jpg and reference.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_pld_fpga_5280_logic_cells_qfn_48_lattice_semiconductor_ice40up5k_sg48i)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `pld` |
| 4 | `fpga_5280_logic_cells` |
| 5 | `qfn_48` |
| 14 | `lattice_semiconductor` |
| 15 | `ice40up5k_sg48i` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_pld_fpga_5280_logic_cells_qfn_48_lattice_semiconductor_ice40up5k_sg48i.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **KiCad symbol, unit 2** | <img src="data/kicad/kicad_symbol_unit_2.png" alt="KiCad symbol, unit 2" width="160"> | [SVG](data/kicad/kicad_symbol_unit_2.svg) · [PNG](data/kicad/kicad_symbol_unit_2.png) |
| **KiCad symbol, unit 2 (square view)** | <img src="data/kicad/kicad_symbol_unit_2_square.png" alt="KiCad symbol, unit 2 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_2_square.svg) · [PNG](data/kicad/kicad_symbol_unit_2_square.png) |
| **KiCad symbol, unit 3** | <img src="data/kicad/kicad_symbol_unit_3.png" alt="KiCad symbol, unit 3" width="160"> | [SVG](data/kicad/kicad_symbol_unit_3.svg) · [PNG](data/kicad/kicad_symbol_unit_3.png) |
| **KiCad symbol, unit 3 (square view)** | <img src="data/kicad/kicad_symbol_unit_3_square.png" alt="KiCad symbol, unit 3 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_3_square.svg) · [PNG](data/kicad/kicad_symbol_unit_3_square.png) |
| **KiCad symbol, unit 4** | <img src="data/kicad/kicad_symbol_unit_4.png" alt="KiCad symbol, unit 4" width="160"> | [SVG](data/kicad/kicad_symbol_unit_4.svg) · [PNG](data/kicad/kicad_symbol_unit_4.png) |
| **KiCad symbol, unit 4 (square view)** | <img src="data/kicad/kicad_symbol_unit_4_square.png" alt="KiCad symbol, unit 4 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_4_square.svg) · [PNG](data/kicad/kicad_symbol_unit_4_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_pld_fpga_5280_logic_cells_qfn_48_lattice_semiconductor_ice40up5k_sg48i.kicad_mod) |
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
| **Qfn-48-1ep 7x7mm p0.5mm ep5.15x5.15mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-48-1EP_7x7mm_P0.5mm_EP5.15x5.15mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_pld_fpga_5280_logic_cells_qfn_48_lattice_semiconductor_ice40up5k_sg48i)



[Browse this category](../../navigation/electronic/ic/pld/fpga_5280_logic_cells/qfn_48/lattice_semiconductor/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).