# Maxim MAX9814ETD+T microphone amplifier with automatic gain control and electret bias, TDFN-14

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/amplifier/microphone_automatic_gain_control/tdfn_14/maxim_integrated/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5A871W`** or the three words **manual gun fun**.






## Drawing and model handoff

- **assembly** — Connect NC pins 4 and 11 to GND per p. 7. Ground and solder EP 15. Review paste, bias filtering and gain straps.
- **board evidence** — Adafruit 1713 U$1 symbol and nets agree including 2 tied high, 4/7/11 and P$THERMAL grounded, 6 output, 9 A/R and 10 GAIN. Verify assembly suffix and stencil before substitution.
- **dimensions** — Body 3.00 &#x00B1;0.10 square, height 0.75 &#x00B1;0.05. Paddle 1.70 &#x00D7; 2.30 &#x00B1;0.10 per 21-0137X.
- **land pattern** — 90-0062D cited by datasheet p.12 lists +1 and +3F, same critical dimensions as +2 per 21-0137X. 1.78 &#x00D7; 2.35 EP. TDFN library terminals 0.775 &#x00D7; 0.20 on 2.975 centres vs drawing and host 0.70 &#x00D7; 0.20 on 2.95. Host thermal pad only 1.27 &#x00D7; 2.35 without paste layer.
- **marking** — LCSC C41714 top and Adafruit 1713 rear show ADB above different second rows. Use only ADB. P. 7 locates the plus at CT. Represent it with the KiCad index.
- **model reference** — KiCad DFN proxy 3 &#x00D7; 2.98 &#x00D7; 0.77 within case tolerances. Index shape, moulding and lettering placement approximate.
- **orientation** — KiCad top pin 1 upper left. Read ADB vertically down right of the index, with plus at pin 1.
- **package reference** — T1433+2 TDFN-EP, 14 terminals with exposed ground. Tape and reel.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Maxim Integrated |
| OOMP ID | `electronic_ic_amplifier_microphone_automatic_gain_control_tdfn_14_maxim_integrated_max9814etd_t` |
| Type | IC |
| Package / style | tdfn 14 |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 15 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Bias | 2 V electret supply |
| Gain | 40, 50 or 60 dB before compression |
| Supply | 2.7 to 5.5 V |
| Temperature | -40 to +85 &#x00B0;C |





## Engineering drawings


[![Maxim MAX9814ETD+T microphone amplifier with automatic gain control and electret bias, TDFN-14 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.75 mm |
| Length | 3.0 mm |
| Paddle Length | 2.3 mm |
| Paddle Width | 1.7 mm |
| Pitch | 0.4 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MAX9814ETD+T` |
| JLCPCB | [`C41714`](https://jlcpcb.com/partdetail/C41714) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CT | passive |
| 2 | ~{SHDN} | passive |
| 3 | CG | passive |
| 4 | NC/GND | passive |
| 5 | VDD | passive |
| 6 | MICOUT | passive |
| 7 | GND | passive |
| 8 | MICIN | passive |
| 9 | A/R | passive |
| 10 | GAIN | passive |
| 11 | NC/GND | passive |
| 12 | BIAS | passive |
| 13 | MICBIAS | passive |
| 14 | TH | passive |
| 15 | EP/GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ADI MAX9814 pp. 1, 7, 11&#x2013;12. See queue/301_600/evidence/508 for 21-0137X p. 3 package.pdf, 90-0062D footprint.pdf, LCSC C41714 photo.jpg and Adafruit 1713 source_photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_amplifier_microphone_automatic_gain_control_tdfn_14_maxim_integrated_max9814etd_t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `amplifier` |
| 4 | `microphone_automatic_gain_control` |
| 5 | `tdfn_14` |
| 14 | `maxim_integrated` |
| 15 | `max9814etd_t` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_amplifier_microphone_automatic_gain_control_tdfn_14_maxim_integrated_max9814etd_t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_amplifier_microphone_automatic_gain_control_tdfn_14_maxim_integrated_max9814etd_t.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **A4 engineering sheet** | <img src="data/drawings/a4_300.png" alt="A4 engineering sheet" width="160"> | [SVG](data/drawings/a4.svg) · [PDF](data/drawings/a4.pdf) · [PNG](data/drawings/a4.png) · [Preview](data/drawings/a4_300.png) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Package envelope dimensions** | <img src="data/drawings/dimensions_300.png" alt="Package envelope dimensions" width="160"> | [SVG](data/drawings/dimensions.svg) · [PNG](data/drawings/dimensions.png) · [Preview](data/drawings/dimensions_300.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **PCB pad numbers** | <img src="data/drawings/pad_map_300.png" alt="PCB pad numbers" width="160"> | [SVG](data/drawings/pad_map.svg) · [PNG](data/drawings/pad_map.png) · [Preview](data/drawings/pad_map_300.png) |
| **KiCad footprint coordinates in mm** | — | [CSV](data/drawings/pads.csv) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Front PCB placement** | <img src="data/drawings/placement_300.png" alt="Front PCB placement" width="160"> | [SVG](data/drawings/placement.svg) · [PNG](data/drawings/placement.png) · [Preview](data/drawings/placement_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_amplifier_microphone_automatic_gain_control_tdfn_14_maxim_integrated_max9814etd_t)



[Browse this category](../../navigation/electronic/ic/amplifier/microphone_automatic_gain_control/tdfn_14/maxim_integrated/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).