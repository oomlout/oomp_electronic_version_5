# SparkFun Voice Box SpeakJet SMD wide interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/audio/speech_synthesizer_speakjet_interface/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`67YDXB`** or the three words **afford hotel give**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm firmware, IO thresholds, event pin defaults, oscillator and wide package. Reject DIP-18.
- **board evidence** — SparkFun Voice Box Shield U2 SPEAKJETSMD_WIDE SO-18W. Two 9-pin rows on 1.27 mm pitch with centres 9.5758 mm apart. GND 5, RX 10, M0 13 grounded, VCC 14 and VOICE 18 to V_OUT. Search for wide SMD SpeakJet did not identify an explicit IC order and matching drawing. Do not substitute a bare MCU or use DIP literature as land evidence.
- **dimensions** — Layer 21 outline 11.303 &#x00D7; 7.366. Two rows of nine 0.762 &#x00D7; 1.143 lands on 1.27 pitch. Model estimates 2.55 high and 10.4 total lead span.
- **land pattern** — Original board data via ranked_intake --batch 601_1100 1024 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 1024. Approximate display only.
- **orientation** — Original R0. EAGLE pin 1 lower left at X &#x2212;5.08 Y &#x2212;4.7879, pin 9 lower right, pin 10 upper right and 18 upper left.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 1024, U2. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_ic_audio_speech_synthesizer_speakjet_interface_soic_18_wide` |
| Type | IC |
| Package / style | soic 18 wide |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | 1&#x2013;4 E7 through E4, 5 GND, 6&#x2013;9 E3 through E0. 10 RX via N$3, 11 RST, 12 M1 via N$15, 13 M0 GND, 14 VCC, 15 D2/BHF open, 16 D1/SPK to SPK, 17 D0/RDY to RDY, 18 VOICE to V_OUT. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No verified order assigned. Evidence needed &#x2014; Exact SpeakJet SMD order and package drawing.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 11.303 mm |
| Body Width | 7.366 mm |
| Estimated Height | 2.55 mm |
| Land Length | 1.143 mm |
| Land Width | 0.762 mm |
| Lead Pitch | 1.27 mm |
| Row Spacing | 9.5758 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_audio_speech_synthesizer_speakjet_interface_soic_18_wide)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `audio` |
| 4 | `speech_synthesizer_speakjet_interface` |
| 5 | `soic_18_wide` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_audio_speech_synthesizer_speakjet_interface_soic_18_wide)



[Browse this category](../../navigation/electronic/ic/audio/speech_synthesizer_speakjet_interface/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).