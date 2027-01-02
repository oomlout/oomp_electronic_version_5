# Analog Devices MAX6675ISA+T Type K thermocouple converter SOIC-8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/converter/thermocouple_to_digital/soic_8/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8O8OZK`** or the three words **tattoo exotic staff**.






## Drawing and model handoff

- **assembly** — Confirm VSS is positive 3.0&#x2013;5.5 V despite the net name. Bypass with 0.1 &#x00B5;F. Ground T&#x2212; for open detection. Check Type K polarity, keep cold junction away from thermal gradients and leave NC open.
- **board evidence** — Adafruit MAX6675 IC1 SO08. 1 and 2 GND, 3 N$1, 4 VSS (JP2 pin 2 and C2), 5 CSK, 6 CS, 7 DO, 8 open. Board 0.6604 &#x00D7; 2.032 on 6.1468 centres leaves a 4.1148 gap versus 2.95 recommended. Review short heel coverage before assembly.
- **dimensions** — ADI 21-0041 Rev V variation A, 8 leads. 3.80&#x2013;4.00 &#x00D7; 4.80&#x2013;5.00 body, 5.80&#x2013;6.20 span, 1.35&#x2013;1.75 height, 1.27 pitch.
- **land pattern** — ADI 90-0096 for S8+2 uses 1.98 &#x00D7; 0.53 pads on 4.93 centres. KiCad 1.95 &#x00D7; 0.60 on 4.95 centres. Check board heel overlap separately.
- **marking** — C16030 front shows MAX6675 above ISA with pin 1 at lower left. Use both fixed lines. Omit plus sign by index and variable production digits. Approximate line alignment.
- **model reference** — KiCad narrow SOIC-8 STEP at maximum height. Pin index on the GND corner.
- **orientation** — Pin 1 GND at upper left in KiCad and p. 1, lower left in board footprint. T&#x2212; is pin 2, T+ pin 3. Pin 8 NC.
- **package reference** — MAX6675ISA in S8+2 as listed on pp. 1 and 7. Exact +T reel order selected via LCSC. Board value does not establish packing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_converter_thermocouple_to_digital_soic_8_analog_devices_max6675isa_t` |
| Type | IC |
| Package / style | soic 8 |
| Outline | 4.9 &#x00D7; 3.9 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | Read-only SPI compatible, active low chip select. Open thermocouple detection. |
| Resolution | 12 bits at 0.25 &#x00B0;C per count |
| Supply | 3.0&#x2013;5.5 V |
| Temperature | &#x2212;20 to 85 &#x00B0;C ambient. Type K positive range 0 to 1023.75 &#x00B0;C. |





## Engineering drawings


[![Analog Devices MAX6675ISA+T Type K thermocouple converter SOIC-8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.75 mm |
| Lead Pitch | 1.27 mm |
| Length | 4.9 mm |
| Overall Width Across Leads | 6.0 mm |
| Width | 3.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MAX6675ISA+T` |
| JLCPCB | [`C16030`](https://jlcpcb.com/partdetail/C16030) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | T- | input |
| 3 | T+ | input |
| 4 | VCC | power_in |
| 5 | SCK | input |
| 6 | ~{CS} | input |
| 7 | SO | tri_state |
| 8 | NC | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Maxim MAX6675 Rev 3 pp. 1&#x2013;2, 4&#x2013;7 via ADI. LCSC C16030 exact order and photo. ADI package 21-0041 and land 90-0096 saved under queue/301_600/evidence/452/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_converter_thermocouple_to_digital_soic_8_analog_devices_max6675isa_t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `converter` |
| 4 | `thermocouple_to_digital` |
| 5 | `soic_8` |
| 14 | `analog_devices` |
| 15 | `max6675isa_t` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout and scale reference** | <img src="data/display_render/pinout_preview.webp" alt="Pinout and scale reference" width="160"> | [BLEND](data/display_render/pinout.blend) · [PNG](data/display_render/pinout.png) · [Preview](data/display_render/pinout_preview.webp) |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_converter_thermocouple_to_digital_soic_8_analog_devices_max6675isa_t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_converter_thermocouple_to_digital_soic_8_analog_devices_max6675isa_t.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Pinout sources and scene settings** | — | [JSON](data/display_render/pinout_manifest.json) |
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
| **Soic-8 3.9x4.9mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-8_3.9x4.9mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_converter_thermocouple_to_digital_soic_8_analog_devices_max6675isa_t)



[Browse this category](../../navigation/electronic/ic/converter/thermocouple_to_digital/soic_8/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).