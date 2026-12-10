# LED Color APA102-2020 clocked RGB LED

`electronic_led_2020_rgb_apa102_led_color_apa102_2020`

LED Color APA102-2020 clocked RGB LED is an OOMP electronic led definition. It uses the 2020 package or form factor. Its listed length and width are 2.0 &#x00D7; 2.0 mm. The definition includes 6 documented pins.




![LED Color APA102-2020 clocked RGB LED on the millimetre mat](data/display_render/mat.png)

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


Drawing-based 2 x 2 x 0.9 mm unpowered RGB LED with transparent cover, six gold terminals and visible chip. Internal contact shapes and wire bonds are simplified; illustration, not manufacturer CAD. No printed code visible in manufacturer photo; six terminals and internal chip shown.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://cdn-learn.adafruit.com/assets/assets/000/084/593/original/APA102-2020_SMD_LED.pdf?1574117728)

Model credit: OOMP drawing-based display illustration. Project source; display only.




## Drawing and model handoff

- **board evidence** — The audit identifies 60 references on SparkFun's LuMini ring project (queue rank 12). Individual board footprints were not inspected here; the SparkFun hookup guide confirms APA102 in 2020 package.
- **dimensions** — Body 2.0 x 2.0 mm nominal with height 0.9 mm. Six SMD pads arranged around the package perimeter, three on each long side plus two wider center-edge pads at top and bottom edges of the package. Viewing angle 160 degrees. Operating voltage 5V typical, maximum 5.5V. Operating temperature -40 to +70 C.
- **model reference** — KiCad 10.99 installed libraries. Footprint LED_SMD:LED-APA102-2020 verified with six numbered pads plus two wider center-edge pads sharing numbers 1 and 6. Symbol LED:APA102-2020 has the correct six-pin function mapping matching the datasheet pin table. No 3D model found locally or on GitLab.
- **open questions** — LCSC C22439302 is currently out of stock. Package marking could not be verified at this scale (2x2mm). Whether all LuMini ring revisions use this exact Led-Color variant or a compatible APA102-2020 replacement.
- **orientation** — The datasheet shows VDD on one side and data/clock signals distributed across both sides. Pin numbering follows KiCad symbol LED:APA102-2020 which maps to the footprint pad numbering. No pin-1 polarity marking documented on the package itself; the lens face is top-side.
- **package reference** — APA102-2020 Super LED datasheet (Shenzhen LED Color Opto Electronic), page 2 physical dimensions drawing and product specifications table. Manufacturer www.led-color.com.
- **terminals** — Six SMD pads on the perimeter. Left side (top to bottom): VDD at pin 1, GND at pin 2 center position, CKO at pin 3. Right side (top to bottom): SDI at pin 4, CKI at pin 5 center position, SDO at pin 6. Two additional wider pads shared with pins 1 and 6 at the top and bottom edges respectively.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_led_2020_rgb_apa102_led_color_apa102_2020` |
| Type | Led |
| Package / style | 2020 |
| Length &#x00D7; width | 2.0 &#x00D7; 2.0 mm |
| Documented pins | 6 |



## Classification

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `2020` |
| 4 | `rgb` |
| 5 | `apa102` |
| 6 | `led_color` |
| 7 | `apa102_2020` |












## General dimensions

| Measurement | Value |
| --- | ---: |
| Length | 2.0 mm |
| Maximum Height | 0.9 mm |
| Width | 2.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `APA102-2020` |
| LCSC | [`C22439302`](https://www.lcsc.com/product-detail/C22439302.html) |
| JLCPCB | [`C22439302`](https://jlcpcb.com/partdetail/C22439302) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD | power_in |
| 2 | CKO | output |
| 3 | SDO | output |
| 4 | SDI | input |
| 5 | CKI | input |
| 6 | GND | power_in |






## Datasheet


[Datasheet (PDF)](https://cdn-learn.adafruit.com/assets/assets/000/084/593/original/APA102-2020_SMD_LED.pdf?1574117728) · [Part listing](https://www.lcsc.com/product-detail/C22439302.html)

Shenzhen LED Color Opto Electronic APA102-2020 Super LED datasheet, 6 pages. Page 1 covers the general description (CMOS process, three-color RGB driver, 256-level grayscale, clocked data protocol). Page 2 gives product specifications table: SMD-6P, 2.0 x 2.0 x 0.9 mm body, 160 deg viewing angle, 5V supply, operating -40 to +70 C. Pin function table shows SDI (data input), CKI (clock input), SDO (data output), CKO (clock output), GND, VCC (+5V). Physical dimension drawing shows six pads around the package perimeter with three on each side. Page 3 has absolute maximum ratings (supply -0.3 to 6.0V, operating -40 to +70 C), electrical characteristics (VDD typ 5.0/max 5.5V, VREG 4.4-4.7V), and cascading data structure diagrams. Pages 4-5 cover brightness settings, PWM timing and reliability. The downloaded PDF is image-based with headers containing manufacturer text on each page.




## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_2020_rgb_apa102_led_color_apa102_2020)


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_led_2020_rgb_apa102_led_color_apa102_2020.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_led_2020_rgb_apa102_led_color_apa102_2020.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_2020_rgb_apa102_led_color_apa102_2020)




---

This page is generated from the OOMP part definition by a Roboclick Jinja template. Edit the source taxonomy or template rather than this generated file.