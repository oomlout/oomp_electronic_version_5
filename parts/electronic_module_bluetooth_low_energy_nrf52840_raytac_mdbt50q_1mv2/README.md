# Raytac MDBT50Q-1MV2 nRF52840 Bluetooth LE module with chip antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/bluetooth_low_energy/nrf52840/raytac/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9VG87Q`** or the three words **wonder grunt stick**.






## Drawing and model handoff

- **assembly** — Review low-frequency-only GPIO and antenna restrictions in pp. 13&#x2013;19. Check regulator mode and firmware before assembly.
- **board evidence** — Rank 38. All seven pin maps agree, VDD and VDDH tied to 3.3 V. Five Adafruit layouts match KiCad centres. Both SparkFun layouts translate all 61 centres by +0.10 mm in Y. Confirm DCCH, USB pair, optional crystal, antenna clearance and fitted suffix. IC-14109 and MDBT50 alone do not prove revision.
- **dimensions** — 15.50 &#x00D7; 10.50 &#x00D7; 2.05 mm nominal. 2.00 mm above the board at shield and 2.05 at antenna. Mixed pitch pad rows.
- **land pattern** — KiCad matches 61 centres. Extend the 12.4 mm wide antenna keepout on every layer from library depth 3.75 to 3.80 mm per p. 9. Check the separate 1.60 &#x00D7; 1.20 mm top layer exclusion. Place antenna at edge clear of metal.
- **marking** — Page 21 and Adafruit 4078 https://cdn-shop.adafruit.com/970x728/4078-02.jpg. Use four invariant text lines from the 833&#x2013;838 shield style. Omit certification graphics and production codes. Later shields add CMIIT and earlier ones may be blank. Do not append the order suffix.
- **model reference** — Recreate p. 7 and KiCad Raytac_MDBT50Q STEP envelope with 61 lands and the blue PCB visible in the supplier photo. Shield bends, antenna terminations and legend alignment illustrative.
- **orientation** — KiCad antenna up, pad 1 left immediately below it. Display rotated counterclockwise, antenna to left and shield text upright.
- **package reference** — 61 lands under a shielded radio module. Chip antenna 1MV2 only. Do not substitute the P1MV2 PCB antenna drawing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Raytac |
| OOMP ID | `electronic_module_bluetooth_low_energy_nrf52840_raytac_mdbt50q_1mv2` |
| Type | Module |
| Package / style | bluetooth low energy |
| Outline | 15.5 &#x00D7; 10.5 mm |
| Documented pins | 61 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Chip | Nordic nRF52840, 1 MB flash and 256 KB RAM, Bluetooth LE and IEEE 802.15.4 |
| Clock | 32 MHz crystal and Reg1 DC/DC inductor onboard. Check external 32.768 kHz clock requirements against firmware. |
| Supply | 1.7&#x2013;5.5 V across supply configurations. Below 3.6 V follow p. 42. Use VDDH high voltage circuit pp. 38&#x2013;41 for 3.6 V and above. Do not apply 5 V directly to VDD. |
| Usb | 5 V VBUS pin 32 for USB regulator, D&#x2212; pin 34, D+ pin 35 |





## Engineering drawings


[![Raytac MDBT50Q-1MV2 nRF52840 Bluetooth LE module with chip antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Adafruit 4078 and SparkFun list the chip antenna MDBT50Q-1MV2.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.05 mm |
| Lead Pitch | 0.8 mm |
| Length | 15.5 mm |
| Shield Height | 2.0 mm |
| Width | 10.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MDBT50Q-1MV2` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | GND | passive |
| 3 | P1.10 | bidirectional |
| 4 | P1.11 | bidirectional |
| 5 | P1.12 | bidirectional |
| 6 | P1.13 | bidirectional |
| 7 | P1.14 | bidirectional |
| 8 | P1.15 | bidirectional |
| 9 | P0.03 | bidirectional |
| 10 | P0.29 | bidirectional |
| 11 | P0.02 | bidirectional |
| 12 | P0.31 | bidirectional |
| 13 | P0.28 | bidirectional |
| 14 | P0.30 | bidirectional |
| 15 | GND | passive |
| 16 | P0.27 | bidirectional |
| 17 | P0.00 | bidirectional |
| 18 | P0.01 | bidirectional |
| 19 | P0.26 | bidirectional |
| 20 | P0.04 | bidirectional |
| 21 | P0.05 | bidirectional |
| 22 | P0.06 | bidirectional |
| 23 | P0.07 | bidirectional |
| 24 | P0.08 | bidirectional |
| 25 | P1.08 | bidirectional |
| 26 | P1.09 | bidirectional |
| 27 | P0.11 | bidirectional |
| 28 | VDD | power_in |
| 29 | P0.12 | bidirectional |
| 30 | VDDH | power_in |
| 31 | DCCH | power_out |
| 32 | VBUS | power_in |
| 33 | GND | passive |
| 34 | D- | bidirectional |
| 35 | D+ | bidirectional |
| 36 | P0.14 | bidirectional |
| 37 | P0.13 | bidirectional |
| 38 | P0.16 | bidirectional |
| 39 | P0.15 | bidirectional |
| 40 | P0.18 | bidirectional |
| 41 | P0.17 | bidirectional |
| 42 | P0.19 | bidirectional |
| 43 | P0.21 | bidirectional |
| 44 | P0.20 | bidirectional |
| 45 | P0.23 | bidirectional |
| 46 | P0.22 | bidirectional |
| 47 | P1.00 | bidirectional |
| 48 | P0.24 | bidirectional |
| 49 | P0.25 | bidirectional |
| 50 | P1.02 | bidirectional |
| 51 | SWDIO | bidirectional |
| 52 | P0.09 | bidirectional |
| 53 | SWDCLK | input |
| 54 | P0.10 | bidirectional |
| 55 | GND | passive |
| 56 | P1.04 | bidirectional |
| 57 | P1.06 | bidirectional |
| 58 | P1.07 | bidirectional |
| 59 | P1.05 | bidirectional |
| 60 | P1.03 | bidirectional |
| 61 | P1.01 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/nordic-nrf52840-ble-module-mdbt50q-1mv2.html)



Raytac MDBT50Q-1MV2 & MDBT50Q-P1MV2 ver. K. Chip antenna p. 7, lands and keepouts pp. 9&#x2013;15, pins pp. 16&#x2013;19, label generations p. 21 and reference circuits pp. 37&#x2013;43.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_bluetooth_low_energy_nrf52840_raytac_mdbt50q_1mv2)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `bluetooth_low_energy` |
| 4 | `nrf52840` |
| 14 | `raytac` |
| 15 | `mdbt50q_1mv2` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_bluetooth_low_energy_nrf52840_raytac_mdbt50q_1mv2.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_bluetooth_low_energy_nrf52840_raytac_mdbt50q_1mv2.kicad_mod) |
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
| **Raytac mdbt50q** | — | [STEP](data/kicad_models/RF_Module.3dshapes/Raytac_MDBT50Q.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_bluetooth_low_energy_nrf52840_raytac_mdbt50q_1mv2)



[Browse this category](../../navigation/electronic/module/bluetooth_low_energy/nrf52840/raytac/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).