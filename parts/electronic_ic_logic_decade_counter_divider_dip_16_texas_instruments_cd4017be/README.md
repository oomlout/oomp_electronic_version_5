# Texas Instruments CD4017BE CMOS decade counter with ten decoded outputs, DIP-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/logic/decade_counter_divider/dip_16/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8CGIKS`** or the three words **sting crunch decline**.






## Drawing and model handoff

- **assembly** — Confirm historic order and lead forming on kit. Pin 13 active high inhibit despite source ENA label. Observe notch and supply orientation.
- **board evidence** — SparkPunk IC6 CD4017. Q0-Q9 to STEP1-10, carry unused, inhibit grounded, clock on CLK-IN, reset at R3 D1 D2 C10. Search for source DigiKey 296-2037-5-ND indicates CD4017BE listing 67253. Stock field not independently readable, retain candidate status.
- **dimensions** — Body 18.92 to 19.69 by 6.10 to 6.60 mm. Seated height 5.08 maximum. Display bounds include leads.
- **land pattern** — 2.54 pitch. KiCad 7.62 rows, 0.80 drills and 1.60 pads. DIL16-KIT uses 8.382 rows, 0.8636 drills and 1.905 pads. Allow lead forming and review socket fit.
- **marking** — CD4017BE per p. 7. Shared with .A and E4 variants. Omit trace lines and logo.
- **model reference** — KiCad DIP-16 default with notch, formed for 7.62 row spacing. Total display height includes tails.
- **orientation** — Top view, notch up, pin 1 upper left. Text rotation illustrative.
- **package reference** — 16-pin plastic DIP N MS-001 BB. CD4022B has only eight outputs. Exclude ceramic J.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_logic_decade_counter_divider_dip_16_texas_instruments_cd4017be` |
| Type | IC |
| Package / style | dip 16 |
| Outline | 18.92&#x2013;19.69 &#x00D7; 7.62&#x2013;8.26 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Function | Modulo ten. Rising edge with inhibit low. Asynchronous active high reset. |
| Packaging | 25 per tube, NiPdAu |
| Supply | 3 to 18 V recommended |
| Temperature | -55 to +125 C |





## Engineering drawings


[![Texas Instruments CD4017BE CMOS decade counter with ten decoded outputs, DIP-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 6.35 mm |
| Height | 6.98 mm |
| Lead Pitch | 2.54 mm |
| Length | 7.874 mm |
| Maximum Seated Height | 5.08 mm |
| Row Spacing | 7.62 mm |
| Width | 19.177 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CD4017BE` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Q5 | output |
| 2 | Q1 | output |
| 3 | Q0 | output |
| 4 | Q2 | output |
| 5 | Q6 | output |
| 6 | Q7 | output |
| 7 | Q3 | output |
| 8 | VSS | power_in |
| 9 | Q8 | output |
| 10 | Q4 | output |
| 11 | Q9 | output |
| 12 | CARRY_OUT | output |
| 13 | CLOCK_INHIBIT | input |
| 14 | CLOCK | input |
| 15 | RESET | input |
| 16 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/CD4017B/part-details/CD4017BE)



Texas Instruments SCHS027C p. 1, package option addendum 18-Dec-2026 p. 7 and N package drawing p. 18.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_logic_decade_counter_divider_dip_16_texas_instruments_cd4017be)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `logic` |
| 4 | `decade_counter_divider` |
| 5 | `dip_16` |
| 14 | `texas_instruments` |
| 15 | `cd4017be` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_logic_decade_counter_divider_dip_16_texas_instruments_cd4017be.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_logic_decade_counter_divider_dip_16_texas_instruments_cd4017be.kicad_mod) |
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
| **Dip-16 w7.62mm** | — | [STEP](data/kicad_models/Package_DIP.3dshapes/DIP-16_W7.62mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_logic_decade_counter_divider_dip_16_texas_instruments_cd4017be)



[Browse this category](../../navigation/electronic/ic/logic/decade_counter_divider/dip_16/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).