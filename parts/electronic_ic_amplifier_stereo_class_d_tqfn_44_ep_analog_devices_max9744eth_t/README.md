# Analog Devices MAX9744ETH+T stereo Class D speaker amplifier TQFN-44 EP

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/amplifier/stereo_class_d/tqfn_44_ep/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9UT35P`** or the three words **wish safe high**.






## Drawing and model handoff

- **assembly** — Keep PVDD separate from logic VDD. Bond 45 to PGND, check thermal vias and single point ground join. Verify supply bypass, four 0.1 &#x00B5;F bootstrap caps, BIAS 2.2 &#x00B5;F and mode straps. Neither speaker terminal goes to ground.
- **board evidence** — Adafruit amplifier U1 TQFN44_7MM. Board lands 1.05 &#x00D7; 0.25 on 6.95 centres and THERMAL 4.70 square grounded. 4/5/29/30 on board VDD are chip PVDD. 6/10/21/28 are 3.3 V. 23 open. Bridge pairs 2&#x2013;3, 41&#x2013;42, 31&#x2013;32 and 36&#x2013;37 share nets within each pair.
- **dimensions** — 21-0144 Rev Y p. 3 T4477+3. Body 7.00 &#x00B1;0.10 square, height 0.70&#x2013;0.80, pitch 0.50, terminals 0.25 &#x00D7; 0.55 nominal. Exposed pad 4.70 &#x00B1;0.15 square.
- **land pattern** — KiCad lands 1.025 &#x00D7; 0.25 on 6.725 centres, pitch 0.50. EP 45 is 4.70 square. Verify thermal relief and paste coverage.
- **marking** — C2690367 front reads MAX9744 above ETH with lower-left plus. Keep two fixed lines. Omit stylized brand, plus and variable codes. Line alignment approximate.
- **model reference** — KiCad TQFN-44 single 4.70 square exposed pad, 7 &#x00D7; 7 &#x00D7; 0.75 STEP. Checked top corner recess and measured bounds.
- **orientation** — Pin 1 BOOTL+ upper left in KiCad with index at &#x2212;2.5, +2.5 in display coordinates. Lower left on board. Pin 23 NC and centre pad 45 to PGND.
- **package reference** — MAX9744ETH+ T4477-3 pp. 1 and 27. LCSC C2690367 lists +T packing. Placement specifies the family.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_amplifier_stereo_class_d_tqfn_44_ep_analog_devices_max9744eth_t` |
| Type | IC |
| Package / style | tqfn 44 ep |
| Outline | 7.0 &#x00D7; 7.0 mm |
| Documented pins | 45 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Control | 64-step analog or I&#x00B2;C volume. MUTE high and SHDN low are active. |
| Output | Stereo bridged Class D. Check load, supply, distortion and thermal conditions for 20 W operation. |
| Supply | PVDD 4.5&#x2013;14 V. VDD 2.7&#x2013;3.6 V in electrical table p. 2, 3&#x2013;3.6 V in block diagram. Board uses 3.3 V. |
| Temperature | &#x2212;40 to 85 &#x00B0;C |





## Engineering drawings


[![Analog Devices MAX9744ETH+T stereo Class D speaker amplifier TQFN-44 EP A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 4.7 mm |
| Exposed Pad Width | 4.7 mm |
| Height | 0.75 mm |
| Lead Pitch | 0.5 mm |
| Length | 7.0 mm |
| Maximum Height | 0.8 mm |
| Width | 7.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MAX9744ETH+T` |
| JLCPCB | [`C2690367`](https://jlcpcb.com/partdetail/C2690367) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | BOOTL+ | passive |
| 2 | OUTL+ | output |
| 3 | OUTL+ | output |
| 4 | PVDD | power_in |
| 5 | PVDD | power_in |
| 6 | VDD | power_in |
| 7 | GND | power_in |
| 8 | SDA/VOL | bidirectional |
| 9 | SCLK/PWM | input |
| 10 | VDD | power_in |
| 11 | GND | power_in |
| 12 | GND | power_in |
| 13 | ADDR1 | input |
| 14 | ADDR2 | input |
| 15 | GND | power_in |
| 16 | INL | input |
| 17 | FBL | passive |
| 18 | FBR | passive |
| 19 | INR | input |
| 20 | BIAS | passive |
| 21 | VDD | power_in |
| 22 | ~{SHDN} | input |
| 23 | NC | no_connect |
| 24 | MUTE | input |
| 25 | SYNC | input |
| 26 | SYNCOUT | output |
| 27 | GND | power_in |
| 28 | VDD | power_in |
| 29 | PVDD | power_in |
| 30 | PVDD | power_in |
| 31 | OUTR+ | output |
| 32 | OUTR+ | output |
| 33 | BOOTR+ | passive |
| 34 | PGND | power_in |
| 35 | PGND | power_in |
| 36 | OUTR- | output |
| 37 | OUTR- | output |
| 38 | BOOTR- | passive |
| 39 | PGND | power_in |
| 40 | BOOTL- | passive |
| 41 | OUTL- | output |
| 42 | OUTL- | output |
| 43 | PGND | power_in |
| 44 | PGND | power_in |
| 45 | EP | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Maxim MAX9744 Rev 1 via ADI pp. 1&#x2013;2, 12&#x2013;13, 23, 26&#x2013;27. ADI 21-0144 Rev Y and LCSC C2690367 order photo in queue/301_600/evidence/579/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_amplifier_stereo_class_d_tqfn_44_ep_analog_devices_max9744eth_t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `amplifier` |
| 4 | `stereo_class_d` |
| 5 | `tqfn_44_ep` |
| 14 | `analog_devices` |
| 15 | `max9744eth_t` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_amplifier_stereo_class_d_tqfn_44_ep_analog_devices_max9744eth_t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_amplifier_stereo_class_d_tqfn_44_ep_analog_devices_max9744eth_t.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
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
| **Tqfn-44-1ep 7x7mm p0.5mm ep4.7x4.7mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/TQFN-44-1EP_7x7mm_P0.5mm_EP4.7x4.7mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_amplifier_stereo_class_d_tqfn_44_ep_analog_devices_max9744eth_t)



[Browse this category](../../navigation/electronic/ic/amplifier/stereo_class_d/tqfn_44_ep/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).