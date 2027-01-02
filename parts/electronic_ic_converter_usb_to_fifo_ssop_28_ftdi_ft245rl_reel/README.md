# FTDI FT245RL-REEL USB to 8-bit FIFO bridge, SSOP-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/converter/usb_to_fifo/ssop_28/ftdi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`56W4VZ`** or the three words **lunar harvest spread**.






## Drawing and model handoff

- **assembly** — Ground TEST, decouple 3V3OUT and confirm oscillator requirements for low VCC. Check FIFO control timing.
- **board evidence** — Rank 153. Both boards use rotated Eagle SSOP28 with 1.397 &#x00D7; 0.348 mm pads. Pins 8 and 24 NC, pin 26 low. Verify VCCIO source and PWREN# pull-up.
- **dimensions** — 5.30 &#x00D7; 10.20 mm body, 7.80 mm lead span, 2.00 mm maximum height per Fig. 10.1.
- **land pattern** — KiCad SSOP-28 5.3 &#x00D7; 10.2 mm, 0.65 mm pitch.
- **marking** — Fig. 10.1, FT245RL running down the left side. Omit the FTDI logo and variable lot and date lines.
- **model reference** — KiCad nominal SSOP-28, correct width, span and pitch. Scale 2.10 mm STEP height to the FTDI maximum of 2.00 mm.
- **orientation** — Pin 1 D0 at upper left with leads to the left and right. USB positive on 15.
- **package reference** — FT245RL 28-pin SSOP. Pin numbers follow the L package only.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | FTDI |
| OOMP ID | `electronic_ic_converter_usb_to_fifo_ssop_28_ftdi_ft245rl_reel` |
| Type | IC |
| Package / style | ssop 28 |
| Outline | 7.8 &#x00D7; 10.2 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | USB Full Speed, 8-bit parallel FIFO |
| Regulator | 3.3 V output, 50 mA maximum external load |
| Supply voltage | 3.3 to 5.25 V, observe oscillator requirements |





## Engineering drawings


[![FTDI FT245RL-REEL USB to 8-bit FIFO bridge, SSOP-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 5.3 mm |
| Height | 2.0 mm |
| Lead Pitch | 0.65 mm |
| Length | 7.8 mm |
| Width | 10.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `FT245RL-REEL` |
| JLCPCB | [`C12633`](https://jlcpcb.com/partdetail/C12633) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | D0 | bidirectional |
| 2 | D4 | bidirectional |
| 3 | D2 | bidirectional |
| 4 | VCCIO | power_in |
| 5 | D1 | bidirectional |
| 6 | D7 | bidirectional |
| 7 | GND | power_in |
| 8 | NC | no_connect |
| 9 | D5 | bidirectional |
| 10 | D6 | bidirectional |
| 11 | D3 | bidirectional |
| 12 | PWREN# | bidirectional |
| 13 | RD# | input |
| 14 | WR | input |
| 15 | USBDP | bidirectional |
| 16 | USBDM | bidirectional |
| 17 | 3V3OUT | power_out |
| 18 | GND | power_in |
| 19 | RESET# | input |
| 20 | VCC | power_in |
| 21 | GND | power_in |
| 22 | TXE# | output |
| 23 | RXF# | output |
| 24 | NC | no_connect |
| 25 | AGND | power_in |
| 26 | TEST | input |
| 27 | OSCI | input |
| 28 | OSCO | output |




## Datasheet

[View the datasheet](data/datasheet.pdf)



FTDI FT_000052 v2.12, SSOP pins pp. 7&#x2013;9, package and legend p. 29.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_converter_usb_to_fifo_ssop_28_ftdi_ft245rl_reel)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `converter` |
| 4 | `usb_to_fifo` |
| 5 | `ssop_28` |
| 14 | `ftdi` |
| 15 | `ft245rl_reel` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_converter_usb_to_fifo_ssop_28_ftdi_ft245rl_reel.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_converter_usb_to_fifo_ssop_28_ftdi_ft245rl_reel.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_converter_usb_to_fifo_ssop_28_ftdi_ft245rl_reel)



[Browse this category](../../navigation/electronic/ic/converter/usb_to_fifo/ssop_28/ftdi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).