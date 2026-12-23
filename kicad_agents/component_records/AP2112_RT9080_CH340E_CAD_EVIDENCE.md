# AP2112K, RT9080 and CH340E CAD review

These legacy records name manufacturers and devices in their taxonomy, but their source manufacturer lists and manufacturer part numbers are empty. Confirm purchasing identity before releasing assets. Each record remains guarded with project fallback disabled; the example pad patterns below are not themselves proof of incompatibility with standard KiCad lands. Default official silkscreen is accepted.

## Diodes AP2112K-3.3

[Diodes AP2112 data sheet DS39724 Rev. 2-2](../../parts_source/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3/datasheet.pdf), pages 2 and 12, gives the SOT25 ordering example AP2112K-3.3TRG1 and pins 1 VIN, 2 GND, 3 EN, 4 NC, 5 VOUT. The installed `Regulator_Linear:AP2112K-3.3` symbol has those numbers and functions, with appropriate power, input and no-connect types. Page 14 gives a 2.90–3.10 mm maximum body length range and an example 0.80 × 0.55 mm land, 0.95 mm pitch, and 2.40 mm row-centre spacing. The installed `Package_TO_SOT_SMD:SOT-23-5` has 1.325 × 0.60 mm lands, 0.95 mm pitch and 2.275 mm row spacing. Confirm the actual orderable and demonstrate lead coverage, manufacturing clearances and courtyard using the maximum body and lead tolerances before approving the combination.

## Richtek RT9080-33

[Richtek RT9080 data sheet DS9080-09](../../parts_source/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33/datasheet.pdf), pages 1 and 4, distinguishes the fixed RT9080 from RT9080N with a sense pin and identifies package suffix J5 as TSOT-23-5. In this package pins are 1 VIN, 2 GND, 3 EN, 4 NC for the non-N fixed variant or SNS for N, and 5 VOUT. Page 19 suggests 1.00 × 0.70 mm lands on 0.95 mm pitch with 2.60 mm row-centre spacing. The installed SOT-23-5 master has 1.325 × 0.60 mm lands and 2.275 mm row spacing. Confirm exact device and package, select and inspect a suitable five-pin symbol, and demonstrate land coverage and courtyard against page 17 tolerances.

## WCH CH340E

The [WCH CH340 data sheet](../../parts_source/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e/datasheet.pdf), pages 2–3, identifies CH340E as MSOP-10 and gives the top-view pinout: 1 UD+, 2 UD−, 3 GND, 4 RTS#, 5 CTS#, 6 TNOW, 7 VCC, 8 TXD, 9 RXD and 10 V3. The installed `Interface_USB:CH340E` has matching pin names and numbers. Its V3 is typed `power_out`, while the data sheet describes connection to an external 3.3 V supply in 3.3 V operation and decoupling in 5 V operation. Review the electrical type and usage in both modes before release.

The [WCH CH package guide version 2E](../../parts_source/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e/wch_package_guide.pdf), page 25, depicts 3.0 × 3.0 mm body, 4.9 mm overall lead span, 0.5 mm pitch and pin-one orientation, but does not provide tolerances or a recommended land pattern. The installed `Package_SO:MSOP-10_3x3mm_P0.5mm` master has ten 1.50 × 0.35 mm lands on 0.5 mm pitch. Confirm the purchased identity, obtain formal maximum and minimum package dimensions and establish manufacturing compatibility and courtyard clearance before approving the footprint.
