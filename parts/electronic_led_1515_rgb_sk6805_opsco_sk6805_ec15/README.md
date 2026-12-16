# OPSCO SK6805-EC15 intelligent control RGB LED

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/led/1515/rgb/sk6805/opsco/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3U4LX`** or the three words **girl push icon**.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![OPSCO SK6805-EC15 intelligent control RGB LED on the millimetre mat](data/display_render/mat.png) | ![OPSCO SK6805-EC15 intelligent control RGB LED studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


<details>
<summary>Model sources, markings and limitations</summary>

Drawing-based 1.5 x 1.5 x 0.65 mm unpowered RGB LED with translucent cover, four corner terminals and visible chip. Internal shapes, pad materials and wire bonds are simplified; illustration, not manufacturer CAD. No printed code shown; four corner terminals, underside orientation mark and internal chip indicated.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://www.opscoled.com/)

Model credit: OOMP drawing-based display illustration. Project source; display only.

</details>

*The renders are illustrative. Check the drawing and datasheet before using dimensions or markings.*




## Drawing and model handoff

- **board evidence** — The audit identifies 17 references on 17 projects (queue rank 14). Individual board footprints were not inspected here. Some boards carry a mixed WS2812B/SK6805 label requiring per-board verification of pin order and data direction.
- **dimensions** — Body 1.5 x 1.5 mm nominal with &#x00B1;0.1 mm tolerance. Height 0.65 mm nominal, &#x00B1;0.1 mm. Four corner leads for bottom-side PCB mounting.
- **model reference** — The KiCad SK6805 master supplies the four pad identities only. The EC15 generator uses the 1515 drawing for all geometry, remaps the symbol and excludes the larger variant's STEP.
- **open questions** — Whether all queued boards use this exact OPSCO EC15 variant or a compatible SK6805 replacement in 1515 package. Quiescent current value not found in extractable text from datasheet.
- **orientation** — In the top view DIN is pin 1 (bottom-left), VDD is pin 2 (bottom-right), GND is pin 4 (top-left), and DOUT is pin 3 (top-right). The bottom view is mirrored, with a V-notch near pin 3. Top face has translucent lens with IC block on left and RGB LED dies arranged vertically on right side.
- **package reference** — OPSO SK6805-EC15 datasheet SK6805-EC15-001 Rev A/1, page 4 mechanical dimensions and pin configuration views.
- **terminals** — Four SMD pads at package corners. Recommended PCB pads are 0.55 x 0.55 mm with 0.40 mm gaps. In the bottom view pin 1 is bottom-right and pin 2 is bottom-left.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Guangdong OPSCO Technology |
| OOMP ID | `electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15` |
| Type | LED |
| Package / style | 1515 |
| Length &#x00D7; width | 1.5 &#x00D7; 1.5 mm |
| Documented pins | 4 |













## General dimensions

| Measurement | Value |
| --- | ---: |
| Length | 1.5 mm |
| Maximum Height | 0.75 mm |
| Width | 1.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SK6805-EC15` |
| LCSC | [`C2890035`](https://www.lcsc.com/product-detail/C2890035.html) |
| JLCPCB | [`C2890035`](https://jlcpcb.com/partdetail/C2890035) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | DIN | input |
| 2 | VDD | power_in |
| 3 | DOUT | output |
| 4 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Guangdong OPSO Technology SK6805-EC15 datasheet SK6805-EC15-001, Rev A/1, 13 pages. Page 3 covers the product overview (5V @ 5mA per channel output, 160 deg viewing angle, translucent lens, built-in reset circuit, 256-level grayscale, single-line zero code protocol, 800 Kbps data rate). Page 4 gives mechanical dimensions (1.5 x 1.5 mm body, height 0.65 mm, &#x00B1;0.1 mm tolerance), pin configuration (1=DIN, 2=VDD, 3=DOUT, 4=GND) and recommended pad size reference on page 5 (0.55 x 0.55 mm pads with 0.40 mm gaps). Page 5 has operating voltage VDD 3.7 to 5.5 V, operation temperature -40 to +80 C, ESD 2 kV human mode. Page 6 gives IC electrical parameters (VDD typ 5.0 V, B/G/R output drive current typ 5 mA range 4.7-6.3 mA at VDS=1V, PWM frequency 1 kHz). Page 7 shows suggested data transmission timing. The downloaded PDF is image-based with bilingual Chinese/English text.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `1515` |
| 4 | `rgb` |
| 5 | `sk6805` |
| 6 | `opsco` |
| 7 | `sk6805_ec15` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Datsheet** | — | [PDF](data/datsheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15)



[Browse this category](../../navigation/electronic/led/1515/rgb/sk6805/opsco/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).