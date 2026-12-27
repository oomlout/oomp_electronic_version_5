# FTDI FT231XS-R USB to UART bridge with full handshake

[Catalogue](../../navigation/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8N24U`** or the three words **talent nerve pulp**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![FTDI FT231XS-R USB to UART bridge with full handshake on the millimetre mat](data/display_render/mat.png) | ![FTDI FT231XS-R USB to UART bridge with full handshake studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad SSOP-20 model. Lead span scaled to 5.99 mm and height scaled to 1.6256 mm to match nominal manufacturer drawing; length 8.7 mm is within tolerance. Finish illustrative. FTDI Fig. 9.2 shows FT231XS relative to pin 1. Font and precise location are illustrative; logo and variable codes are omitted.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_SO.3dshapes/SSOP-20_3.9x8.7mm_P0.635mm.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — 8.66 &#x00D7; 3.91 mm nominal body, 5.99 mm span. 0.069 inch maximum height and 0.025 inch pitch.
- **land pattern** — Check SSOP20_L toe extensions against KiCad 0.635 mm pitch lands. Do not use the QFN pinout.
- **marking** — "FT231XS". Fig. 9.2. Omit logo, variable lot, date and revision.
- **marking source** — datsheet.pdf p. 37
- **model reference** — KiCad nominal SSOP-20 body 3.9 &#x00D7; 8.7 mm.
- **orientation** — Top view pin 1 DTR# at index. Pin 20 TXD opposite. GND at 6 and 16.
- **package reference** — SSOP20, MO-137 AD. R specifies tape and reel.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | FTDI |
| OOMP ID | `electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r` |
| Type | IC |
| Package / style | ssop 20 |
| Length &#x00D7; width | 8.66 &#x00D7; 3.91 mm |
| Documented pins | 20 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | USB full speed to UART with full handshake |
| Io voltage | 1.8 to 3.3 V |
| Maximum baud rate | 3 Mbaud |
| Supply voltage | 3.3 V or 5 V |













## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.635 mm |
| Length | 8.66 mm |
| Maximum Height | 1.753 mm |
| Overall Width Across Leads | 5.99 mm |
| Width | 3.91 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `FT231XS-R` |
| JLCPCB | [`C132160`](https://jlcpcb.com/partdetail/C132160) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{DTR} | output |
| 2 | ~{RTS} | output |
| 3 | VCCIO | power_in |
| 4 | RXD | input |
| 5 | ~{RI} | input |
| 6 | GND | power_in |
| 7 | ~{DSR} | input |
| 8 | ~{DCD} | input |
| 9 | ~{CTS} | input |
| 10 | CBUS2 | bidirectional |
| 11 | USBDP | bidirectional |
| 12 | USBDM | bidirectional |
| 13 | 3V3OUT | power_out |
| 14 | ~{RESET} | input |
| 15 | VCC | power_in |
| 16 | GND | power_in |
| 17 | CBUS1 | bidirectional |
| 18 | CBUS0 | bidirectional |
| 19 | CBUS3 | bidirectional |
| 20 | TXD | output |




## Datasheet

[View the datasheet](data/datasheet.pdf)



FTDI FT_000565 v1.2. Ordering p. 2, SSOP pinout p. 9, package and top marking pp. 36&#x2013;37.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `usb_uart_full_handshake` |
| 5 | `ssop_20` |
| 14 | `ftdi` |
| 15 | `ft231xs_r` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Manifest** | — | [JSON](data/intake_render/manifest.json) |
| **Mat** | <img src="data/intake_render/mat.png" alt="Mat" width="160"> | [PNG](data/intake_render/mat.png) |
| **Mat manifest** | — | [JSON](data/intake_render/mat_manifest.json) |
| **Mat preview** | <img src="data/intake_render/mat_preview.webp" alt="Mat preview" width="160"> | [WEBP](data/intake_render/mat_preview.webp) |
| **Preview** | <img src="data/intake_render/preview.webp" alt="Preview" width="160"> | [WEBP](data/intake_render/preview.webp) |
| **Render** | <img src="data/intake_render/render.png" alt="Render" width="160"> | [PNG](data/intake_render/render.png) |
| **Scene** | — | [BLEND](data/intake_render/scene.blend) |
| **Ssop-20 3.9x8.7mm p0.635mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SSOP-20_3.9x8.7mm_P0.635mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r)




---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).