# ZTE MG2639_V3 GSM GPRS and GPS receiver module, 60 castellations

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/cellular/gsm_gprs_gps/zte/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1Z4ZFB`** or the three words **crawl chief vault**.






## Drawing and model handoff

- **assembly** — Pad-fed layout only. For RF sockets see p. 19 scenario 2. Disconnect 2/16, keep ground 2 mm away and drill beneath. Requires separate PCB review. Check underside clearance, bake, 0.18 mm stencil, power peaks and open-drain PWRKEY_N.
- **board evidence** — MG2639 Cellular Shield U3 GPS-12331 V3 matches 60 lands, 3.8 V VBAT, V_GPS, 2.8 V UARTs, SIM, GPIO2/1, USB and audio. 2 and 16 open. Source uses full paste. Hold substitution pending socket clearances.
- **dimensions** — 25 x 30 &#x00B1;0.10, height 3, R0.40 recesses. Pitch 1.50 and terminal width 1.10.
- **land pattern** — Figs. 7-2 and 7-3 centres, SparkFun 2.60 x 1.10 host copper, section 6.1.4 heel cut 0.30, sides 0.10 each and toe extension 0.50. Interior copper keepout for underside contacts. 2 mm service margin.
- **marking** — Fig. 7-1 MG2639_V3 only. Omit logos, PID, QR, IMEI, serial and regulatory markings.
- **model reference** — Figs. 7-1 to 7-4. Approximate sockets, plating, shield and label. Omit bottom test circuitry.
- **orientation** — Pin 1 at X +8 on upper edge. GSM upper right and GPS upper left. Read text bottom to top.
- **package reference** — 60 castellations. RF feed via pads 2 and 16, scenario 1 only.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | ZTE |
| OOMP ID | `electronic_module_cellular_gsm_gprs_gps_zte_mg2639_v3` |
| Type | Module |
| Package / style | cellular |
| Outline | 25.0 &#x00D7; 30.0 mm |
| Documented pins | 60 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | 50 ohm |
| Logic | 2.8 V UART, 1.8 V LCD |
| Radio | GSM 850/900/1800/1900 MHz, GPRS class 10 |
| Supply | 3.4 to 4.2 V VBAT and V_GPS, 3.8 V typical |
| Temperature | -35 to +75 C operating |





## Engineering drawings


[![ZTE MG2639_V3 GSM GPRS and GPS receiver module, 60 castellations A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 3.0 mm |
| Length | 25.0 mm |
| Pitch | 1.5 mm |
| Width | 30.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MG2639_V3` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | RF_ANT | bidirectional |
| 3 | GND | power_in |
| 4 | RING | output |
| 5 | GND | power_in |
| 6 | VBAT | power_in |
| 7 | RSSI_LED | output |
| 8 | URTS1 | output |
| 9 | UCTS1 | input |
| 10 | DCD1 | output |
| 11 | SIM_RST | output |
| 12 | SIM_CLK | output |
| 13 | SIM_DATA | bidirectional |
| 14 | VSIM | power_out |
| 15 | GND | power_in |
| 16 | GPS_ANT | input |
| 17 | GND | power_in |
| 18 | V_GPS | power_in |
| 19 | GPS_URXD | input |
| 20 | GPS_UTXD | output |
| 21 | VRTC | power_in |
| 22 | GPS_FIXED_LED | output |
| 23 | BATSNS | input |
| 24 | ISENSE | input |
| 25 | VCHG | power_in |
| 26 | CHR_LDO | output |
| 27 | GATDRV | output |
| 28 | ADCIN | input |
| 29 | URXD1/SPIMOSI | input |
| 30 | UTXD1/SPIMISO | output |
| 31 | SYSRST_N | input |
| 32 | EAR_L | output |
| 33 | RECP | output |
| 34 | RECN | output |
| 35 | MIC_P1 | input |
| 36 | MIC_P0 | input |
| 37 | MIC_N0 | input |
| 38 | PWRKEY_N | input |
| 39 | DTR1 | input |
| 40 | DSR1 | output |
| 41 | VDDIO | power_out |
| 42 | GND | power_in |
| 43 | URXD2 | input |
| 44 | UTXD2 | output |
| 45 | USB_DM | bidirectional |
| 46 | USB_DP | bidirectional |
| 47 | LSDA0/GPIO38 | output |
| 48 | LSCE0B0/GPIO40 | output |
| 49 | LSRSTB/GPIO46 | output |
| 50 | LSCK0/GPIO37 | output |
| 51 | LSDI0/GPIO39 | input |
| 52 | LSA0DA0/GPIO36 | output |
| 53 | SDA28/SPICS | bidirectional |
| 54 | SCL28/SPISCK | output |
| 55 | PWM/EARDET | output |
| 56 | PCMRST | output |
| 57 | PCMOUT | output |
| 58 | PCMCLK | output |
| 59 | PCMSYNC | output |
| 60 | PCMIN | input |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/retired---mg2639-cellular-shield-hookup-guide/all)



ZTE MG2639_V3 hardware design manual V1.2 PDF pp. 10&#x2013;11, 15&#x2013;19, 39&#x2013;40 and 44&#x2013;47 via SparkFun. Weight inconsistent between pp. 10 and 44.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_cellular_gsm_gprs_gps_zte_mg2639_v3)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `cellular` |
| 4 | `gsm_gprs_gps` |
| 14 | `zte` |
| 15 | `mg2639_v3` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_cellular_gsm_gprs_gps_zte_mg2639_v3.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_cellular_gsm_gprs_gps_zte_mg2639_v3.kicad_mod) |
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
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_cellular_gsm_gprs_gps_zte_mg2639_v3)



[Browse this category](../../navigation/electronic/module/cellular/gsm_gprs_gps/zte/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).