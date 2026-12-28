# Toshiba TB6612FNG dual DC motor driver

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/dual_h_bridge/ssop_24/toshiba/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6R668`** or the three words **public useless casual**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Toshiba TB6612FNG dual DC motor driver on the millimetre mat](data/display_render/mat.png) | ![Toshiba TB6612FNG dual DC motor driver studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

Display-only Toshiba SSOP24 nominal 7.8 x 5.6 mm body, 7.6 mm lead span and 0.65 mm pitch. Lead section, finish and index size illustrative. The photographed sample shows TB and 6612FNG; sample trace characters omitted. Typeface and location illustrative; manufacturer sample layout may vary.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://jlc-prod-smt.oss-eu-central-1.aliyuncs.com/smtDataManualFile/8588881773250297856-C88224.pdf)

Model credit: Procedural model generated in this repository. Project source; procedural display geometry.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 7.80 &#x00D7; 5.60 mm, 7.60 mm lead span, 1.60 mm maximum height and 0.65 mm pitch.
- **land pattern** — Source SSOP24 has 0.40 &#x00D7; 1.25 mm pads at 7.25 mm row spacing. KiCad default is a generic SSOP-24. Verify toe and heel before fabrication.
- **marking** — "TB\n6612FNG". JLCPCB sample only. Retain index. Omit sample trace row. Exact layout may vary.
- **marking source** — https://rs.jlcpcb.com/smt-static/inner/image/component/8821346819427393536-C88224-front.jpg
- **model reference** — KiCad nominal body 8.2 &#x00D7; 5.3 mm differs from Toshiba. Use manufacturer limits for clearances.
- **orientation** — Pin 1 AO1 at index. Wire both contacts of each motor output and ground pair. Pin 24 VM1. Standby is active low.
- **package reference** — Toshiba SSOP24-P-300-0.65A.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Toshiba |
| OOMP ID | `electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el` |
| Type | IC |
| Package / style | ssop 24 |
| Length &#x00D7; width | 7.8 &#x00D7; 5.6 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Logic supply | 2.7 to 5.5 V |
| Motor supply | 2.5 to 13.5 V operating |
| Operating temperature | &#x2212;20 to +85 &#x00B0;C |
| Output current | 1.0 A maximum at VM &#x2265; 4.5 V without PWM, 0.4 A below 4.5 V |
| Pwm frequency | 100 kHz maximum |








## Purchasing notes

Both C88224 and C141517 end in EL with an unmatched opening parenthesis. Preserve listing spelling. Toshiba PDF covers the base device only.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.65 mm |
| Length | 7.8 mm |
| Maximum Height | 1.6 mm |
| Overall Width Across Leads | 7.6 mm |
| Width | 5.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TB6612FNG(O,C,8,EL` |
| JLCPCB | [`C88224`](https://jlcpcb.com/partdetail/C88224) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | AO1 | output |
| 2 | AO1 | passive |
| 3 | PGND1 | power_in |
| 4 | PGND1 | passive |
| 5 | AO2 | output |
| 6 | AO2 | passive |
| 7 | BO2 | output |
| 8 | BO2 | passive |
| 9 | PGND2 | power_in |
| 10 | PGND2 | passive |
| 11 | BO1 | output |
| 12 | BO1 | passive |
| 13 | VM2 | power_in |
| 14 | VM3 | power_in |
| 15 | PWMB | input |
| 16 | BIN2 | input |
| 17 | BIN1 | input |
| 18 | GND | power_in |
| 19 | STBY | input |
| 20 | VCC | power_in |
| 21 | AIN1 | input |
| 22 | AIN2 | input |
| 23 | PWMA | input |
| 24 | VM1 | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Toshiba TB6612FNG, 1 October 2014. Pin table on p. 2 and operating limits on p. 3. Outline p. 8. The packaging string is transcribed from C88224.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `dual_h_bridge` |
| 5 | `ssop_24` |
| 14 | `toshiba` |
| 15 | `tb6612fng_o_c_8_el` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el.kicad_mod) |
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
| **Ssop-24 5.3x8.2mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SSOP-24_5.3x8.2mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el)



[Browse this category](../../navigation/electronic/ic/driver/dual_h_bridge/ssop_24/toshiba/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).