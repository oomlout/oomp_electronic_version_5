# Texas Instruments TFP401APZP PanelBus DVI receiver, 165 MHz, PowerPAD HTQFP-100

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/dvi_receiver/htqfp_100/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`40XOFL`** or the three words **actress unknown diagram**.






## Drawing and model handoff

- **assembly** — Tie RSVD high. Check PowerPAD solder area, vias and stencil to TI p. 36. Verify the exact device before substituting for a non-A TFP401.
- **board evidence** — Rank 84. All three Adafruit TFP401 designs use the same pin functions with DFO grounded, STAG and RSVD high, EXT_RES open and OCK_INV on 100. Rotate CCW 90&#x00B0; for old 0.27 &#x00D7; 1.50 lands. Legacy 12 mm copper and 16 thermal vias share ground. Map THERMAL and TP to EP101 on the board. Confirm A suffix per assembly.
- **dimensions** — Body 13.80&#x2013;14.20 mm square, 15.80&#x2013;16.20 mm lead span, 0.50 mm pitch, height up to 1.20 mm.
- **land pattern** — KiCad 1.475 &#x00D7; 0.30 lands and 5 mm EP101 versus TI example 1.55 &#x00D7; 0.30 and 5.2 mm exposed opening. Recheck solder definition and via layout before production.
- **marking** — TI order table p. 28 and overhead sample https://www.adafruit.com/product/2219 agree on TFP401APZP. Show device line alone and omit logo and variable traces.
- **model reference** — KiCad TQFP-100 with exposed pad at 16 &#x00D7; 16 &#x00D7; 1.10 mm. Nominal lead profile and illustrative dimple.
- **orientation** — KiCad DFO1 upper left. Turn clockwise 90&#x00B0; from TI p. 34 and the top photo where DFO1 is at lower left.
- **package reference** — PZP 100-terminal PowerPAD in JEDEC tray. Select A variant from the Adafruit 2219 production sample, not from the generic Eagle value alone.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_interface_dvi_receiver_htqfp_100_texas_instruments_tfp401apzp` |
| Type | IC |
| Package / style | htqfp 100 |
| Outline | 14.0 &#x00D7; 14.0 mm |
| Documented pins | 101 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | Single-link DVI to one or two 24-bit pixels per clock |
| Pixel rate | 25&#x2013;165 MHz |
| Supply voltage | 3.0&#x2013;3.6 V, nominal 3.3 V |
| Temperature | 0&#x2013;70 &#x00B0;C |





## Engineering drawings


[![Texas Instruments TFP401APZP PanelBus DVI receiver, 165 MHz, PowerPAD HTQFP-100 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.1 mm |
| Lead Pitch | 0.5 mm |
| Lead Span | 16.0 mm |
| Length | 14.0 mm |
| Maximum Height | 1.2 mm |
| Width | 14.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TFP401APZP` |
| JLCPCB | [`C38860`](https://jlcpcb.com/partdetail/C38860) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | DFO | input |
| 2 | ~{PD} | input |
| 3 | ST | input |
| 4 | PIXS | input |
| 5 | DGND | power_in |
| 6 | DVDD | power_in |
| 7 | ~{STAG} | input |
| 8 | SCDT | output |
| 9 | ~{PDO} | input |
| 10 | QE0 | output |
| 11 | QE1 | output |
| 12 | QE2 | output |
| 13 | QE3 | output |
| 14 | QE4 | output |
| 15 | QE5 | output |
| 16 | QE6 | output |
| 17 | QE7 | output |
| 18 | OVDD | power_in |
| 19 | OGND | power_in |
| 20 | QE8 | output |
| 21 | QE9 | output |
| 22 | QE10 | output |
| 23 | QE11 | output |
| 24 | QE12 | output |
| 25 | QE13 | output |
| 26 | QE14 | output |
| 27 | QE15 | output |
| 28 | OGND | power_in |
| 29 | OVDD | power_in |
| 30 | QE16 | output |
| 31 | QE17 | output |
| 32 | QE18 | output |
| 33 | QE19 | output |
| 34 | QE20 | output |
| 35 | QE21 | output |
| 36 | QE22 | output |
| 37 | QE23 | output |
| 38 | DVDD | power_in |
| 39 | DGND | power_in |
| 40 | CTL1 | output |
| 41 | CTL2 | output |
| 42 | CTL3 | output |
| 43 | OVDD | power_in |
| 44 | ODCK | output |
| 45 | OGND | power_in |
| 46 | DE | output |
| 47 | VSYNC | output |
| 48 | HSYNC | output |
| 49 | QO0 | output |
| 50 | QO1 | output |
| 51 | QO2 | output |
| 52 | QO3 | output |
| 53 | QO4 | output |
| 54 | QO5 | output |
| 55 | QO6 | output |
| 56 | QO7 | output |
| 57 | OVDD | power_in |
| 58 | OGND | power_in |
| 59 | QO8 | output |
| 60 | QO9 | output |
| 61 | QO10 | output |
| 62 | QO11 | output |
| 63 | QO12 | output |
| 64 | QO13 | output |
| 65 | QO14 | output |
| 66 | QO15 | output |
| 67 | DVDD | power_in |
| 68 | DGND | power_in |
| 69 | QO16 | output |
| 70 | QO17 | output |
| 71 | QO18 | output |
| 72 | QO19 | output |
| 73 | QO20 | output |
| 74 | QO21 | output |
| 75 | QO22 | output |
| 76 | OGND | power_in |
| 77 | QO23 | output |
| 78 | OVDD | power_in |
| 79 | AGND | power_in |
| 80 | RX2+ | input |
| 81 | RX2- | input |
| 82 | AVDD | power_in |
| 83 | AGND | power_in |
| 84 | AVDD | power_in |
| 85 | RX1+ | input |
| 86 | RX1- | input |
| 87 | AGND | power_in |
| 88 | AVDD | power_in |
| 89 | AGND | power_in |
| 90 | RX0+ | input |
| 91 | RX0- | input |
| 92 | AGND | power_in |
| 93 | RXC+ | input |
| 94 | RXC- | input |
| 95 | AVDD | power_in |
| 96 | EXT_RES | input |
| 97 | PVDD | power_in |
| 98 | PGND | power_in |
| 99 | RSVD | input |
| 100 | OCK_INV | input |
| 101 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI TFP401x ZHCSQ95H March 2022, terminal functions pp. 3&#x2013;6, operating conditions p. 7, order and mark p. 28, PZP outline, thermal and board pattern pp. 34&#x2013;36.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_dvi_receiver_htqfp_100_texas_instruments_tfp401apzp)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `dvi_receiver` |
| 5 | `htqfp_100` |
| 14 | `texas_instruments` |
| 15 | `tfp401apzp` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_dvi_receiver_htqfp_100_texas_instruments_tfp401apzp.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_dvi_receiver_htqfp_100_texas_instruments_tfp401apzp.kicad_mod) |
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
| **Tqfp-100-1ep 14x14mm p0.5mm ep5x5mm** | — | [STEP](data/kicad_models/Package_QFP.3dshapes/TQFP-100-1EP_14x14mm_P0.5mm_EP5x5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_dvi_receiver_htqfp_100_texas_instruments_tfp401apzp)



[Browse this category](../../navigation/electronic/ic/interface/dvi_receiver/htqfp_100/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).