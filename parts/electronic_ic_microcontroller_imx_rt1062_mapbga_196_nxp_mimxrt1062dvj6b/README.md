# NXP i.MX RT1062 MIMXRT1062DVJ6B Cortex-M7, 600 MHz, 10 mm MAPBGA-196

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/imx_rt1062/mapbga_196/nxp/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8D973Z`** or the three words **stool salmon square**.






## Drawing and model handoff

- **assembly** — Review the actual boot controller and firmware, memory, sequencing, USB supplies and ball escape. Do not treat a bare MCU as a programmed module.
- **board evidence** — Rank 93, both SparkFun MicroMod Teensy IC-14904 designs. All 196 positions match. Of 130 named signals per design, E6 NVCC_EMP means NVCC_EMC, N14 VDD_ADC means VDDA_ADC_3P3, K6 is TEST_MODE and K9 NGND_KEL0. The latter two are called VSS and grounded on both. Verify Kelvin routing. TEST_MODE may be grounded.
- **dimensions** — 10 mm square, 1.43 mm maximum height, ball diameter 0.25&#x2013;0.35 mm on 14 &#x00D7; 14 grid at 0.65 pitch.
- **land pattern** — Guide-derived 0.234 mm circular copper on 0.65 mm centres at &#x00B1;4.225 mm extremes. Confirm NSMD clearance and paste with fabricator and NXP before release.
- **marking** — Exact front photo https://rs.jlcpcb.com/smt-static/inner/image/component/8822113016020467712-C3216699-white.jpg reads MIMXRT1062 over DVJ6B. Omit manufacturer graphic, mask and trace. Centre both lines for display. Fig. 53 shows A1 only.
- **model reference** — Fig. 53 maximum package envelope and nominal balls with 0.20 mm seating height. Substrate thickness, edge fillets and dot illustrative.
- **orientation** — A1 dot upper left in top view. Ball map rows ABCDEFGHJKLMNP. Use DCDC_IN_Q per table 83 for K4 despite double underscore in table 84.
- **package reference** — DVJ 10 mm variant only. B revision is a catalogue choice. Confirm production revision on each module.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | NXP |
| OOMP ID | `electronic_ic_microcontroller_imx_rt1062_mapbga_196_nxp_mimxrt1062dvj6b` |
| Type | IC |
| Package / style | mapbga 196 |
| Outline | 10.0 &#x00D7; 10.0 mm |
| Documented pins | 196 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Dcdc input | 3.0 to 3.6 V |
| Junction temperature | 0 to 95 &#x00B0;C |
| Power | Multiple supply domains. Follow NXP section 4 for voltage and sequencing on each rail. |
| Processor | Arm Cortex-M7 up to 600 MHz, 1 MB on-chip RAM, external boot storage |





## Engineering drawings


[![NXP i.MX RT1062 MIMXRT1062DVJ6B Cortex-M7, 600 MHz, 10 mm MAPBGA-196 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Ball Diameter | 0.3 mm |
| Height | 1.43 mm |
| Lead Pitch | 0.65 mm |
| Length | 10.0 mm |
| Width | 10.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MIMXRT1062DVJ6B` |
| JLCPCB | [`C3216699`](https://jlcpcb.com/partdetail/C3216699) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A1 | VSS | power_in |
| A10 | GPIO_B0_11 | bidirectional |
| A11 | GPIO_B1_00 | bidirectional |
| A12 | GPIO_B1_08 | bidirectional |
| A13 | GPIO_B1_09 | bidirectional |
| A14 | VSS | power_in |
| A2 | GPIO_EMC_27 | bidirectional |
| A3 | GPIO_EMC_20 | bidirectional |
| A4 | GPIO_EMC_17 | bidirectional |
| A5 | GPIO_EMC_16 | bidirectional |
| A6 | GPIO_EMC_13 | bidirectional |
| A7 | GPIO_EMC_40 | bidirectional |
| A8 | GPIO_B0_06 | bidirectional |
| A9 | GPIO_B0_07 | bidirectional |
| B1 | GPIO_EMC_15 | bidirectional |
| B10 | VSS | power_in |
| B11 | GPIO_B1_01 | bidirectional |
| B12 | GPIO_B1_07 | bidirectional |
| B13 | GPIO_B1_10 | bidirectional |
| B14 | GPIO_B1_15 | bidirectional |
| B2 | GPIO_EMC_18 | bidirectional |
| B3 | GPIO_EMC_26 | bidirectional |
| B4 | GPIO_EMC_19 | bidirectional |
| B5 | VSS | power_in |
| B6 | GPIO_EMC_14 | bidirectional |
| B7 | GPIO_EMC_39 | bidirectional |
| B8 | GPIO_B0_05 | bidirectional |
| B9 | GPIO_B0_08 | bidirectional |
| C1 | GPIO_EMC_21 | bidirectional |
| C10 | GPIO_B0_12 | bidirectional |
| C11 | GPIO_B1_02 | bidirectional |
| C12 | GPIO_B1_06 | bidirectional |
| C13 | GPIO_B1_11 | bidirectional |
| C14 | GPIO_B1_14 | bidirectional |
| C2 | GPIO_EMC_09 | bidirectional |
| C3 | GPIO_EMC_36 | bidirectional |
| C4 | GPIO_EMC_33 | bidirectional |
| C5 | GPIO_EMC_31 | bidirectional |
| C6 | GPIO_EMC_30 | bidirectional |
| C7 | GPIO_EMC_41 | bidirectional |
| C8 | GPIO_B0_04 | bidirectional |
| C9 | GPIO_B0_09 | bidirectional |
| D1 | GPIO_EMC_28 | bidirectional |
| D10 | GPIO_B0_13 | bidirectional |
| D11 | GPIO_B1_03 | bidirectional |
| D12 | GPIO_B1_05 | bidirectional |
| D13 | GPIO_B1_12 | bidirectional |
| D14 | GPIO_B1_13 | bidirectional |
| D2 | GPIO_EMC_25 | bidirectional |
| D3 | GPIO_EMC_24 | bidirectional |
| D4 | GPIO_EMC_34 | bidirectional |
| D5 | GPIO_EMC_32 | bidirectional |
| D6 | GPIO_EMC_38 | bidirectional |
| D7 | GPIO_B0_00 | bidirectional |
| D8 | GPIO_B0_03 | bidirectional |
| D9 | GPIO_B0_10 | bidirectional |
| E1 | GPIO_EMC_29 | bidirectional |
| E10 | GPIO_B0_14 | bidirectional |
| E11 | GPIO_B0_15 | bidirectional |
| E12 | GPIO_B1_04 | bidirectional |
| E13 | VSS | power_in |
| E14 | GPIO_AD_B0_06 | bidirectional |
| E2 | VSS | power_in |
| E3 | GPIO_EMC_00 | bidirectional |
| E4 | GPIO_EMC_37 | bidirectional |
| E5 | GPIO_EMC_35 | bidirectional |
| E6 | NVCC_EMC | power_in |
| E7 | GPIO_B0_01 | bidirectional |
| E8 | GPIO_B0_02 | bidirectional |
| E9 | NVCC_GPIO | power_in |
| F1 | GPIO_EMC_22 | bidirectional |
| F10 | NVCC_GPIO | power_in |
| F11 | GPIO_AD_B0_04 | bidirectional |
| F12 | GPIO_AD_B0_07 | bidirectional |
| F13 | GPIO_AD_B0_08 | bidirectional |
| F14 | GPIO_AD_B0_09 | bidirectional |
| F2 | GPIO_EMC_04 | bidirectional |
| F3 | GPIO_EMC_01 | bidirectional |
| F4 | GPIO_EMC_02 | bidirectional |
| F5 | NVCC_EMC | power_in |
| F6 | VDD_SOC_IN | power_in |
| F7 | VDD_SOC_IN | power_in |
| F8 | VDD_SOC_IN | power_in |
| F9 | VDD_SOC_IN | power_in |
| G1 | GPIO_EMC_10 | bidirectional |
| G10 | GPIO_AD_B0_11 | bidirectional |
| G11 | GPIO_AD_B0_03 | bidirectional |
| G12 | GPIO_AD_B1_14 | bidirectional |
| G13 | GPIO_AD_B0_10 | bidirectional |
| G14 | GPIO_AD_B0_05 | bidirectional |
| G2 | GPIO_EMC_23 | bidirectional |
| G3 | GPIO_EMC_11 | bidirectional |
| G4 | GPIO_EMC_03 | bidirectional |
| G5 | GPIO_EMC_05 | bidirectional |
| G6 | VDD_SOC_IN | power_in |
| G7 | VSS | power_in |
| G8 | VSS | power_in |
| G9 | VDD_SOC_IN | power_in |
| H1 | GPIO_EMC_12 | bidirectional |
| H10 | GPIO_AD_B0_01 | bidirectional |
| H11 | GPIO_AD_B1_13 | bidirectional |
| H12 | GPIO_AD_B1_12 | bidirectional |
| H13 | GPIO_AD_B1_08 | bidirectional |
| H14 | GPIO_AD_B0_14 | bidirectional |
| H2 | GPIO_SD_B0_04 | bidirectional |
| H3 | GPIO_EMC_08 | bidirectional |
| H4 | GPIO_EMC_07 | bidirectional |
| H5 | GPIO_EMC_06 | bidirectional |
| H6 | VDD_SOC_IN | power_in |
| H7 | VSS | power_in |
| H8 | VSS | power_in |
| H9 | VDD_SOC_IN | power_in |
| J1 | GPIO_SD_B0_02 | bidirectional |
| J10 | NVCC_GPIO | power_in |
| J11 | GPIO_AD_B1_00 | bidirectional |
| J12 | GPIO_AD_B1_06 | bidirectional |
| J13 | GPIO_AD_B1_11 | bidirectional |
| J14 | GPIO_AD_B1_15 | bidirectional |
| J2 | GPIO_SD_B0_05 | bidirectional |
| J3 | GPIO_SD_B0_01 | bidirectional |
| J4 | GPIO_SD_B0_00 | bidirectional |
| J5 | DCDC_SENSE | input |
| J6 | NVCC_SD0 | power_in |
| J7 | VSS | power_in |
| J8 | VSS | power_in |
| J9 | VDD_SOC_IN | power_in |
| K1 | GPIO_SD_B0_03 | bidirectional |
| K10 | GPIO_AD_B1_07 | bidirectional |
| K11 | GPIO_AD_B1_01 | bidirectional |
| K12 | GPIO_AD_B1_05 | bidirectional |
| K13 | VSS | power_in |
| K14 | GPIO_AD_B0_12 | bidirectional |
| K2 | VSS | power_in |
| K3 | DCDC_PSWITCH | input |
| K4 | DCDC_IN_Q | power_in |
| K5 | NVCC_SD1 | power_in |
| K6 | TEST_MODE | input |
| K7 | PMIC_ON_REQ | output |
| K8 | VDD_USB_CAP | passive |
| K9 | NGND_KEL0 | passive |
| L1 | DCDC_IN | power_in |
| L10 | GPIO_AD_B0_15 | bidirectional |
| L11 | GPIO_AD_B1_02 | bidirectional |
| L12 | GPIO_AD_B1_04 | bidirectional |
| L13 | GPIO_AD_B1_10 | bidirectional |
| L14 | GPIO_AD_B0_13 | bidirectional |
| L2 | DCDC_IN | power_in |
| L3 | GPIO_SD_B1_06 | bidirectional |
| L4 | GPIO_SD_B1_07 | bidirectional |
| L5 | GPIO_SD_B1_00 | bidirectional |
| L6 | WAKEUP | passive |
| L7 | PMIC_STBY_REQ | output |
| L8 | USB_OTG1_DP | bidirectional |
| L9 | VSS | power_in |
| M1 | DCDC_LP | passive |
| M10 | VDD_SNVS_CAP | passive |
| M11 | GPIO_AD_B0_02 | bidirectional |
| M12 | GPIO_AD_B1_03 | bidirectional |
| M13 | GPIO_AD_B1_09 | bidirectional |
| M14 | GPIO_AD_B0_00 | bidirectional |
| M2 | DCDC_LP | passive |
| M3 | GPIO_SD_B1_02 | bidirectional |
| M4 | GPIO_SD_B1_03 | bidirectional |
| M5 | GPIO_SD_B1_01 | bidirectional |
| M6 | ONOFF | input |
| M7 | POR_B | input |
| M8 | USB_OTG1_DN | bidirectional |
| M9 | VDD_SNVS_IN | power_in |
| N1 | DCDC_GND | power_in |
| N10 | GPANAIO | passive |
| N11 | XTALO | output |
| N12 | USB_OTG1_CHD_B | output |
| N13 | CCM_CLK1_P | input |
| N14 | VDDA_ADC_3P3 | power_in |
| N2 | DCDC_GND | power_in |
| N3 | GPIO_SD_B1_05 | bidirectional |
| N4 | GPIO_SD_B1_09 | bidirectional |
| N5 | VSS | power_in |
| N6 | USB_OTG1_VBUS | power_in |
| N7 | USB_OTG2_DN | bidirectional |
| N8 | VSS | power_in |
| N9 | RTC_XTALI | input |
| P1 | VSS | power_in |
| P10 | NVCC_PLL | power_in |
| P11 | XTALI | input |
| P12 | VDD_HIGH_IN | power_in |
| P13 | CCM_CLK1_N | input |
| P14 | VSS | power_in |
| P2 | GPIO_SD_B1_04 | bidirectional |
| P3 | GPIO_SD_B1_08 | bidirectional |
| P4 | GPIO_SD_B1_10 | bidirectional |
| P5 | GPIO_SD_B1_11 | bidirectional |
| P6 | USB_OTG2_VBUS | power_in |
| P7 | USB_OTG2_DP | bidirectional |
| P8 | VDD_HIGH_CAP | passive |
| P9 | RTC_XTALO | output |




## Datasheet

[View the datasheet](data/datasheet.pdf)



NXP IMXRT1060CEC Rev. 4 April 2024. DVJ6B p. 7, dimensions fig. 53 p. 91, table 83 pp. 92&#x2013;99, table 84 pp. 100&#x2013;101. Exclude the RT1060X 225-ball sheets.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_imx_rt1062_mapbga_196_nxp_mimxrt1062dvj6b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `imx_rt1062` |
| 5 | `mapbga_196` |
| 14 | `nxp` |
| 15 | `mimxrt1062dvj6b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_imx_rt1062_mapbga_196_nxp_mimxrt1062dvj6b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_imx_rt1062_mapbga_196_nxp_mimxrt1062dvj6b.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_imx_rt1062_mapbga_196_nxp_mimxrt1062dvj6b)



[Browse this category](../../navigation/electronic/ic/microcontroller/imx_rt1062/mapbga_196/nxp/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).