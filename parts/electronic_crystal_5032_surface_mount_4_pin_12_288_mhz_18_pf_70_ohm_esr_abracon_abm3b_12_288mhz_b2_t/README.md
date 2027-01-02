# Abracon ABM3B-12.288MHZ-B2-T 12.288 MHz 18 pF 5032 quartz crystal

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/crystal/5032/surface_mount/4_pin/12_288_mhz/18_pf/70_ohm_esr/abracon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5V0B1X`** or the three words **normal second flock**.






## Drawing and model handoff

- **assembly** — Check oscillator margin, external capacitance, allowable ESR, drive and grounding for the specific board.
- **board evidence** — Rank 39, XTAL-09653. All 6 legacy layouts leave case pads 2 and 4 open. Legacy 1.90 &#x00D7; 1.10 mm pads on 3.70 &#x00D7; 2.30 mm centres differ from the recommendation. No exact suffix established. Review case grounding and land fit. The 18 pF load is a catalogue choice, not derived from board dimensions.
- **dimensions** — 5.0 &#x00B1;0.1 &#x00D7; 3.2 &#x00B1;0.1 mm. Height 1.10 mm maximum. Do not substitute the ABM3B1.
- **land pattern** — Abracon p. 2 and KiCad ABM3B use four 1.8 &#x00D7; 1.2 mm lands on 4.0 &#x00D7; 2.4 mm centres.
- **marking** — Illustrative 12.288 MHz value only. The order and frequency follow p. 2. An indexed excerpt of Abracon Appendix G (http://www.kosmodrom.com.ua/pdf/ABRACON.pdf) associates ABM3B with XX.XXX. Full appendix and exact production artwork unverified. Omit traceability, date, prefix and logo.
- **model reference** — Exact KiCad Crystal.3dshapes/Crystal_SMD_Abracon_ABM3B-4Pin_5.0x3.2mm.step with fused pads, base and lid separated at 0.02 and 0.80 mm. Display colour and marking placement illustrative. Reviewed STEP SHA-256 6ef4449fbb182987b6329eb0eead618ddedfb08a533d431f277596d9d4944e0b.
- **orientation** — KiCad top view pin 1 at lower left, 3 opposite. Pads 2 and 4 connect to case ground. The default bevel at 1 may instead occur on 4.
- **package reference** — ABM3B standard height, 1000 per reel. No alternate height or custom load suffix.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Abracon |
| OOMP ID | `electronic_crystal_5032_surface_mount_4_pin_12_288_mhz_18_pf_70_ohm_esr_abracon_abm3b_12_288mhz_b2_t` |
| Type | Crystal |
| Package / style | 5032 |
| Outline | 5.0 &#x00D7; 3.2 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Drive level | 10 &#x00B5;W typical, 100 &#x00B5;W maximum |
| Esr | 70 &#x03A9; maximum |
| Frequency | 12.288 MHz fundamental |
| Load capacitance | 18 pF |
| Operating temperature | -20 to +70 &#x00B0;C |
| Shunt capacitance | 7 pF max |
| Tolerance | &#x00B1;20 ppm at 25 &#x00B0;C, &#x00B1;50 ppm stability |





## Engineering drawings


[![Abracon ABM3B-12.288MHZ-B2-T 12.288 MHz 18 pF 5032 quartz crystal A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.1 mm |
| Length | 5.0 mm |
| Pad Length | 1.2 mm |
| Pad Width | 0.8 mm |
| Width | 3.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ABM3B-12.288MHZ-B2-T` |
| JLCPCB | [`C1986449`](https://jlcpcb.com/partdetail/C1986449) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | XTAL1 | passive |
| 2 | GND | passive |
| 3 | XTAL2 | passive |
| 4 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Abracon ABM3B rev 2015-08-25. Standard electrical specifications and frequency-dependent ESR p. 1. Order options B, 2 and T, outline, chamfer and lands p. 2. Reflow and packaging p. 3.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_crystal_5032_surface_mount_4_pin_12_288_mhz_18_pf_70_ohm_esr_abracon_abm3b_12_288mhz_b2_t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `crystal` |
| 3 | `5032` |
| 4 | `surface_mount` |
| 5 | `4_pin` |
| 6 | `12_288_mhz` |
| 7 | `18_pf` |
| 8 | `70_ohm_esr` |
| 14 | `abracon` |
| 15 | `abm3b_12_288mhz_b2_t` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_crystal_5032_surface_mount_4_pin_12_288_mhz_18_pf_70_ohm_esr_abracon_abm3b_12_288mhz_b2_t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_crystal_5032_surface_mount_4_pin_12_288_mhz_18_pf_70_ohm_esr_abracon_abm3b_12_288mhz_b2_t.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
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
| **Crystal smd abracon abm3b-4pin 5.0x3.2mm** | — | [STEP](data/kicad_models/Crystal.3dshapes/Crystal_SMD_Abracon_ABM3B-4Pin_5.0x3.2mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_crystal_5032_surface_mount_4_pin_12_288_mhz_18_pf_70_ohm_esr_abracon_abm3b_12_288mhz_b2_t)



[Browse this category](../../navigation/electronic/crystal/5032/surface_mount/4_pin/12_288_mhz/18_pf/70_ohm_esr/abracon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).