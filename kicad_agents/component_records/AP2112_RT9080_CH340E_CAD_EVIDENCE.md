# AP2112K, RT9080 and CH340E CAD review

These legacy records name manufacturers and devices in their taxonomy, but their source manufacturer lists and manufacturer part numbers are empty. Confirm purchasing identity before releasing assets. Each record remains guarded with project fallback disabled; the example pad patterns below are not themselves proof of incompatibility with standard KiCad lands. Default official silkscreen is accepted.

## Diodes AP2112K-3.3

[Diodes AP2112 data sheet DS39724 Rev. 2-2](../../parts_source/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3/datasheet.pdf), pages 2 and 12, gives the SOT25 ordering example AP2112K-3.3TRG1 and pins 1 VIN, 2 GND, 3 EN, 4 NC, 5 VOUT. The installed `Regulator_Linear:AP2112K-3.3` symbol has those numbers and functions, with appropriate power, input and no-connect types. Page 14 gives a 2.90–3.10 mm maximum body length range and an example 0.80 × 0.55 mm land, 0.95 mm pitch, and 2.40 mm row-centre spacing. The installed `Package_TO_SOT_SMD:SOT-23-5` has 1.325 × 0.60 mm lands, 0.95 mm pitch and 2.275 mm row spacing. Confirm the actual orderable and demonstrate lead coverage, manufacturing clearances and courtyard using the maximum body and lead tolerances before approving the combination.

## Richtek RT9080-33

[Richtek RT9080 data sheet DS9080-09](../../parts_source/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33/datasheet.pdf), pages 1 and 4, distinguishes the fixed RT9080 from RT9080N with a sense pin and identifies package suffix J5 as TSOT-23-5. In this package pins are 1 VIN, 2 GND, 3 EN, 4 NC for the non-N fixed variant or SNS for N, and 5 VOUT. Page 19 suggests 1.00 × 0.70 mm lands on 0.95 mm pitch with 2.60 mm row-centre spacing. The installed SOT-23-5 master has 1.325 × 0.60 mm lands and 2.275 mm row spacing. Confirm exact device and package, select and inspect a suitable five-pin symbol, and demonstrate land coverage and courtyard against page 17 tolerances.

## WCH CH340E

**Resolved for the CH340E MSOP-10 library on 26 December 2026.** The [current WCH CH340DS1 v3.4](../../parts_source/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e/CH340DS1_v3_4.pdf), page 1, shows the E variant with 1 UD+, 2 UD−, 3 GND, 4 RTS#, 5 CTS#, 6 TNOW, 7 VCC, 8 TXD, 9 RXD and 10 V3. Use that diagram in preference to the [earlier translation](../../parts_source/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e/datasheet.pdf). The ESSOP-10 column in the page 2 table is for another package. Page 3 explains the two supplies. The schematic uses passive V3 for ERC. At 3.3 V connect V3 directly to VCC. At 5 V connect V3 only to a 100 nF bypass capacitor to GND. Bypass VCC with 100 nF in both modes.

The [WCH package guide 2E](../../parts_source/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e/wch_package_guide.pdf), page 25, gives a 3 × 3 mm body, 4.9 mm overall lead span and 0.5 mm pitch. KiCad MSOP-10 has ten 1.50 × 0.35 mm pads, 4.20 mm between row centres, 0.40 mm nominal toe extension and 0.15 mm between lands. The guide supplies nominal dimensions only. Confirm the purchased variant, tolerances and mask web with the assembler.
