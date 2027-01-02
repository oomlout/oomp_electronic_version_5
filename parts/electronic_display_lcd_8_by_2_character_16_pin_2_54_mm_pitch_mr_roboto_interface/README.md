# Mr Roboto eight-by-two character LCD interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/lcd/8_by_2_character/16_pin/2_54_mm_pitch/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`FNE9CB`** or the three words **arctic canoe hidden**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check offset kit header alignment, 4-bit timing, contrast, logic supply and LED current.
- **board evidence** — Mr Roboto U3 LCD-8x2 uses 8X2-KIT variant of LCD-16X2. Four 2 mm holes at 36 &#x00D7; 30 mm centres and 2 &#x00D7; 8 plated contacts. R/W and DB0&#x2013;3 grounded, DB4&#x2013;7 to MOSI/D8/D7/D4. Backlight on 15/16.
- **dimensions** — Layer 51 window 30.4 &#x00D7; 13.9 inside a 36 &#x00D7; 23.2 bezel. Board drawn across X &#x00B1;20 and Y &#x2212;11.6 to +18.4, plus lower tabs to Y &#x2212;15. Lower &#x00D8;2 holes sit on that tab edge. Model extends tabs to &#x2212;17 for display only and estimates 1.6 board plus 7.5 bezel.
- **land pattern** — Original board data via ranked_intake --batch 601_1100 1021 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 1021. Approximate display only.
- **orientation** — Original R0. Local two-row holes at Y 13.73 and 16.27 from X &#x2212;7.62 (pins 1/2) to +10.16 (15/16). Four &#x00D8;2 mounting holes at X &#x00B1;18 and Y &#x00B1;15. Check edge clearance before selecting hardware.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 1021, U3. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_display_lcd_8_by_2_character_16_pin_2_54_mm_pitch_mr_roboto_interface` |
| Type | Display |
| Package / style | lcd |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | 1 VSS, 2 VDD, 3 VO. 4 RS to SCK, 5 R/W grounded, 6 E to MISO. DB0&#x2013;3 grounded. DB4&#x2013;7 to MOSI, D8, D7 and D4. 15 LED anode N$3 and 16 cathode GND. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No verified order assigned. Amotec ADM0802A-FSY-YBS/3.3V Rev A p. 1 has the same 36 &#x00D7; 30 mounting geometry and 30.4 &#x00D7; 13.9 viewing area. The drawing shows a centred header, but the kit row midpoint is +1.27 mm relative to the mounting pattern. Do not assume a simultaneous fit. The sibling non-kit library references ADM0802A only as an unverified lead. On the kit board NCP1402 drives VCC and Q1 feeds pin 15 directly. Verify converter suffix, header alignment and backlight current limiting. Page 3 specifies VDD 2.7&#x2013;3.3 V, VF 3.0 V typical and IF 10 mA typical, 15 mA maximum.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 2.54 mm |
| Header Drill | 1 mm |
| Mount Drill | 2 mm |
| Mount Spacing X | 36 mm |
| Mount Spacing Y | 30 mm |
| Outline Width | 40 mm |
| Window Height | 13.9 mm |
| Window Width | 30.4 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_lcd_8_by_2_character_16_pin_2_54_mm_pitch_mr_roboto_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `lcd` |
| 4 | `8_by_2_character` |
| 5 | `16_pin` |
| 6 | `2_54_mm_pitch` |
| 7 | `mr_roboto_interface` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_lcd_8_by_2_character_16_pin_2_54_mm_pitch_mr_roboto_interface)



[Browse this category](../../navigation/electronic/display/lcd/8_by_2_character/16_pin/2_54_mm_pitch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).