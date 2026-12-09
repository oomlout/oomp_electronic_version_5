# YAGEO YC164-JR-07100RL 4x 100 ohm isolated convex resistor network

`electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin`

YAGEO YC164-JR-07100RL 4x 100 ohm isolated convex resistor network is an OOMP electronic resistor array definition. It uses the 4 x 0603 convex package or form factor. Its listed length and width are 3.2 &#x00D7; 1.6 mm. The definition includes 8 documented pins.


![YAGEO YC164-JR-07100RL 4x 100 ohm isolated convex resistor network studio render](data/display_render/render.png)

Generic KiCad four-resistor array with illustrative ceramic, coating and metal terminations. Marking text is documented; font, ink and placement are illustrative. Marking composited in linear light from shared path-traced material passes; indirect reflections are approximate.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Resistor_SMD.3dshapes/R_Array_Convex_4x0603.step)

Model credit: 2017 kicad StepUp. GPL-3.0-or-later with exception in source STEP header.




## Drawing and model handoff

- **board evidence** — The audit identifies 2 references on 2 projects for 100 ohm arrays. Individual board footprints were not inspected here.
- **dimensions** — Body length 3.20 mm basic +-0.15 mm. Body width 1.60 mm +-0.15 mm. Height 0.50 mm +-0.15 mm above seating plane (H1). Total height including terminations 0.65 mm +-0.05 mm (H).
- **model reference** — KiCad Device:R_Pack04 symbol and Resistor_SMD:R_Array_Convex_4x0603 footprint verified against the eight-pad layout. Pad positions match: left side at x=-0.9 mm (pads 1-4), right side at x=+0.9 mm (pads 5-8). Y coordinates +-0.4 and +-1.2 mm give 0.80 mm pitch, consistent with datasheet P=0.80+-0.05 mm. 3D STEP model installed locally at KICAD10_3DMODEL_DIR/Resistor_SMD.3dshapes/R_Array_Convex_4x0603.step.
- **open questions** — Whether the queue target boards all use +-5% tolerance (-JR-) or require +-1% (-FR-). Power per element is 1/16 W (62.5 mW), max working voltage 50 V, TCR +-200 ppm/C. Package marking "101" follows the YAGEO marking rule (page 3); no product photo available for visual confirmation.
- **orientation** — Pads 1-4 on left side, pads 5-8 on right. No pin-1 indicator; the convex package is symmetric. Equivalent circuit pairs: R1 = pins 1-8, R2 = 2-7, R3 = 3-6, R4 = 4-5 (per YAGEO datasheet page 5).
- **package reference** — YAGEO YC/TC datasheet V.11 (Sep 25, 2025). YC164 convex surface-mount array with four isolated resistors. Page 6 gives dimensions: L 3.20+-0.15 mm, W 1.60+-0.15 mm, H 0.65+-0.05 / H1 0.50+-0.15 mm, pitch P 0.80+-0.05 mm, termination width T 0.60+-0.10 mm. Page 3 confirms YC164 uses E-24 series 3-digit marking code. The -JR- suffix denotes +-5% tolerance; for +-1% use -FR-.
- **terminals** — Eight convex chip terminations, four on each long side. Pad pitch 0.80 mm +-0.05 mm. Termination width 0.60 mm +-0.10 mm. Convex termination geometry per datasheet page 6.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin` |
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
| 4 | `100_ohm` |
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
| Manufacturer part number | `YC164-JR-07100RL` |
| LCSC | [`C424283`](https://www.lcsc.com/product-detail/C424283.html) |
| Mouser | [`603-YC164-JR-07100RL`](https://www.mouser.com/c/?q=603-YC164-JR-07100RL) |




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

[View the datasheet](data/datasheet.pdf)



YAGEO YC/TC Array Chip Resistors datasheet V.11 (Sep 25, 2025), local datsheet.pdf. Page 2 gives ordering code structure and convex termination style for YC164; page 3 gives marking rules &#x2014; YC164 uses E-24 series 3-digit code with first two digits as significant figure and 3rd digit as number of zeros. For 100 ohm the code is "101". Page 5 gives equivalent circuit for isolated arrays. Page 6 gives YC164 dimensions: L 3.20+-0.15, W 1.60+-0.15, H 0.65+-0.05 / H1 0.50+-0.15 mm, pad pitch P 0.80+-0.05 mm. Page 7 gives YC164 electrical ratings: 1/16 W per element, -55 to +155 deg C, 50 V MWV, E24 +-5%, +-200 ppm/C. Mouser listing confirms 100 ohm, +-5%, isolated, 4 resistor, 8 pin, 3.2 x 1.6 x 0.6 mm. LCSC C424283 confirms same part.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin)


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **R array convex 4x0603** | — | [STEP](data/kicad_models/Resistor_SMD.3dshapes/R_Array_Convex_4x0603.step) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin)




---

This page is generated from the OOMP part definition by a Roboclick Jinja template. Edit the source taxonomy or template rather than this generated file.