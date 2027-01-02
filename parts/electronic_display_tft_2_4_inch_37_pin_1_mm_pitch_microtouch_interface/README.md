# Microtouch 37-way 320 &#x00D7; 240 touch display interface (board reference, size disputed)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/2_4_inch/37_pin/1_mm_pitch/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`5CSCJC`** or the three words **adult lend antique**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify panel size, controller, flex, LED limits, bus mode and multiplexed touch before fitting. U$2 grounds NC-labelled 11 and 21. At rank 713 the ILI9325 library labels these IMO and IM3, tying 11 high and 21 low. Never assume NC or identical bus configuration.
- **board evidence** — Original schematic describes 2.4 inch JCTTQ2437PS01-T01. Original board and Adafruit 330 photo both show microTouch2v4. Adafruit lists 2.8 inch 320 &#x00D7; 240 resistive touch. Flex sticker reads HUA CHUANG, with no legible order. The library name may be stale. Preserve both sources.
- **dimensions** — Converted U$2 has 37 rear 3 &#x00D7; 0.6 mm lands on 1 mm pitch plus 4 &#x00D7; 1.5 supports at X &#x2212;0.5, Y &#x00B1;19.5. Adafruit 330 photo scaled against 50 &#x00D7; 45 mm PCB gives roughly 49 &#x00D7; 69 mm panel. Illustrative 2.8 inch 4:3 active area 42.67 &#x00D7; 56.90 mm, thickness 3.2 and tail projection 9 mm.
- **land pattern** — Original board data via ranked_intake --batch 601_1100 1004 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 1004. Approximate depiction of the 2.8 inch retail assembly. Board pad widths used for illustrative fingers. No production geometry or paper inspection sticker represented.
- **orientation** — Converted rear layer 180&#x00B0;. Pin 1 local Y +18, pin 37 at &#x2212;18. Flex unfolded for illustration. Verify actual contact face and fold.
- **package reference** — Microtouch U$2, rank 1004. https://www.adafruit.com/product/330 and reverse photograph https://cdn-shop.adafruit.com/970x728/330-03.jpg. EAGLE LCD371MM library description conflicts with shipped panel size.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_display_tft_2_4_inch_37_pin_1_mm_pitch_microtouch_interface` |
| Type | Display |
| Package / style | tft |


## Electrical specifications

| Property | Value |
| --- | --- |
| Comparison | Same 37-way pattern as rank 713, different board use. Both CN1 and CN2 there ground DB0&#x2013;7 for 8-bit operation, apply VCC to 11 and use 0.50 &#x00D7; 3 lands. U$2 routes 16 data lines with 11 grounded and uses 0.60 &#x00D7; 3 lands plus supports. Mode-strapped variants may share glass, but a common order is unverified. |
| Pinout | 1&#x2013;4 DB0&#x2013;3, 5 GND, 6 VCC, 7&#x2013;10 CS/RS/WR/RD. 12&#x2013;15 X+/Y+/X&#x2212;/Y&#x2212; share DB4/5/14/15. 16 LEDA VCC, 17&#x2013;20 cathodes. 22 DB4, 23&#x2013;30 labelled DB10&#x2013;17 but wired DB8&#x2013;15. 31 RESET, 32 VCI, 33 VCC, 34 GND, 35&#x2013;37 DB5&#x2013;7. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Keep on hold. The 2.4 inch ID reflects the EAGLE library description, while Adafruit 330 lists a 2.8 inch fitted display. Require installed revision, flex drawing, controller, mode straps and exact order.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 1 mm |
| Contact Span | 36 mm |
| Estimated Active Height | 56.9 mm |
| Estimated Active Width | 42.67 mm |
| Estimated Panel Length | 69 mm |
| Estimated Panel Width | 49 mm |
| Estimated Thickness | 3.2 mm |
| Support Pitch | 39 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_2_4_inch_37_pin_1_mm_pitch_microtouch_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `2_4_inch` |
| 5 | `37_pin` |
| 6 | `1_mm_pitch` |
| 7 | `microtouch_interface` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_2_4_inch_37_pin_1_mm_pitch_microtouch_interface)



[Browse this category](../../navigation/electronic/display/tft/2_4_inch/37_pin/1_mm_pitch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).