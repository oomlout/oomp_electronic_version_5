# WCH CH552G 8-bit USB microcontroller

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/enhanced_8051/sop_16/wch/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6ONZ`** or the three words **age base vacuum**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![WCH CH552G 8-bit USB microcontroller on the millimetre mat](data/display_render/mat.png) | ![WCH CH552G 8-bit USB microcontroller studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad package illustration. Materials and finish are illustrative. Model height adjusted to 1.55 mm for display. "CH552G". JLCPCB sample only. Omit logo and trace fields. Typography and placement are illustrative. Variable codes are omitted.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_SO.3dshapes/SOIC-16_3.9x9.9mm_P1.27mm.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — 3.90 &#x00D7; 10.00 mm body, lead span 6.00 mm and pitch 1.27 mm. Side view labels 1.55 mm without limits.
- **land pattern** — Stock 3.90 &#x00D7; 9.90 mm SOIC has a 0.10 mm shorter body at the same pitch.
- **marking** — "CH552G". JLCPCB sample only. Omit logo and trace fields.
- **marking source** — https://rs.jlcpcb.com/smt-static/inner/image/component/8821372561137995776-C111292/C111292-%E6%AD%A3%E9%9D%A2.jpg
- **model reference** — KiCad narrow SOIC-16.
- **open questions** — No exact KiCad master symbol. Check V33 connection against supply arrangement.
- **orientation** — Pin 1 P3.2 at index. Pin 6 reset, 12 USB D+, 13 USB D&#x2212;, 14 ground, 15 VCC, 16 V33. See manual for alternate functions.
- **package reference** — G, SOP16-150mil.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | WCH |
| OOMP ID | `electronic_ic_microcontroller_enhanced_8051_sop_16_wch_ch552g` |
| Type | IC |
| Package / style | sop 16 |
| Length &#x00D7; width | 10 &#x00D7; 3.9 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Cpu | Enhanced 8051, up to 24 MHz |
| Program memory | 16 KB |
| Ram | 256 bytes internal and 1 KB xRAM |
| Supply voltage | 5 V or 3.3 V per application circuit |
| Usb | Full and low speed USB device |








## Purchasing notes

G is the SOP16 option. Do not use QFN16 pin numbering.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.55 mm |
| Lead Pitch | 1.27 mm |
| Length | 10 mm |
| Overall Width Across Leads | 6 mm |
| Width | 3.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CH552G` |
| JLCPCB | [`C111292`](https://jlcpcb.com/partdetail/C111292) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | P3.2 | bidirectional |
| 2 | P1.4 | bidirectional |
| 3 | P1.5 | bidirectional |
| 4 | P1.6 | bidirectional |
| 5 | P1.7 | bidirectional |
| 6 | RST | input |
| 7 | P3.1 | bidirectional |
| 8 | P3.0 | bidirectional |
| 9 | P1.1 | bidirectional |
| 10 | P3.3 | bidirectional |
| 11 | P3.4 | bidirectional |
| 12 | P3.6/UD+ | bidirectional |
| 13 | P3.7/UD- | bidirectional |
| 14 | GND | power_in |
| 15 | VCC | power_in |
| 16 | V33 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



WCH CH552 Chinese manual version 1H. Pages 1&#x2013;3 device features, G order and SOP16 pin diagram. Section 19.3 p. 52 shows the 150 mil outline.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_enhanced_8051_sop_16_wch_ch552g)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `enhanced_8051` |
| 5 | `sop_16` |
| 14 | `wch` |
| 15 | `ch552g` |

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
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_enhanced_8051_sop_16_wch_ch552g.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Soic-16 3.9x9.9mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-16_3.9x9.9mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_enhanced_8051_sop_16_wch_ch552g)



[Browse this category](../../navigation/electronic/ic/microcontroller/enhanced_8051/sop_16/wch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).