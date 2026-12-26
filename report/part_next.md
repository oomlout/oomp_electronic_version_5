# Original priorities for the 75-part catalogue pass

This is the starting snapshot. See [what changed](part_progress.md) and [the updated priorities](part_priorities.md) for the current results.

26 December 2026 · [All 75 parts by group](part_next.csv) · [Individual usage ranking](part_priorities.md) · [Full inventory](part_inventory.csv)

**Start with Samsung CL and FOJAN FRC.** Together these 28 parts account for 536 of 712 placements (75%) across 184 of 240 affected projects. If all 28 entries passed the checklist, 160 projects would have no remaining gaps on this list. The other 24 reached by these two groups would still need work.

## First twelve tasks

Groups are ordered by distinct projects, then placements, then the highest individual usage rank. New projects count only projects absent from earlier groups. Each variant still needs its own evidence.

| Order | Part or family | Parts | Projects | New projects | Placements | First step |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | [Samsung CL capacitors](../parts/electronic_capacitor_0805_100_nano_farad/) | 6 | 159 | 159 | 442 | Check all six order codes against current sheets. Five need links and the 4.7 µF 0402 also needs a PDF and citation. |
| 2 | [FOJAN FRC resistors](../parts/electronic_resistor_1206_33_ohm/) | 22 | 42 | 25 | 94 | Find the FRC series sheet. Check resistance, package power and tolerance per code, including the J variant. |
| 3 | [0603 ferrite bead, 600 Ω / 500 mA](../parts/electronic_ferrite_bead_0603_600_ohm_500_milliamp/) | 1 | 21 | 15 | 31 | Review the 31 board matches before picking a part. Split conflicting impedance and current requirements. |
| 4 | [LIS3DHTR](../parts/electronic_sensor_accelerometer_lga_16_st_lis3dhtr/) | 1 | 13 | 10 | 14 | Archive the ST datasheet and confirm that its order table includes LIS3DHTR. |
| 5 | [JST SH connectors](../parts/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_2_pin_jst_sm02b_srss_tb/) | 3 | 11 | 11 | 11 | Verify the three exact supplier listings. Check C145954 for the two-pin part and distinguish vertical from right-angle. |
| 6 | [1206 resettable fuse](../parts/electronic_fuse_1206_resettable/) | 1 | 9 | 4 | 9 | Separate 250 mA and 500 mA requirements. Check hold current, trip current and voltage per board. |
| 7 | [BAT54W, SOD-323](../parts/electronic_diode_schottky_sod_323_bat54w/) | 1 | 6 | 1 | 13 | Recheck all mappings. Seven board values say BAT60A and six say PMEG4005EJ. |
| 8 | [DT1042-04SO](../parts/electronic_diode_tvs_array_sot_26_diodes_incorporated_dt1042_04so/) | 1 | 6 | 1 | 7 | Verify the seven DT1042-04SO matches against the exact package, protection ratings and pinout. |
| 9 | [Fenghua capacitors](../parts/electronic_capacitor_0603_16_pico_farad/) | 3 | 4 | 1 | 10 | Find sheets for 16 pF and 300 pF. Verify 8 pF separately because the existing table lists 8.2 pF. |
| 10 | [TAJA226K010RNJ](../parts/electronic_capacitor_3216_avx_a_tantalum_22_micro_farad_10_volt/) | 1 | 3 | 1 | 9 | Confirm the TAJ series A case, capacitance, voltage and tolerance for TAJA226K010RNJ. |
| 11 | [2×3 through-hole header](../parts/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin/) | 1 | 3 | 1 | 3 | Confirm the 2×3 ICSP header orientation and source a matching order code and drawing. |
| 12 | [ADXL343](../parts/electronic_sensor_accelerometer_lga_14_analog_devices_adxl343/) | 1 | 3 | 3 | 3 | Verify the ADXL343 package, archive the Analog Devices PDF and find the exact supplier listing. |

## Six Samsung parts in usage order

| Part | Preferred order code | LCSC | Projects | Placements | Score |
| --- | --- | --- | ---: | ---: | ---: |
| [100 nF 0805 capacitor](../parts/electronic_capacitor_0805_100_nano_farad/) | CL21B104KCFNNNE | C28233 | 73 | 172 | 94 |
| [10 µF 0603 capacitor](../parts/electronic_capacitor_0603_10_micro_farad/) | CL10A106KP8NNNC | C19702 | 56 | 113 | 94 |
| [4.7 µF 0402 capacitor](../parts/electronic_capacitor_0402_4_7_micro_farad/) | CL05A475KP5NRNC | C368809 | 23 | 55 | 77 |
| [2.2 µF 0402 capacitor](../parts/electronic_capacitor_0402_2_2_micro_farad/) | CL05A225MQ5NSNC | C12530 | 19 | 84 | 94 |
| [470 nF 0805 capacitor](../parts/electronic_capacitor_0805_470_nano_farad/) | CL21B474KBFNNNE | C13967 | 5 | 7 | 94 |
| [47 µF 1206 capacitor](../parts/electronic_capacitor_1206_47_micro_farad/) | CL31A476MPHNNNE | C96123 | 2 | 11 | 94 |

## Check these before using the catalogue to buy parts

- **Voltage** — Tiny Reflow Controller C5, C10 and C12 specify 10 µF, 16 V X5R. The [preferred 0603 capacitor](../parts_source/electronic_capacitor_0603_10_micro_farad/working.yaml) is rated at 10 V. Keep the 16 V requirement separate.
- **Identity** — The 0603 ferrite includes 470 Ω and 30 Ω / 1.8 A board values. The fuse includes both 250 mA and 500 mA values. All 13 BAT54W placements name different diodes. Review the matches before assigning supplier codes.
- **Conflicting evidence** — The AiP74HCT245 and ME6211 have mismatched PDFs. The 0.2 Ω and 13.3 Ω resistors previously pointed to values ten times higher. See the [evidence review](part_review.md#corrections-to-investigate-first).

## Scope

This snapshot groups the 75 used, incomplete parts into 44 tasks. The CSV lists each part once and shows the board values behind its usage count. Grouping combines related research even when gaps differ. The individual ranking remains available for work on one part at a time.

The audit covered 3,208 parts. The list excludes 754 queue IDs, 1,023 complete parts outside the queue and 1,356 incomplete entries with no recorded use. The [usage report](part_priorities.md#scope) records the 12 missing project extracts and 43 unassigned intake ranks. Counts reflect accepted board matches, including the conflicts above. They do not establish order-code compatibility or production volumes.
