# Adafruit TFT144 1.44 inch FPC1441609 panel interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/1_44_inch/16_pin/0_8_mm_pitch/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`9MGVPZ`** or the three words **wall distance keen**.






## Drawing and model handoff

- **assembly** — Hold assembly. Both pp. 4 and 10 require GND on pin 16, open on PCB. Pages 9 and 12 limit VDD to 3.0 V while p. 10 and PCB specify 3.3 V. Confirm supplier revision, voltage, pin 16, backlight current, fitting, temperature and sequencing.
- **board evidence** — Adafruit TFT144 TFT2 MR90. Board routes 1/2/4/11/15 GND, 5/12 +3V3, 6 TFTRESET, 7 TFTDC, 8 SCK, 9 MOSI, 10 TFTCS, 13 +3V3 and 14 N$5. Pins 3 and 16 open. Distinct from the fourteen-contact panel at rank 388.
- **dimensions** — 32.2 &#x00D7; 38.2 &#x00B1;0.2 mm outline, thickness 3.01 maximum without DT. Glass 28.9 &#x00D7; 33.5. Active area 26.4 &#x00D7; 26.5. Unfolded flex 27.92 wide, 10.93 projection. Board silk 32.004 &#x00D7; 37.465 differs. Four &#x00D8;0.8 board holes on 29.718 &#x00D7; 37.211 centres lack corresponding panel features.
- **land pattern** — Page 4 tail 16 contacts 0.40 wide on 0.80 pitch. EAGLE board 0.50 &#x00D7; 2.00 lands at Y 0.235. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 1030. Unfolded display from pp. 3&#x2013;4. Window position, moulding, flex shoulder, tab holes, contact length, face and finish illustrative.
- **orientation** — MR90. Unmirrored EAGLE pin 1 right at X +6 and 16 left at &#x2212;6. Page 4 rear view has 1 left and 16 right. Confirm contact face, bend, adhesive and mounting side.
- **package reference** — Adafruit TFT144 TFT2. FPC1441609 Specification For Approval V1.0 pp. 1, 3&#x2013;4, 9&#x2013;10 and 12, https://cdn-shop.adafruit.com/datasheets/FPC1441609_ST7735R%282010-10-18%29.pdf. Page 4 drawing carries S018TQQ001NH, distinct from cover.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_display_tft_1_44_inch_16_pin_0_8_mm_pitch_fpc1441609_interface` |
| Type | Display |
| Package / style | tft |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backlight | Page 9 VF 3.2 V typical at 30 mA test condition. Current limit unconfirmed. |
| Controller | ST7735R, 128 &#x00D7; 128 RGB, 4-wire SPI, white LED backlight, 12 o&#x2019;clock viewing direction. |
| Pinout | Per pp. 4 and 10. Pins 1/2/4/11/15/16 GND, 3 NC, 5/12 VDD, 6 /RESET, 7 A0 data high, 8 SCL, 9 SDA, 10 /CS, 13 LEDA, 14 LEDK. |
| Voltage | Pages 9 and 12 VDD 2.6&#x2013;3.0 V, 2.8 V typical. IDD typical 5 mA at 2.8 V. VIH 0.8 VDD to VDD. Page 10 conflicts at 3.3 V. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

FPC1441609 confirmed as module designation only. Manufacturer, order suffix and current revision unknown. Hold for VDD and pin 16 discrepancies.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Height | 26.5 mm |
| Active Width | 26.4 mm |
| Contact Pitch | 0.8 mm |
| Contact Span | 12.0 mm |
| Contact Width | 0.4 mm |
| Flex Projection | 10.93 mm |
| Flex Width | 27.92 mm |
| Lcd Height | 33.5 mm |
| Lcd Width | 28.9 mm |
| Maximum Thickness | 3.01 mm |
| Outline Height | 38.2 mm |
| Outline Width | 32.2 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_1_44_inch_16_pin_0_8_mm_pitch_fpc1441609_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `1_44_inch` |
| 5 | `16_pin` |
| 6 | `0_8_mm_pitch` |
| 7 | `fpc1441609_interface` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_1_44_inch_16_pin_0_8_mm_pitch_fpc1441609_interface)



[Browse this category](../../navigation/electronic/display/tft/1_44_inch/16_pin/0_8_mm_pitch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).