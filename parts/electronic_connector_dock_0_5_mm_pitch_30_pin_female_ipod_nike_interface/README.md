# SparkFun Nike adapter 30-contact iPod dock socket interface (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/dock/0_5_mm_pitch/30_pin/female/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`4MQTUK`** or the three words **issue pride mouse**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm socket drawing, keying, peg sizes and solder-tab fit against a DEV-08035 sample. Check TX/RX convention and 3.3 V levels before connection.
- **board evidence** — SparkFun Nike iPod adapter U$2 is a female dock receptacle R270. Thirty 0.5 mm pitch pins, 31/32 shell tabs, four locating holes. TX 12, RX 13 and 3.3 V 18 used. USB data lands 25/27 open. Source U$2 uses IPOD_FEMALE_CONNECTOR. Names follow the source symbol, including SCHROME_OUT and SLUM_OUT. Pins 7, 14 and 17 are only numbered there. Pin 2 is named GND but left unwired. Contacts 31/32 are mechanical shell tabs.
- **dimensions** — Layer 51 body 21.4 &#x00D7; 6.05. Pin lands 0.35 &#x00D7; 1.75, anchor lands 1.4 &#x00D7; 2.05. Locating drills &#x00D8;1.1 at X &#x00B1;6.25 Y 2.125 and &#x00D8;1.3 at X &#x00B1;10.825 Y 5.025. Model estimates height 3.1, tongue, contacts and pegs.
- **land pattern** — Original board data via ranked_intake --batch 601_1100 1006 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 1006. Approximate display only.
- **orientation** — R270. EAGLE pin 1 X &#x2212;7.25, 30 at +7.25, Y 0. Shell 31/32 at X &#x00B1;11.65 Y 2.475. Confirm host versus accessory, socket key and numbering.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 1006, U$2. See queue/601_1100/research.json. Original SparkFun IPOD_CONNECTOR_FEMALE device description specifies DEV-08035, the device-side female socket used to accept accessories. The library explicitly cautions that the symbol and footprint have yet to be proven in production.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_dock_0_5_mm_pitch_30_pin_female_ipod_nike_interface` |
| Type | Connector |
| Package / style | dock |
| Documented pins | 32 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | iPod host side. No USB bus, FireWire power or audio paths connected on DEV-08245. Do not power from pin 23 or the FireWire pins. |
| Pinout | 1/11/15/16/29/30 GND. Pin 12 TX to TXD, 13 RX to USB-RX and 18 to 3.3 V. Pins 2&#x2013;10, 14, 17, 19&#x2013;28 and 31/32 unconnected. USB 25 and 27 unused. |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Legacy source SKU DEV-08035. Cross-reference https://core-electronics.com.au/ipod-connector-female-smd.html. Manufacturer order and mounting drawing still unverified. Hold assembly. Confirm socket drawing, keying, peg sizes and solder-tab fit against a DEV-08035 sample. Check TX/RX convention and 3.3 V levels before connection.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Anchor Pitch | 23.3 mm |
| Body Depth | 6.05 mm |
| Body Width | 21.4 mm |
| Contact Pitch | 0.5 mm |
| Contact Span | 14.5 mm |
| Estimated Height | 3.1 mm |
| Inner Drill | 1.1 mm |
| Inner Drill Spacing | 12.5 mm |
| Land Length | 1.75 mm |
| Land Width | 0.35 mm |
| Outer Drill | 1.3 mm |
| Outer Drill Spacing | 21.65 mm |
| Tab Length | 2.05 mm |
| Tab Width | 1.4 mm |






## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | passive |
| 2 | GND | passive |
| 3 | RIGHT_OUT | passive |
| 4 | LEFT_OUT | passive |
| 5 | RIGHT_IN | passive |
| 6 | LEFT_IN | passive |
| 7 | PAD_7 | passive |
| 8 | VIDEO_OUT | passive |
| 9 | SCHROME_OUT | passive |
| 10 | SLUM_OUT | passive |
| 11 | GND | passive |
| 12 | TX | passive |
| 13 | RX | passive |
| 14 | PAD_14 | passive |
| 15 | GND | passive |
| 16 | GND | passive |
| 17 | PAD_17 | passive |
| 18 | 3.3V | passive |
| 19 | FW_12V | passive |
| 20 | FW_12V | passive |
| 21 | ACC_INDICATOR | passive |
| 22 | FW_TPA- | passive |
| 23 | USB_5V | passive |
| 24 | FW_TPA+ | passive |
| 25 | USB_D- | passive |
| 26 | FW_TPB- | passive |
| 27 | USB_D+ | passive |
| 28 | FW_TPB+ | passive |
| 29 | GND | passive |
| 30 | GND | passive |
| 31 | SHELL_31 | passive |
| 32 | SHELL_32 | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_dock_0_5_mm_pitch_30_pin_female_ipod_nike_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `dock` |
| 4 | `0_5_mm_pitch` |
| 5 | `30_pin` |
| 6 | `female` |
| 7 | `ipod_nike_interface` |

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
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_dock_0_5_mm_pitch_30_pin_female_ipod_nike_interface)



[Browse this category](../../navigation/electronic/connector/dock/0_5_mm_pitch/30_pin/female/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).