# OPSCO SK6805-EC15 intelligent control RGB LED

`electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15`

OPSCO SK6805-EC15 intelligent control RGB LED is an OOMP electronic led definition. It uses the 1515 package or form factor. Its listed length and width are 1.5 &#x00D7; 1.5 mm. The definition includes 4 documented pins.




![OPSCO SK6805-EC15 intelligent control RGB LED on the millimetre mat](data/display_render/mat.png)

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


Drawing-based 1.5 x 1.5 x 0.65 mm unpowered RGB LED with translucent cover, four corner terminals and visible chip. Internal shapes, pad materials and wire bonds are simplified; illustration, not manufacturer CAD. No printed code shown; four corner terminals, underside orientation mark and internal chip indicated.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://www.opscoled.com/)

Model credit: OOMP drawing-based display illustration. Project source; display only.




## Drawing and model handoff

- **board evidence** — The audit identifies 17 references on 17 projects (queue rank 14). Individual board footprints were not inspected here. Some boards carry a mixed WS2812B/SK6805 label requiring per-board verification of pin order and data direction.
- **dimensions** — Body 1.5 x 1.5 mm nominal with &#x00B1;0.1 mm tolerance. Height 0.65 mm. Four corner leads for bottom-side PCB mounting.
- **model reference** — No suitable KiCad footprint for 1515 package found in installed libraries (version 10.99). The existing LED_SMD:LED_SK6805_PLCC4_2.4x2.7mm_P1.3mm is for a larger variant. Symbol LED:SK6805 has incompatible pin mapping (1=DOUT, 2=VSS, 3=DIN, 4=VDD vs datasheet 1=DIN, 2=VDD, 3=DOUT, 4=GND).
- **open questions** — Whether all queued boards use this exact OPSCO EC15 variant or a compatible SK6805 replacement in 1515 package. Quiescent current value not found in extractable text from datasheet.
- **orientation** — Pin configuration on page 4 shows DIN at pin 1 (bottom-left), VDD at pin 2 (bottom-right), GND at pin 4 (top-left), DOUT at pin 3 (top-right). The bottom view shows a V-notch mark between the upper two pads as orientation indicator. Top face has translucent lens with IC block on left and RGB LED dies arranged vertically on right side.
- **package reference** — OPSO SK6805-EC15 datasheet SK6805-EC15-001 Rev A/1, page 4 mechanical dimensions and pin configuration views.
- **terminals** — Four SMD pads at package corners. Recommended pad size 0.55 x 0.40 mm per pad. Corner arrangement matching the 1.5 mm square body outline. Pin 1 is bottom-left, pin 2 is bottom-right on the bottom view.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15` |
| Type | Led |
| Package / style | 1515 |
| Length &#x00D7; width | 1.5 &#x00D7; 1.5 mm |
| Documented pins | 4 |



## Classification

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `1515` |
| 4 | `rgb` |
| 5 | `sk6805` |
| 6 | `opsco` |
| 7 | `sk6805_ec15` |












## General dimensions

| Measurement | Value |
| --- | ---: |
| Length | 1.5 mm |
| Maximum Height | 0.65 mm |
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


[Datasheet (PDF)](https://www.opscoled.com/) · [Part listing](https://www.lcsc.com/product-detail/C2890035.html)

Guangdong OPSO Technology SK6805-EC15 datasheet SK6805-EC15-001, Rev A/1, 13 pages. Page 3 covers the product overview (5V @ 5mA per channel output, 160 deg viewing angle, translucent lens, built-in reset circuit, 256-level grayscale, single-line zero code protocol, 800 Kbps data rate). Page 4 gives mechanical dimensions (1.5 x 1.5 mm body, height 0.65 mm, &#x00B1;0.1 mm tolerance), pin configuration (1=DIN, 2=VDD, 3=DOUT, 4=GND) and recommended pad size reference on page 5 (0.55 x 0.40 mm per corner pad). Page 5 has operating voltage VDD 3.7 to 5.5 V, operation temperature -40 to +80 C, ESD 2 kV human mode. Page 6 gives IC electrical parameters (VDD typ 5.0 V, B/G/R output drive current typ 5 mA range 4.7-6.3 mA at VDS=1V, PWM frequency 1 kHz). Page 7 shows suggested data transmission timing. The downloaded PDF is image-based with bilingual Chinese/English text.




## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15)


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Datsheet** | — | [PDF](data/datsheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15)




---

This page is generated from the OOMP part definition by a Roboclick Jinja template. Edit the source taxonomy or template rather than this generated file.