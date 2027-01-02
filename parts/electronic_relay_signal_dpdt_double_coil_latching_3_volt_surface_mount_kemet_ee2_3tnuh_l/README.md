# KEMET EE2-3TNUH-L 3 V double-coil latching DPDT signal relay, minimum-footprint SMD

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/relay/signal/dpdt/double_coil_latching/3_volt/surface_mount/kemet/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5U9CWW`** or the three words **noble lecture average**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check set/reset polarity, pulse width, 3.3 V drive against coil limits, contact ratings and solder land overlap. Initialize the relay to a known state and confirm flyback protection.
- **board evidence** — Rank 1017. Adafruit latching relay X3 RELAY_EE2_LATCH has ten lands, two coils with 1 and 6 to 3.3 V. Original EAGLE SET 1/12 and RESET 6/7. COM1 on 9, NO1 on 8, 10 on N$28. Other pole 3&#x2013;5 unused. Existing EE2-3NUH-L is non-latching. Lands 1.25 &#x00D7; 2.50 mm, rows 6.30 mm, first interval 5.13 mm. No exact fitted order proved.
- **dimensions** — 7.5 &#x00D7; 15 &#x00D7; 10 mm maxima per p. 2. Coil to NC gap 5.08 mm.
- **land pattern** — Page 6 double-coil NUH lands 1.11 &#x00D7; 2.00 mm, row centres 6.29 mm, intervals 5.08/2.54/2.54/2.54. Matches KiCad.
- **marking** — Page 11 EE2 top view locates the part number and direction mark. Illustrate EE2-3TNUH from pp. 1 and 4 without the reel suffix. Exact print layout unverified. Omit certification, country, logo and date.
- **model reference** — KiCad EE2 NUH DoubleCoil STEP, 10 terminals, direction mark on 1/12 end. Lettering illustrative.
- **orientation** — Pin 1 positive upper left on KiCad footprint, 12 negative. Set 1+/12&#x2212; and reset 6+/7&#x2212;. Bottom view on p. 3 depicts reset. Poles NC/COM/NO are 10/9/8 and 3/4/5.
- **package reference** — EE2 NUH 10-terminal double-coil latching, -L reel. Exclude non-latching, S, NU and NUX.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | KEMET |
| OOMP ID | `electronic_relay_signal_dpdt_double_coil_latching_3_volt_surface_mount_kemet_ee2_3tnuh_l` |
| Type | Relay |
| Package / style | signal |
| Outline | 7.5 &#x00D7; 15.0 mm |
| Documented pins | 10 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Actuation | 2.25 V set and reset per p. 9 double-coil table at 20 &#x00B0;C. Initialize to a known position. Use only the specified polarity. |
| Coil | Two polarized 3 VDC coils, each 64.3 &#x03A9; &#x00B1;10% at 20 &#x00B0;C, 140 mW nominal per energized coil. |
| Contacts | 2 Form C, gold alloy over silver alloy |
| Rating | Maximum switching power 30 W DC or 62.5 VA AC. Maximum 2 A, 220 VDC or 250 VAC. Observe all limits and the load curves. At 30 VDC resistive the 30 W limit allows at most 1 A. |





## Engineering drawings


[![KEMET EE2-3TNUH-L 3 V double-coil latching DPDT signal relay, minimum-footprint SMD A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 10.0 mm |
| Length | 7.5 mm |
| Row Pitch | 6.29 mm |
| Terminal Pitch | 2.54 mm |
| Width | 15.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `EE2-3TNUH-L` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SET+ | passive |
| 3 | NC2 | passive |
| 4 | COM2 | passive |
| 5 | NO2 | passive |
| 6 | RESET+ | passive |
| 7 | RESET- | passive |
| 8 | NO1 | passive |
| 9 | COM1 | passive |
| 10 | NC1 | passive |
| 12 | SET- | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.co.uk/en/products/detail/kemet/EE2-3TNUH-L/4291076)



YAGEO Group KEMET R7002_EC2_EE2 2026-07-15 pp. 1&#x2013;4, 6, 8&#x2013;9, 11 and 16. Table 1 EE2-3(1)NUH-L with T selects the 3 V double-coil latching minimum footprint on 500-piece reels.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_relay_signal_dpdt_double_coil_latching_3_volt_surface_mount_kemet_ee2_3tnuh_l)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `relay` |
| 3 | `signal` |
| 4 | `dpdt` |
| 5 | `double_coil_latching` |
| 6 | `3_volt` |
| 7 | `surface_mount` |
| 14 | `kemet` |
| 15 | `ee2_3tnuh_l` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_relay_signal_dpdt_double_coil_latching_3_volt_surface_mount_kemet_ee2_3tnuh_l.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_relay_signal_dpdt_double_coil_latching_3_volt_surface_mount_kemet_ee2_3tnuh_l.kicad_mod) |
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
| **Relay dpdt kemet ee2 nuh doublecoil** | — | [STEP](data/kicad_models/Relay_SMD.3dshapes/Relay_DPDT_Kemet_EE2_NUH_DoubleCoil.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_relay_signal_dpdt_double_coil_latching_3_volt_surface_mount_kemet_ee2_3tnuh_l)



[Browse this category](../../navigation/electronic/relay/signal/dpdt/double_coil_latching/3_volt/surface_mount/kemet/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).