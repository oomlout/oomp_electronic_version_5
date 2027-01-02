# NXP MIMXRT1011DAE5A i.MX RT1011 500 MHz Arm Cortex-M7, LQFP-80

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_arm_cortex_m7/lqfp_80/nxp/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6CEI9C`** or the three words **penalty squeeze future**.






## Drawing and model handoff

- **assembly** — Check clock, boot straps, reset timing, rail sequencing, DCDC inductor and cap-only pins. Power ADC rail even when unused per p.17. Confirm silicon revision, flash image and thermal margins at 500 MHz.
- **board evidence** — AirLift and microSD Metro M7 IC2. Guides specify RT1011 500 MHz. Both 80-pad arrays 1.4732 &#x00D7; 0.2794 on 13.462 rows with rounded pitch. Both 17/18/25/39/42 and NVCC_GPIO at 3.3 V, 32/33 USB D&#x2212;/D+, 64&#x2013;69 external flash. Correct legacy VDD_SNCS_CAP at 26 to VDD_SNVS_CAP. GPIO_AD_14 selects ESP or SD.
- **dimensions** — 12 &#x00D7; 12 body, 14 &#x00D7; 14 span. Body 1.35&#x2013;1.45 plus 0.05&#x2013;0.15 standoff. 1.60 maximum. 20 leads per side at 0.50 pitch.
- **land pattern** — KiCad default LQFP lands 1.475 &#x00D7; 0.25 on 13.375 row span. Neither board has a centre land.
- **marking** — LCSC C1575810 top photo. Read MIMXRT1011DAE5A with small corner index below left. Rotate clockwise to put that corner upper left. Omit logo, mask, date, site and lot lines.
- **model reference** — KiCad LQFP-80_12x12mm_P0.5mm at native 14 &#x00D7; 14 &#x00D7; 1.50. Generic body and lead forming. Check index on physical lot.
- **orientation** — Pin 1 GPIO_11 upper left in Fig. 36. Counterclockwise top view. Pin 20 DCDC_GND, 40 NVCC_PLL, 60 GPIO_AD_00 and 80 GPIO_12.
- **package reference** — LQFP-80 SOT315-2, outline 98ASS23174V rev F, pp.58&#x2013;63. No EP.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | NXP Semiconductors |
| OOMP ID | `electronic_ic_microcontroller_32_bit_arm_cortex_m7_lqfp_80_nxp_mimxrt1011dae5a` |
| Type | IC |
| Package / style | lqfp 80 |
| Outline | 14.0 &#x00D7; 14.0 mm |
| Documented pins | 80 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Boot rom kb | 64 |
| Cpu | Arm Cortex-M7 |
| Flash | External FlexSPI |
| Junction temperature | 0 to 95 &#x00B0;C |
| Maximum frequency mhz | 500 |
| On chip ram kb | 128 |
| Supply | DCDC_IN and VDD_HIGH_IN 3.0&#x2013;3.6 V. VDD_SOC_IN 1.25&#x2013;1.30 V in overdrive. See Table 9 for rail and lifetime restrictions. |
| Usb vbus v | 4.40&#x2013;5.5 |





## Engineering drawings


[![NXP MIMXRT1011DAE5A i.MX RT1011 500 MHz Arm Cortex-M7, LQFP-80 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 1.4 mm |
| Body Length | 12.0 mm |
| Body Width | 12.0 mm |
| Height | 1.5 mm |
| Length | 14.0 mm |
| Max Height | 1.6 mm |
| Pitch | 0.5 mm |
| Width | 14.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MIMXRT1011DAE5A` |
| JLCPCB | [`C1575810`](https://jlcpcb.com/partdetail/C1575810) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GPIO_11 | bidirectional |
| 2 | GPIO_10 | bidirectional |
| 3 | GPIO_09 | bidirectional |
| 4 | GPIO_08 | bidirectional |
| 5 | GPIO_07 | bidirectional |
| 6 | GPIO_06 | bidirectional |
| 7 | NVCC_GPIO | power_in |
| 8 | GPIO_05 | bidirectional |
| 9 | GPIO_04 | bidirectional |
| 10 | GPIO_03 | bidirectional |
| 11 | GPIO_02 | bidirectional |
| 12 | GPIO_01 | bidirectional |
| 13 | GPIO_00 | bidirectional |
| 14 | VDD_SOC_IN/DCDC_SENSE | power_in |
| 15 | DCDC_PSWITCH | input |
| 16 | VSS | power_in |
| 17 | DCDC_IN_Q | power_in |
| 18 | DCDC_IN | power_in |
| 19 | DCDC_LP | passive |
| 20 | DCDC_GND | power_in |
| 21 | ONOFF | input |
| 22 | POR_B | input |
| 23 | TEST_MODE | input |
| 24 | PMIC_ON_REQ | output |
| 25 | VDD_SNVS_IN | power_in |
| 26 | VDD_SNVS_CAP | passive |
| 27 | RTC_XTALI | input |
| 28 | RTC_XTALO | output |
| 29 | USB_OTG1_VBUS | power_in |
| 30 | VSS | power_in |
| 31 | VDD_USB_CAP | passive |
| 32 | USB_OTG1_DN | bidirectional |
| 33 | USB_OTG1_DP | bidirectional |
| 34 | NGND_KEL0 | power_in |
| 35 | VDD_HIGH_CAP | passive |
| 36 | USB_OTG1_CHD_B | passive |
| 37 | XTALI | input |
| 38 | XTALO | output |
| 39 | VDD_HIGH_IN | power_in |
| 40 | NVCC_PLL | passive |
| 41 | VSSA_ADC_3P3/ADC_VREFL | power_in |
| 42 | VDDA_ADC_3P3/ADC_VREFH | power_in |
| 43 | GPIO_AD_14 | bidirectional |
| 44 | GPIO_AD_13 | bidirectional |
| 45 | GPIO_AD_12 | bidirectional |
| 46 | GPIO_AD_11 | bidirectional |
| 47 | GPIO_AD_10 | bidirectional |
| 48 | GPIO_AD_09 | bidirectional |
| 49 | GPIO_AD_08 | bidirectional |
| 50 | NVCC_GPIO | power_in |
| 51 | GPIO_AD_07 | bidirectional |
| 52 | GPIO_AD_06 | bidirectional |
| 53 | VDD_SOC_IN | power_in |
| 54 | VSS | power_in |
| 55 | GPIO_AD_05 | bidirectional |
| 56 | GPIO_AD_04 | bidirectional |
| 57 | GPIO_AD_03 | bidirectional |
| 58 | GPIO_AD_02 | bidirectional |
| 59 | GPIO_AD_01 | bidirectional |
| 60 | GPIO_AD_00 | bidirectional |
| 61 | GPIO_SD_13 | bidirectional |
| 62 | GPIO_SD_12 | bidirectional |
| 63 | NVCC_GPIO | power_in |
| 64 | GPIO_SD_11 | bidirectional |
| 65 | GPIO_SD_10 | bidirectional |
| 66 | GPIO_SD_09 | bidirectional |
| 67 | GPIO_SD_08 | bidirectional |
| 68 | GPIO_SD_07 | bidirectional |
| 69 | GPIO_SD_06 | bidirectional |
| 70 | GPIO_SD_05 | bidirectional |
| 71 | NVCC_GPIO | power_in |
| 72 | GPIO_SD_04 | bidirectional |
| 73 | GPIO_SD_03 | bidirectional |
| 74 | GPIO_SD_02 | bidirectional |
| 75 | GPIO_SD_01 | bidirectional |
| 76 | GPIO_SD_00 | bidirectional |
| 77 | VDD_SOC_IN | power_in |
| 78 | VSS | power_in |
| 79 | GPIO_13 | bidirectional |
| 80 | GPIO_12 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf)



NXP IMXRT1010CEC Rev. 0, 09/2019. Order Table 1, operating Table 9, Fig. 35 outline, Tables 51&#x2013;52 and Fig. 36 pinout. C1575810 image and Adafruit board guide excerpts under queue/601_1100/evidence/702/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_32_bit_arm_cortex_m7_lqfp_80_nxp_mimxrt1011dae5a)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `32_bit_arm_cortex_m7` |
| 5 | `lqfp_80` |
| 14 | `nxp` |
| 15 | `mimxrt1011dae5a` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_32_bit_arm_cortex_m7_lqfp_80_nxp_mimxrt1011dae5a.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_32_bit_arm_cortex_m7_lqfp_80_nxp_mimxrt1011dae5a.kicad_mod) |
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
| **Lqfp-80 12x12mm p0.5mm** | — | [STEP](data/kicad_models/Package_QFP.3dshapes/LQFP-80_12x12mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_32_bit_arm_cortex_m7_lqfp_80_nxp_mimxrt1011dae5a)



[Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_arm_cortex_m7/lqfp_80/nxp/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).