# FH RC-ML08W5101FT 4x 5.1 kOhm isolated convex resistor network

`electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin`

FH RC-ML08W5101FT 4x 5.1 kOhm isolated convex resistor network is an OOMP electronic resistor array definition. It uses the 4 x 0603 convex package or form factor. Its listed length and width are 3.2 &#x00D7; 1.6 mm. The definition includes 8 documented pins.


![FH RC-ML08W5101FT 4x 5.1 kOhm isolated convex resistor network studio render](data/display_render/render.png)

Generic KiCad four-resistor array with illustrative ceramic, coating and metal terminations. Marking observed in reference-only distributor image; production lots may vary. Font, ink and placement are illustrative.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Resistor_SMD.3dshapes/R_Array_Convex_4x0603.step)

Model credit: 2017 kicad StepUp. GPL-3.0-or-later with exception in source STEP header.




## Drawing and model handoff

- **board evidence** — The audit identifies 4 references on 4 projects for 5.1 kOhm arrays. Individual board footprints were not inspected here.
- **dimensions** — Body length 3.20 mm basic +-0.20 mm tolerance. Body width 1.60 mm basic +-0.20 mm. Height 0.50 mm +-0.10 mm above seating plane.
- **model reference** — KiCad Device:R_Pack04 symbol and Resistor_SMD:R_Array_Convex_4x0603 footprint verified against the eight-pad layout. 3D model exists in both WRL and STEP (HTTP 200, KiCad 9.0.0 official library).
- **open questions** — Whether the queue's target boards all use +-1% tolerance (F-suffix). Power per element is 1/16 W (62.5 mW), max working voltage 50 V, TCR +-100 ppm/C. The downloaded datasheet is image-based with no extractable text; the series spec covers the whole family so individual value-specific ratings are not separately confirmed beyond distributor listing data.
- **orientation** — Pads 1-4 on the left side, pads 5-8 on the right. No pin-1 indicator; the convex package is symmetric. Equivalent circuit pairs: R1 = pins 1-8, R2 = 2-7, R3 = 3-6, R4 = 4-5 (per Uniroyal datasheet page 4).
- **package reference** — Uniroyal Chip Resistor Array Series specification (anchors the 4D03 family used by C2961563). FH RC-ML08W uses the same ROHM MNR14-style envelope. Page 5 gives 4D03 convex dimensions: L 3.20+-0.20, W 1.60+-0.20, T 0.50+-0.10 mm; pad pitch P 0.80+-0.10 mm.
- **terminals** — Eight gull-wing leads in two columns of four. Pad pitch 0.80 mm +-0.10 mm. Lead width 0.20-0.51 mm, foot length 0.30-0.60 mm.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin` |
| Type | Resistor Array |
| Package / style | 4 x 0603 convex |
| Length &#x00D7; width | 3.2 &#x00D7; 1.6 mm |
| Documented pins | 8 |


## Classification

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `resistor_array` |
| 3 | `4_x_0603_convex` |
| 4 | `5100_ohm` |
| 5 | `8_pin` |












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.5 mm |
| Length | 3.2 mm |
| Width | 1.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RC-ML08W5101FT` |
| LCSC | [`C2961563`](https://www.lcsc.com/product-detail/C2961563.html) |
| JLCPCB | [`C2961563`](https://jlcpcb.com/partdetail/C2961563) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | R1.1 | passive |
| 2 | R2.1 | passive |
| 3 | R3.1 | passive |
| 4 | R4.1 | passive |
| 5 | R4.2 | passive |
| 6 | R3.2 | passive |
| 7 | R2.2 | passive |
| 8 | R1.2 | passive |






## Datasheet


[Datasheet (PDF)](https://www.lcsc.com/datasheet/C2961563.pdf) · [Part listing](https://jlcpcb.com/partdetail/FH-RC-ML08W5101FT/C2961563)

FH RC-ML08W series datasheet via LCSC (C2961563). The Uniroyal Chip Resistor Array Series specification covers the 4D03 convex family used by this catalogue. Page 4 gives the type designation and equivalent circuit; page 5 the 4D03 convex dimensions; page 6 the ratings table. The FH RC-ML08W uses the same ROHM MNR14-style envelope. JLCPCB C2961563 confirms 5.1 kOhm, 4 elements, 62.5 mW, +-1%, +-100 ppm/C, 0603x4 package, 8 pins. An in-stock alternative is RC-ML08W512FT (C2991671) at the same value and tolerance on LCSC.




## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin)


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Manifest** | — | [JSON](data/intake_render/manifest.json) |
| **Preview** | <img src="data/intake_render/preview.webp" alt="Preview" width="160"> | [WEBP](data/intake_render/preview.webp) |
| **Render** | <img src="data/intake_render/render.png" alt="Render" width="160"> | [PNG](data/intake_render/render.png) |
| **Scene** | — | [BLEND](data/intake_render/scene.blend) |
| **R array convex 4x0603** | — | [STEP](data/kicad_models/Resistor_SMD.3dshapes/R_Array_Convex_4x0603.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin)



[Browse this category](../../navigation/electronic/resistor_array/4_x_0603_convex/5100_ohm/README.md)


---

This page is generated from the OOMP part definition by a Roboclick Jinja template. Edit the source taxonomy or template rather than this generated file.