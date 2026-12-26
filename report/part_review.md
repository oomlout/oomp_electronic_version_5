# Review of the 167 most-used incomplete parts

26 December 2026 · [All 167 decisions](part_review.csv) · [Live priorities](part_priorities.md) · [Sorted inventory](part_inventory.csv) · [Research groups](part_batches.csv)

**92 parts reached 100.** The original work list covered 799 projects and 4,375 placements. The completed parts appear in 791 projects and 3,663 placements. A project can still contain other incomplete parts.

| Measure | After the shared review | Now |
| --- | ---: | ---: |
| Catalogue average | 87.3 | 87.9 |
| Complete out of 3,208 | 1,059 | 1,151 |
| Used parts with gaps outside the queue | 167 | 75 |
| Projects with one or more of those gaps | 799 | 240 |
| Placements with gaps | 4,375 | 712 |

130 scores rose, 4 fell after evidence corrections and 33 were unchanged. The audit uses the same point weights. A score of 100 means all applicable checklist items passed. Design approval still requires review of the part, symbol and footprint.

## Pins and polarity

All 23 straight headers rose from 92 to 100 and all 20 LEDs from 87 to 100. They cover 780 distinct projects and 3,062 placements. The [regression tests](../tests/test_reviewed_pins.py) compare both generated records with the KiCad symbol and 86 machine and hand footprints. Header pin 1 uses a rectangular pad. The LED cathode is pad 1 on the left in an unrotated top view. Confirm the physical polarity mark for each purchased LED.

## Next 20 in original usage order

| Rank | Part | Projects | Placements | Before → after | Evidence and remaining work |
| ---: | --- | ---: | ---: | ---: | --- |
| 10 | [4.7 µF 0603 capacitor](../parts/electronic_capacitor_0603_4_7_micro_farad/) | 80 | 116 | 67 → 100 | Samsung CL10A475KA8NQNC, C69335. Recorded 25 V, X5R and ±10%. Confirmed the control code on page 20 and packaging convention on page 4. |
| 11 | [100 nF 0805 capacitor](../parts/electronic_capacitor_0805_100_nano_farad/) | 73 | 172 | 94 → 94 | CL21B104KCFNNNE, C28233. The November 2015 Samsung table omits the 100 V order code. Obtain the exact specification. |
| 16 | [10 µF 0603 capacitor](../parts/electronic_capacitor_0603_10_micro_farad/) | 56 | 113 | 94 → 94 | CL10A106KP8NNNC, C19702. Obtain the exact 10 V X5R specification. The existing Samsung table lacks this code. |
| 23 | [10 nF 0603 capacitor](../parts/electronic_capacitor_0603_10_nano_farad/) | 39 | 57 | 85 → 100 | Fenghua 0603B103K500NT, C57112. Page 10 covers 0603, 10 nF, X7R and 50 V. |
| 24 | [22 µF 0603 capacitor](../parts/electronic_capacitor_0603_22_micro_farad/) | 36 | 72 | 85 → 100 | Samsung CL10A226MQ8NRNC, C59461. Confirmed the 22 µF, 6.3 V control code on page 20. |
| 27 | [27 Ω 0603 resistor](../parts/electronic_resistor_0603_27_ohm/) | 27 | 66 | 76 → 100 | UNI-ROYAL 0603WAF270JT5E, C25190. Verified 27 Ω, 100 mW and ±1% on pages 2 and 4. |
| 28 | [4.7 µF 0402 capacitor](../parts/electronic_capacitor_0402_4_7_micro_farad/) | 23 | 55 | 67 → 77 | Samsung CL05A475KP5NRNC, C368809. Captured 10 V, ±10% and X5R from the preferred listing. Need a matching specification and page citation. |
| 29 | [ferrite bead 0603 600 ohm 500 milliamp](../parts/electronic_ferrite_bead_0603_600_ohm_500_milliamp/) | 21 | 31 | 61 → 61 | Generic 0603 ferrite. Board values include 470 Ω and 30 Ω/1.8 A. Confirm the intended 600 Ω test frequency, 500 mA rating, DC resistance and order code. |
| 31 | [2.2 µF 0402 capacitor](../parts/electronic_capacitor_0402_2_2_micro_farad/) | 19 | 84 | 94 → 94 | Samsung CL05A225MQ5NSNC, C12530. The captured PDF is the shared catalogue. Obtain the 2.2 µF, 6.3 V order-specific sheet. |
| 32 | [10 µF 0402 capacitor](../parts/electronic_capacitor_0402_10_micro_farad/) | 18 | 35 | 94 → 100 | Samsung CL05A106MQ5NUNC, C15525. Replaced a family citation with the exact local specification, page 1. |
| 34 | [ic converter usb to serial converter sop 16 wch ch340c](../parts/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c/) | 14 | 14 | 83 → 100 | WCH CH340C. Added the two supply configurations and all 16 pins from version 3B, pages 3–4 and 7–8. Resolve the KiCad pin 8 discrepancy before routing it. |
| 35 | [sensor accelerometer lga 16 st lis3dhtr](../parts/electronic_sensor_accelerometer_lga_16_st_lis3dhtr/) | 13 | 14 | 73 → 92 | STMicroelectronics LIS3DHTR. Added manufacturer, MPN, ST product page, full-scale ranges and interfaces. Archive the manufacturer PDF and verify the exact orderable. |
| 38 | [0 Ω 0603 resistor](../parts/electronic_resistor_0603_0_ohm/) | 11 | 15 | 94 → 100 | UNI-ROYAL 0603WAF0000T5E, C21189. The actual June 2025 v9 PDF gives <50 mΩ, 1 A rated and 2 A overload on page 5. Corrected the stale 2019 file record. Original download URL unknown. |
| 40 | [27 Ω 0402 resistor](../parts/electronic_resistor_0402_27_ohm/) | 10 | 20 | 67 → 100 | UNI-ROYAL 0402WGF270JTCE, C25100. Verified 27 Ω, 62.5 mW and ±1% on pages 2 and 4. |
| 42 | [68 Ω 0603 resistor](../parts/electronic_resistor_0603_68_ohm/) | 9 | 17 | 76 → 100 | UNI-ROYAL 0603WAF680JT5E, C27592. Verified 68 Ω, 100 mW and ±1% on pages 2 and 4. |
| 43 | [fuse 1206 resettable](../parts/electronic_fuse_1206_resettable/) | 9 | 9 | 61 → 61 | Generic 1206 PPTC. Boards include 250 mA and 500 mA. EasyDuino F1 names C70077. Verify the listing, voltage, hold and trip currents and split variants before assigning it. |
| 45 | [ic microcontroller dual core arm cortex m0 plus qfn 56 7 mm x 7 mm raspberry pi rp2040](../parts/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040/) | 8 | 8 | 93 → 100 | Raspberry Pi RP2040. Cited PDF page 12, figure 3 and table 1 for the QFN-56 pinout and central pad. |
| 48 | [220 nF 0603 capacitor](../parts/electronic_capacitor_0603_220_nano_farad/) | 6 | 29 | 85 → 100 | Samsung CL10B224KA8NNNC, C21120. Page 26 matches the 220 nF X7R control code. |
| 49 | [33 Ω 1206 resistor](../parts/electronic_resistor_1206_33_ohm/) | 6 | 20 | 67 → 77 | FOJAN FRC1206F33R0TS, C2907384. Captured 33 Ω, ±1% and 250 mW from the listing. Obtain the FRC series sheet and confirm the order code. |
| 50 | [diode schottky sod 323 bat54w](../parts/electronic_diode_schottky_sod_323_bat54w/) | 6 | 13 | 64 → 64 | Generic SOD-323 BAT54W. Seven mapped placements say BAT60A and six say PMEG4005EJ. Correct those matches and obtain a genuine BAT54W orderable. BAT54WS has a different suffix. |

## Work beyond the first 63

The next groups covered 71 more IDs. The review matched the UNI-ROYAL and YAGEO order codes to their power, tolerance and resistance tables. The six YAGEO RC0402 variants use an existing published family PDF. The queued owner was left unchanged. Samsung and Fenghua variants needed a matching product row or a matching size, dielectric, voltage and capacitance entry. Supplier-only descriptions support preferred-order ratings and earn no PDF or document citation credit.

The additional pin checks cover the CP2102N QFN28, ESP32-S3-WROOM-1, a generic 0402 Schottky diode and two dual-row connectors. The 12- and 14-position footprints are horizontal sockets with pin 2 left of pin 1. Check mating direction before choosing a header. The [review records](../config/component_reviews.json) retain the part-specific sources and warnings.

## Corrections to investigate first

- The [0.2 Ω](../parts/electronic_resistor_2512_0_2_ohm/) and [13.3 Ω](../parts/electronic_resistor_2512_13_3_ohm/) 2512 listings were for 2 Ω and 133 Ω. Both lost supplier credit. The rejection records prevent repopulation from restoring those choices.
- The [AiP74HCT245](../parts/electronic_ic_logic_octal_bus_transceiver_tssop_20_wuxi_i_core_elec_aip74hct245ta20_tr/) PDF is for LVC245. The [ME6211](../parts/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_89_3_microne_me6211a33pg_n/) PDF is for ME6118 and the KiCad symbol references AP2204. The original PDFs remain available for inspection. Incompatible PDFs and their links receive no credit.
- Correct the ferrite, PPTC and BAT54W project mappings before relying on their apparent reach. The usage report follows the accepted project IDs as recorded. No project records were edited.

## Next research groups

1. Obtain current Samsung CL specifications. The five used link-only variants cover 150 projects and 387 placements. Check C368809 separately for the 0402 4.7 µF variant. Do not publish an unsupported order code from the 2015 catalogue.
2. Obtain the FOJAN FRC series document for 22 used resistors across 42 projects and 94 placements. Verify the code, resistance, power and tolerance for each size. The inventory also holds 97 FRC records with the same initial evidence gaps and no recorded use.
3. Check JST SH purchasing links for SM02B-SRSS-TB, SM03B-SRSS-TB and BM03B-SRSS-TB. These three reach 11 projects and have documents already. Verify right-angle and vertical variants separately.

The offline review searched 680 distinct local PDFs by initial-page text and inspected candidate sheets. Scanned pages and unindexed external documents may contain additional evidence. No live supplier checks were possible. The project checkout supplied 903 extracts, with 12 missing. All 754 mapped queue IDs were excluded from edits and the work list. Another 43 intake ranks have no assigned ID.
