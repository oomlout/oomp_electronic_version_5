# Make All repair: CAD evidence in progress

## onsemi 74VHC04MTCX

The [onsemi 74VHC04/D datasheet](https://www.onsemi.com/download/data-sheet/pdf/74vhc04-d.pdf) was downloaded through the repository's Chrome workflow to `parts_source/electronic_ic_logic_hex_inverter_tssop_14_onsemi_74vhc04mtcx/datasheet.pdf`, SHA-256 `2b3027e30506118ec8fdd740b70b5deb5d529d5b75e97d57a72b1a1952f08fbe`. Page 1 explicitly states pin and function compatibility with 74HC04 and shows the connection diagram: inverter input/output pairs 1/2, 3/4, 5/6, 13/12, 11/10 and 9/8, with GND 7 and VCC 14. Page 4 identifies this exact order number as TSSOP-14 case 948G; its mechanical drawing gives a 4.4 x 5 mm body and 0.65 mm pitch. The installed KiCad `74xx:74HC04` symbol and `Package_SO:TSSOP-14_4.4x5mm_P0.65mm` machine-solder footprint match; manufacturer-specific datasheet and description override the generic symbol properties. `kicad_agents/tests/test_terra_onsemi_vhc04.py` independently checks each gate's input and inverted output, supplies, footprint pad orientation and pitch. No hand-solder variant is selected. Final generated-preview inspection is recorded in the run ledger.

## Other onsemi TSSOP-14 parts

Each exact device's manufacturer PDF is in its `parts_source/<id>/datasheet.pdf` with Chrome provenance in adjacent `datasheet_source.yaml`. The TSSOP case is 948G, 4.4 x 5 mm, 0.65 mm pitch. The exact ordering codes are identified in the listed ordering pages. The `test_terra_onsemi_vhc04.py` fixture checks every input, output, active-low enable and power pin in the generated symbols. The machine footprint is `Package_SO:TSSOP-14_4.4x5mm_P0.65mm`; no hand-solder variant is selected.

| Device and manufacturer document | SHA-256 | Drawing and ordering pages | Symbol and pin groups |
| --- | --- | --- | --- |
| [74LCX14MTCX](https://www.onsemi.com/download/data-sheet/pdf/74lcx14-d.pdf) | `fa0d9822389ac955418f1acefea6dc699773d67217a3ee836c1d2361412085be` | 2, 7 | `74xx:74HC14`: six Schmitt inverters, input/output 1/2, 3/4, 5/6, 9/8, 11/10, 13/12; GND 7, VCC 14 |
| [74VHC14MTCX](https://www.onsemi.com/download/data-sheet/pdf/74vhc14-d.pdf) | `ed63147323ef6447c129541f1080e6898683362ed524a5dc8ea5a37a6d7c0a07` | 1, 4 | `74xx:74HC14`, same six input/output pairs and supply pins |
| [74VHC32MTCX](https://www.onsemi.com/download/data-sheet/pdf/74vhc32-d.pdf) | `8928f1d0ef8a50f04fe398708ba542001ee691c482c4f68c208adb575d1c6b06` | 1, 4 | `74xx:74LS32`: OR input/input/output 1/2/3, 4/5/6, 9/10/8, 12/13/11; GND 7, VCC 14 |
| [74VHC125MTCX](https://www.onsemi.com/download/data-sheet/pdf/74vhc125-d.pdf) | `1e256ecefb3e89f01d3cf088d6413a84a98abb61ec13c56202a767e8b7485219` | 1, 4 | `74xx:74LS125`: active-low enable/input/output 1/2/3, 4/5/6, 10/9/8, 13/12/11; GND 7, VCC 14 |

## Toshiba DF5A5.6LFU

The [manufacturer datasheet](https://www.toshiba.semicon-storage.com/info/docget.jsp?did=22260&prodname=df5a5.6lfu), downloaded with the repository's browser workflow, is stored at `parts_source/electronic_diode_tvs_sot_353_toshiba_df5a5_6lfu/datasheet.pdf`. Its SHA-256 is `71d9fb429cac4b9e1b786e016dd181952b5b21ab12941eb9f0a740a2380805a9`. Page 1 shows a 1.25 mm by 2.0 mm body, 2.1 mm overall width and 0.65 mm pitch; page 2 shows four diodes with a common anode. The top-view pin assignments are:

| Pin | Function | Candidate footprint pad |
| --- | --- | --- |
| 1 | Cathode 1 | 1 |
| 2 | Common anode | 2 |
| 3 | Cathode 2 | 3 |
| 4 | Cathode 3 | 4 |
| 5 | Cathode 4 | 5 |

The installed KiCad `Power_Protection:PESD3V3L4UG` symbol has this same pin assignment and common-anode topology. `Package_TO_SOT_SMD:SOT-353_SC-70-5` has 0.65 mm pitch and the same top-view pin positions. The selected symbol now has Toshiba-specific Datasheet and Description properties; its pin mapping, metadata and cache invalidation were verified by `kicad_agents/tests/test_terra_toshiba_candidate.py`. The targeted build exited successfully (`tmp/terra_repair_20261215/toshiba_verified.console.log`), and the generated contact sheet was visually inspected. The machine-solder footprint is selected; no hand-solder variant was established.

## Nexperia 74HC4066BQ

The local [Nexperia family datasheet](https://assets.nexperia.com/documents/data-sheet/74HC_HCT4066.pdf) is `parts_source/electronic_ic_logic_quad_bilateral_analog_switch_soic_14_nexperia_74hc4066d_653/datasheet.pdf`, SHA-256 `3fca0cb9e46e306fcbcc878c288214406752d63f9a62b5d5f745d771f92d37b0`. Page 1 identifies 74HC4066BQ as SOT762-1, 2.5 × 3 × 0.85 mm; page 3, figure 6 and table 2 identify all pins. Channels are 1Y/1Z/1E = 1/2/13, 2Y/2Z/2E = 4/3/5, 3Y/3Z/3E = 8/9/6 and 4Y/4Z/4E = 11/10/12; GND = 7, VCC = 14. The datasheet states that the exposed land need not be soldered; if soldered, its land should float or connect to VCC.

The installed `Package_DFN_QFN:DHVQFN-14-1EP_2.5x3mm_P0.5mm_EP1x1.5mm` footprint has 14 peripheral contacts and a central copper land numbered 15. The selected `Analog_Switch:CD4066BE` symbol has matching channels and supply pins; its TI-specific datasheet and description are overridden. An opt-in variant adds passive pin 15 named `EP_float_or_VCC` for the optional solder land. Figure 21 on page 18 gives the SOT762-1 outline, a 3.0 by 2.5 mm nominal body, 0.5 mm pitch, nominal 1.5 by 1.0 mm exposed land and the positions of the 14 terminals.

The outdated unmatched-parts geometry was removed so the verified IC-family definition survives population. `test_terra_nexperia_4066.py` checks full population order, channel assignments, footprint pad positions, exposed-land semantics and cache invalidation. The targeted build succeeded (`tmp/terra_repair_20261215/nexperia_4066_geometry_verified.console.log`); the KiCad contact sheet and corrected component pin diagram were visually inspected. Previous diagrams and source are preserved in `tmp/terra_repair_20261215/nexperia_4066_previous_diagrams` and `nexperia_4066_previous_source.yaml`. No hand-solder footprint is asserted.

## Analog Devices AD8694ARUZ-REEL

The exact ordering row appears on page 14 of Analog Devices [AD8691/AD8692/AD8694 Rev. F](https://www.analog.com/media/en/technical-documentation/data-sheets/ad8691_8692_8694.pdf). Browser-acquired `parts_source/electronic_ic_amplifier_operational_amplifier_quad_rail_to_rail_tssop_14_analog_devices_ad8694aruz_reel/datasheet.pdf` has SHA-256 `89ab77a95e3d90e522dce23983a96feb7efbb4a2d25d1e06c7fe86e4c88f0c54`. Figure 4 on page 1 specifies amplifier A output / minus / plus = 1 / 2 / 3, B plus / minus / output = 5 / 6 / 7, C output / minus / plus = 8 / 9 / 10, D plus / minus / output = 12 / 13 / 14, and V+ / V- = 4 / 11. Figure 36 on page 13 specifies RU-14: 4.4 × 5 mm nominal body, 0.65 mm pitch, 6.4 mm overall lead span. Installed `Amplifier_Operational:LM324` has the same quad-amplifier pin assignment; its manufacturer-specific description and datasheet properties are overridden. `Package_SO:TSSOP-14_4.4x5mm_P0.65mm` is the machine-solder footprint; no separate hand-solder footprint is claimed. Independent pin and pad checks are in `test_terra_ad8694.py`.

## Maxim MAX31856, TSSOP-14

The browser-acquired [Maxim MAX31856 Rev. 0 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/max31856.pdf) is `parts_source/electronic_ic_converter_thermocouple_to_digital_converter_tssop_14_maxim_max31856/datasheet.pdf`, SHA-256 `385702a94433d75e89ad4f04ab197fd73ab166a21fbd453fcedd9a9821acc662`. Page 10 identifies 1 AGND, 2 BIAS, 3 T−, 4 T+, 5 AVDD, 6 DNC, 7 DRDY, 8 DVDD, 9 CS, 10 SCK, 11 SDO, 12 SDI, 13 FAULT and 14 DGND. Pages 10, 11 and 27 explicitly identify BIAS as a voltage source/output; it floats when conversion is idle. Page 29 identifies MAX31856MUD+ and MAX31856MUD+T as the 14-TSSOP variants (package code U14+2, outline 21-0066). The catalogue ID does not distinguish tape/reel, so no suffix is asserted. Installed `Sensor_Temperature:MAX31856` has the matching pin numbers and package, but labels BIAS as an input; the generated symbol corrects pin 2 to output and records that override in its manifest. `Package_SO:TSSOP-14_4.4x5mm_P0.65mm` is the machine footprint. `test_terra_max31856.py` checks every pin, pad orientation, override validation and cache invalidation. No separate hand-solder footprint is selected.

The referenced [Maxim 21-0066 Rev. P package outline](https://www.analog.com/media/en/package-pcb-resources/package/pkg_pdf/tssop/21-0066.pdf) was separately downloaded through Chrome to `tmp/terra_repair_20261215/package_evidence/max31856_package_outline/datasheet.pdf` (SHA-256 `9b85e70f23718f7db35c878254a3ec2a8e9730bef41f47aff90e2343e3440d0c`). Its U14+2 row gives 4.9–5.1 mm body length, 4.3–4.5 mm body width and 0.65 mm pitch; the pin-one orientation and pad order match the chosen footprint. The image `tmp/terra_repair_20261215/max31856_outline.png` was visually inspected.

## Follow-up drawing checks, 16 December 2026

The following mappings are exercised by `kicad_agents/tests/test_terra_followup.py`. Local evidence names below are relative to `tmp/terra_repair_20261215/`. The drawing checks establish a CAD mapping. No physical assembly was tested.

### OPSCO SK6805-EC15

The [manufacturer](https://www.opscoled.com/) document SK6805-EC15-001 Rev A/1 is preserved in `config/zcode_part_details/electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15/datsheet.pdf` (repository intake spelling), SHA-256 `7862e1b38734e98826262766ff7b654292008c626bc265c91798eabcd447df0f`. Pages 4 and 5 (`sk-04.png`, `sk-05.png`) distinguish the mirrored underside from the top view and show the recommended land pattern. On the board viewed from above, pad 1 DIN is lower left, 2 VDD lower right, 3 DOUT upper right by the notch and 4 GND (VSS) upper left. The KiCad LED:SK6805 master numbers 1, 2, 3, 4 map to 3, 4, 1, 2 respectively. The EC15 variant replaces the larger PLCC geometry with a 1.5 mm square outline and 0.55 mm square pads at ±0.475 mm on each axis, leaving 0.40 mm gaps. The PLCC model is excluded.

### LED Color APA102-2020

[Shenzhen LED Color Super LED](https://cdn-learn.adafruit.com/assets/assets/000/084/593/original/APA102-2020_SMD_LED.pdf?1574117728), page 2 (`apa2.png`), SHA-256 `d5ae0e04e28a481e77753f6f6d27ce4acd5d768f049b46767c0c0edd339d53cd`. The drawing labels functions. Numbers here belong to KiCad LED:APA102-2020 and LED_SMD:LED-APA102-2020. Rotating the KiCad footprint 180° places these signals in the lens view of the drawing.

| Row | Left | Right |
| --- | --- | --- |
| Top | 4 SDI | 3 SDO |
| Middle | 5 CKI | 2 CKO |
| Bottom | 6 GND | 1 VCC (VDD) |

The two central extensions share pads 6 and 1. There are six nets. The intake report records no available STEP model, so the contact sheet omits the board-only export. The reviewed studio and mat views are separate.

### Nexperia PESD3V3L4UG

[Nexperia archive copy of NXP PESDxL4UF/G/W Rev 04](https://www.datasheetarchive.com/datasheet/PESD3V3L4UG%2FDG%2FB2X%2C115/Nexperia?term=pesd3v3l4ug&version=1), SHA-256 `7002947288396457a6840c13c98de7ad6de89977a09c3debe525ea907fe1435b`, is retained as `parts_source/electronic_diode_esd_array_sot_353_nexperia_pesd3v3l4ug/datasheet.pdf`. Printed page 2 table 3 gives the UG row, page 3 table 4 specifies SOT353 (SC-88A), and page 11 figure 11 shows 0.65 mm pitch, 1.8–2.2 × 1.15–1.35 mm body and 2.0–2.2 mm lead span. See `pesd3.png`, `pesd4.png` and `pesd12.png`. With the top view rotated 90° clockwise, pins 1 K1, 2 common anode, 3 K2 run down the left. Pins 4 K3 and 5 K4 are lower and upper right. These match all four units of Power_Protection:PESD3V3L4UG and the numbered pads of Package_TO_SOT_SMD:SOT-353_SC-70-5. The copper dimensions follow the standard KiCad footprint. Figure 14 gives a separate reflow recommendation.

### TE Connectivity 1776275-2

[Tyco Electronics catalogue 1308389, revised 6-07](https://www.datasheetarchive.com/datasheet/1776275-2/Tyco-Electronics?term=1776275-2&version=3), printed page 96, PDF page 94 (`tyco94.png`, `archive/sf-00059863.pdf`), SHA-256 `45168aaaea622d96d1f91f52cf803dbf19a6cdc4baf8beb670683335f3da6793`. The two-position ordering row gives A = 7.00 mm. The drawing gives 3.50 mm pitch, a 7 × 7 × 8.3 mm side-entry body, 0.50 mm interlock, 3.40 mm from rear face to pin row, 0.90 mm diameter leads projecting 4.20 mm.

The TE variant uses the horizontal 4Ucon master with TE-specific outline, no foreign model, ports facing +Y, 0.50 mm courtyard clearance including the interlock and identical machine and hand layouts. Both contacts are passive. The library assigns 1 left and 2 right when facing the wire openings. A 1.20 mm finished hole gives 0.30 mm diametral clearance and a 2.40 mm copper pad. The numbering and hole clearance are engineering choices. Confirm drill tolerances with the board fabricator.


### Cixi KEFA KF235-5.0-2P

[KEFA product page](https://www.cnkefa.com/products/7138.html) and [KEFA KF235-5.0 Rev A drawing](https://web-static.partgenie.ai/component/docs/6e35226b184eacfec580d39c958743e3_2303170930_Cixi-Kefa-Elec-KF235-5-0-8P_C475178.pdf), page 1, dated 21.10.13. [Local drawing](../../parts_source/electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_kf235_5_0_2p/datasheet.pdf), SHA-256 `769fac2ce078443bf2bb8df4336b8c01d429732aa80b3196406dce926bdfcad2`. The distributor filename refers to an 8-position listing. The drawing specifies P = 01–XX. For P = 2 the length is 5P + 1.50 = 11.50 mm, the depth 12.70 mm and the height including actuators 15.60 mm REF. The [KF235-3.81](https://irrorwxhqiillo5p.ldycdn.com/KF235-3.81-aidqjBpqKirRllSrqoqklpqk.pdf) drawing has the wrong pitch and was excluded.

Each spring contact has two 0.40 × 0.80 mm leads extending 3.30 ± 0.30 mm. The PCB view specifies 5.00 ± 0.03 mm spacing in both directions and Ø1.20 mm holes (+0.10/−0.00). With the origin at the centre of the four holes, wire openings towards +Y and the board viewed from above, the right wall is 3.00 mm beyond the right column and the rear wall 3.05 mm behind the rear row. The resulting nominal outline spans (−6.00, −5.55) to (+5.50, +7.15) mm. Allow 0.50 mm extra around it for the courtyard.

The original Soldered [ACS712](https://github.com/SolderedElectronics/Current-sensor-30A-ACS712-breakout-hardware-design), [AD8495](https://github.com/SolderedElectronics/Thermocouple-sensor-AD8495-breakout-hardware-design) and [INA219](https://github.com/SolderedElectronics/Voltage---current-sensor-INA219-breakout-hardware-design) boards use the same e-radionica.com TERMINAL_KF235-5.0-2P footprint. The read-only audit in `kf_board_check.json` records board hashes and coordinates. Each has four 1.20 mm holes with 2 mm pads, contact 1 at (+2.5, ±2.5) and contact 2 at (−2.5, ±2.5) mm in local footprint coordinates. KEFA leaves poles unnumbered, so this is a project convention. Both variants use those copper dimensions and numbering. Only the header and text fields come from the Phoenix template. No Phoenix geometry or KF232 model is used.

The former project outlines measure 10.20 × 12.62 mm. Check neighbouring clearances against the larger housing when updating boards. Fit has not been physically tested. The local audit includes `kf5_drawing/drawing.png`, `cnkefa/exact0.txt` and `kf_board_check.json`.
