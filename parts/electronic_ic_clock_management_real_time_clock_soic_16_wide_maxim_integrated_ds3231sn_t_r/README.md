# Maxim Integrated DS3231SN#T&R temperature compensated real-time clock

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/clock_management/real_time_clock/soic_16_wide/maxim_integrated/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2PC0K`** or the three words **earn flavor advice**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![Maxim Integrated DS3231SN#T&R temperature compensated real-time clock on the millimetre mat](data/display_render/mat.png) | ![Maxim Integrated DS3231SN#T&R temperature compensated real-time clock studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

KiCad package illustration. Materials and finish are illustrative. Model height adjusted to 2.65 mm for display. "DS3231N#". N denotes industrial grade. Keep the RoHS hash. Omit the reel suffix. Typography and placement are illustrative. Variable codes are omitted.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_SO.3dshapes/SOIC-16W_7.5x10.3mm_P1.27mm.step)

Model credit: 2025 KiCAD. CC-BY-SA-4.0 with KiCad library exception; see original STEP header.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **dimensions** — Body 10.3 &#x00D7; 7.5 mm. Height up to 2.65 mm. Pitch 1.27 mm. Typical lead span 10.3 mm.
- **land pattern** — KiCad master treats grounded NC pins as GND.
- **marking** — "DS3231N#". N denotes industrial grade. Keep the RoHS hash. Omit the reel suffix.
- **marking source** — datsheet.pdf p. 1
- **model reference** — Package_SO:SOIC-16W_7.5x10.3mm_P1.27mm
- **open questions** — Electrical sheet refers to a separate package drawing. Confirm mechanical limits independently.
- **orientation** — Pin 1 32 kHz. Pins 5&#x2013;12 must be tied to ground per p. 9. Ground 13 and backup 14.
- **package reference** — 16-pin wide SO. Nominal dimensions based on SO16W geometry.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Maxim Integrated |
| OOMP ID | `electronic_ic_clock_management_real_time_clock_soic_16_wide_maxim_integrated_ds3231sn_t_r` |
| Type | IC |
| Package / style | soic 16 wide |
| Length &#x00D7; width | 10.3 &#x00D7; 7.5 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Supply voltage | 3.3 V nominal |
| Timebase | Integrated crystal and TCXO |








## Purchasing notes

SN# with reel suffix as listed. DS3231M used solely for pin mapping.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 1.27 mm |
| Length | 10.3 mm |
| Maximum Height | 2.65 mm |
| Overall Width Across Leads | 10.3 mm |
| Width | 7.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `DS3231SN#T&R` |
| JLCPCB | [`C9866`](https://jlcpcb.com/partdetail/C9866) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | 32kHz | open_collector |
| 2 | VCC | power_in |
| 3 | ~{INT}/SQW | open_collector |
| 4 | ~{RST} | bidirectional |
| 5 | NC_GND | passive |
| 6 | NC_GND | passive |
| 7 | NC_GND | passive |
| 8 | NC_GND | passive |
| 9 | NC_GND | passive |
| 10 | NC_GND | passive |
| 11 | NC_GND | passive |
| 12 | NC_GND | passive |
| 13 | GND | power_in |
| 14 | VBAT | power_in |
| 15 | SDA | bidirectional |
| 16 | SCL | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Maxim DS3231 p. 1 SN# ordering, p. 9 pin descriptions, p. 18 package reference.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_clock_management_real_time_clock_soic_16_wide_maxim_integrated_ds3231sn_t_r)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `clock_management` |
| 4 | `real_time_clock` |
| 5 | `soic_16_wide` |
| 14 | `maxim_integrated` |
| 15 | `ds3231sn_t_r` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_clock_management_real_time_clock_soic_16_wide_maxim_integrated_ds3231sn_t_r.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_clock_management_real_time_clock_soic_16_wide_maxim_integrated_ds3231sn_t_r.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Soic-16w 7.5x10.3mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-16W_7.5x10.3mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_clock_management_real_time_clock_soic_16_wide_maxim_integrated_ds3231sn_t_r)



[Browse this category](../../navigation/electronic/ic/clock_management/real_time_clock/soic_16_wide/maxim_integrated/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).