# Part-intake run report

The [progress ledger](terra_intake_progress.md) is the complete, per-rank record of the 134-row [starting snapshot](terra_intake_starting_queue.md). It contains manufacturer URLs and datasheet pages, exact identities, checks, decisions, remaining questions and historical updates. The [live queue](recommended_parts_ranked.md) retains original ranks and excludes the fully verified entries listed below. Audit reference counts describe the historical queue.

## Verified and removed from the queue

12 original ranks: 3, 4, 5, 7, 8, 9, 10, 15, 25, 26, 27, 31. The inventory below links their pages and contact sheets.

## Individually built and visually reviewed; shared publication pending

Ranks 1, 2, 6, 16, 17, 18, 22, 39, 57, 60, 63, 65, 85, 86, 87, 132, 133. These require the deferred shared KiCad package and navigation refresh and their inspection before being counted as complete or removed. Rank 16 was an earlier worked example reopened to correct the soldering constraint.

## Work and intake improvements

- Inspected manufacturer ordering codes, ratings, markings, drawings and KiCad symbols, pads and STEP provenance. Documented exact parts and evidence for many additional queue rows, including incomplete definitions and specific blockers; the ledger contains every row and its current evidence.
- Corrected YAGEO resistor-array terminal mapping and added supported package/marking and drawing paths for sourced devices, including fixed markings and explicitly blank packages.
- Corrected generated diagrams, metadata publication, manufacturer-specific MOSFET and capacitor land patterns, and retirement of inactive footprint previews. The KiCad hand-solder variant is identified separately when it is a generic extended land.
- Added source validation, exact-part checks, deferred shared library and navigation batching, contact-sheet publication and a family-first Astra restart prompt. Exact checks, individual builds, focused regression tests and visual reviews are documented in the ledger and local logs.
- On 10 December, rank 11 reused the existing Worldsemi definition and saved drawing, corrected the reflow lands and gained a measuring-mat view. The pad review passed and the package model remains provisional. The guide now puts saved evidence and the land-pattern comparison before a rebuild. It also standardises the generic LED cathode cue by size and makes an LCSC stock example optional. [Rank 11 notes](terra_intake_progress.md#10-december-2026--rank-11-individual-intake) · [Generic LED guide](../kicad_agents/ASTRA_PART_INTAKE.md#generic-two-terminal-indicator-leds)

## Part inventory

This inventory lists every ledger row with a catalogue identity. A page or sheet is linked only if it exists; existence alone does not establish completion. Rows with unresolved identities and detailed blockers are recorded in the ledger.

| Original rank | Queue description | Catalogue identity and available outputs | Ledger status |
| ---: | --- | --- | --- |
| 1 | MCP73831T-2ACI/OT charger | `electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot` · [Page](../parts/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot/README.md) · [Sheet](../parts/electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 2 | DMG2305UX-7 P-channel MOSFET | `electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmg2305ux_7` · [Page](../parts/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmg2305ux_7/README.md) · [Sheet](../parts/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmg2305ux_7/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 3 | 33 Ω four-element resistor array | `electronic_resistor_array_4_x_0603_convex_33_ohm_8_pin` · [Page](../parts/electronic_resistor_array_4_x_0603_convex_33_ohm_8_pin/README.md) · [Sheet](../parts/electronic_resistor_array_4_x_0603_convex_33_ohm_8_pin/data/intake_contact_sheet.png) | Verified; removed |
| 4 | 220 Ω four-element resistor array | `electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin` · [Page](../parts/electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin/README.md) · [Sheet](../parts/electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin/data/intake_contact_sheet.png) | Verified; removed |
| 5 | 22 Ω four-element resistor array | `electronic_resistor_array_4_x_0603_convex_22_ohm_8_pin` · [Page](../parts/electronic_resistor_array_4_x_0603_convex_22_ohm_8_pin/README.md) · [Sheet](../parts/electronic_resistor_array_4_x_0603_convex_22_ohm_8_pin/data/intake_contact_sheet.png) | Verified; removed |
| 6 | 5.1 kΩ four-element resistor array | `electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin` · [Page](../parts/electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin/README.md) · [Sheet](../parts/electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 7 | 47 kΩ four-element resistor array | `electronic_resistor_array_4_x_0603_convex_47000_ohm_8_pin` · [Page](../parts/electronic_resistor_array_4_x_0603_convex_47000_ohm_8_pin/README.md) · [Sheet](../parts/electronic_resistor_array_4_x_0603_convex_47000_ohm_8_pin/data/intake_contact_sheet.png) | Verified; removed |
| 8 | 20 kΩ four-element resistor array | `electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin` · [Page](../parts/electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin/README.md) · [Sheet](../parts/electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin/data/intake_contact_sheet.png) | Verified; removed |
| 9 | 2.2 kΩ four-element resistor array | `electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin` · [Page](../parts/electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin/README.md) · [Sheet](../parts/electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin/data/intake_contact_sheet.png) | Verified; removed |
| 10 | 100 Ω four-element resistor array | `electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin` · [Page](../parts/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin/README.md) · [Sheet](../parts/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin/data/intake_contact_sheet.png) | Verified; removed |
| 11 | WS2812B3535 addressable RGB LED candidate | `electronic_led_3535_rgb_ws2812b_worldsemi_ws2812b_mini_v6` · [Page](../parts/electronic_led_3535_rgb_ws2812b_worldsemi_ws2812b_mini_v6/README.md) · [Sheet](../parts/electronic_led_3535_rgb_ws2812b_worldsemi_ws2812b_mini_v6/data/intake_contact_sheet.png) | Reflow footprint reviewed. Exact package model and shared outputs pending. |
| 12 | APA102-2020 clocked RGB LED candidate | `electronic_led_2020_rgb_apa102_led_color_apa102_2020` · [Page](../parts/electronic_led_2020_rgb_apa102_led_color_apa102_2020/README.md) | Blocked pending pin mapping and a reviewed model |
| 13 | PRTR5V0U2F dual-line ESD protection | `electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115` · [Page](../parts/electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115/README.md) | Blocked pending evidence |
| 14 | SK6805-EC15 addressable RGB LED | `electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15` · [Page](../parts/electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15/README.md) | Blocked pending a sourced and reviewed 1515 CAD package |
| 15 | 240 Ω 0603 resistor | `electronic_resistor_0603_240_ohm` · [Page](../parts/electronic_resistor_0603_240_ohm/README.md) · [Sheet](../parts/electronic_resistor_0603_240_ohm/data/intake_contact_sheet.png) | Verified; removed |
| 16 | 10 µF 1210 capacitor | `electronic_capacitor_1210_10_micro_farad` · [Page](../parts/electronic_capacitor_1210_10_micro_farad/README.md) · [Sheet](../parts/electronic_capacitor_1210_10_micro_farad/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 17 | NCP1117ST50T3G 5 V regulator | `electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_223_3_onsemi_ncp1117st50t3g` · [Page](../parts/electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_223_3_onsemi_ncp1117st50t3g/README.md) · [Sheet](../parts/electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_223_3_onsemi_ncp1117st50t3g/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 18 | 100 µF 1210 capacitor | `electronic_capacitor_1210_100_micro_farad` · [Page](../parts/electronic_capacitor_1210_100_micro_farad/README.md) · [Sheet](../parts/electronic_capacitor_1210_100_micro_farad/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 20 | 0.47 Ω 0805 current-sense resistor | `electronic_resistor_0805_0_47_ohm` | In progress |
| 21 | 49.9 kΩ 0805 resistor, 1% | `electronic_resistor_0805_49900_ohm` | In progress |
| 22 | 47 nF 0402 capacitor | `electronic_capacitor_0402_47_nano_farad` · [Page](../parts/electronic_capacitor_0402_47_nano_farad/README.md) · [Sheet](../parts/electronic_capacitor_0402_47_nano_farad/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 23 | 1.87 MΩ 0805 resistor | `electronic_resistor_0805_1870000_ohm` | In progress |
| 24 | 340 kΩ 0805 resistor | `electronic_resistor_0805_340000_ohm` | In progress |
| 25 | 240 Ω 0402 resistor | `electronic_resistor_0402_240_ohm` · [Page](../parts/electronic_resistor_0402_240_ohm/README.md) · [Sheet](../parts/electronic_resistor_0402_240_ohm/data/intake_contact_sheet.png) | Verified; removed |
| 26 | 5.62 kΩ 0603 resistor | `electronic_resistor_0603_5620_ohm` · [Page](../parts/electronic_resistor_0603_5620_ohm/README.md) · [Sheet](../parts/electronic_resistor_0603_5620_ohm/data/intake_contact_sheet.png) | Verified; removed |
| 27 | 715 Ω 0603 resistor | `electronic_resistor_0603_715_ohm` · [Page](../parts/electronic_resistor_0603_715_ohm/README.md) · [Sheet](../parts/electronic_resistor_0603_715_ohm/data/intake_contact_sheet.png) | Verified; removed |
| 28 | B3F-1000 6 mm tactile switch | `electronic_switch_tactile_through_hole_omron_b3f_1000` | In progress |
| 29 | 49.9 Ω 1206 resistor, 0.5 W, 1% | `electronic_resistor_1206_49_9_ohm` | In progress |
| 31 | 10 pF 0805 capacitor | `electronic_capacitor_0805_10_pico_farad` · [Page](../parts/electronic_capacitor_0805_10_pico_farad/README.md) · [Sheet](../parts/electronic_capacitor_0805_10_pico_farad/data/intake_contact_sheet.png) | Verified; removed |
| 32 | 30.1 kΩ 0603 resistor | `electronic_resistor_0603_30100_ohm` | In progress |
| 33 | 910 Ω 0603 resistor | `electronic_resistor_0603_910_ohm` | In progress |
| 34 | 0.47 Ω 0603 current-sense resistor | `electronic_resistor_0603_0_47_ohm` | In progress |
| 35 | 12.4 kΩ 0603 resistor | `electronic_resistor_0603_12400_ohm` | In progress |
| 38 | 43 kΩ 0603 resistor | `electronic_resistor_0603_43000_ohm` | In progress |
| 39 | 16 pF 0402 capacitor | `electronic_capacitor_0402_16_pico_farad` · [Page](../parts/electronic_capacitor_0402_16_pico_farad/README.md) · [Sheet](../parts/electronic_capacitor_0402_16_pico_farad/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 40 | 20 Ω 0402 resistor | `electronic_resistor_0402_20_ohm` | In progress |
| 42 | 0.05 Ω 1206 current-sense resistor | `electronic_resistor_1206_0_05_ohm` | In progress |
| 43 | 14 kΩ 0603 resistor | `electronic_resistor_0603_14000_ohm` | In progress |
| 45 | ESP32-S2-WROVER module | `electronic_module_wifi_espressif_esp32_s2_wrover` | In progress |
| 47 | 13 kΩ 0402 resistor | `electronic_resistor_0402_13000_ohm` | In progress |
| 48 | 41.2 kΩ 0402 resistor | `electronic_resistor_0402_41200_ohm` | In progress |
| 49 | 732 kΩ 0402 resistor | `electronic_resistor_0402_732000_ohm` | In progress |
| 50 | 93.1 kΩ 0402 resistor | `electronic_resistor_0402_93100_ohm` | In progress |
| 52 | 93.1 kΩ 0603 resistor | `electronic_resistor_0603_93100_ohm` | In progress |
| 53 | 3 Ω 0805 resistor | `electronic_resistor_0805_3_ohm` | In progress |
| 54 | 43 kΩ 0805 resistor, 1% | `electronic_resistor_0805_43000_ohm` | In progress |
| 55 | 22 MΩ 0603 resistor | `electronic_resistor_0603_22000000_ohm` | In progress |
| 57 | 110 pF 0603 capacitor | `electronic_capacitor_0603_110_pico_farad` · [Page](../parts/electronic_capacitor_0603_110_pico_farad/README.md) · [Sheet](../parts/electronic_capacitor_0603_110_pico_farad/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 59 | 24 Ω 0805 resistor | `electronic_resistor_0805_24_ohm` | In progress |
| 60 | 33 pF 0805 capacitor | `electronic_capacitor_0805_33_pico_farad` · [Page](../parts/electronic_capacitor_0805_33_pico_farad/README.md) · [Sheet](../parts/electronic_capacitor_0805_33_pico_farad/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 62 | 105 kΩ 0805 resistor | `electronic_resistor_0805_105000_ohm` | In progress |
| 63 | 11 pF 0402 capacitor | `electronic_capacitor_0402_11_pico_farad` · [Page](../parts/electronic_capacitor_0402_11_pico_farad/README.md) · [Sheet](../parts/electronic_capacitor_0402_11_pico_farad/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 65 | 15 pF 0805 capacitor | `electronic_capacitor_0805_15_pico_farad` · [Page](../parts/electronic_capacitor_0805_15_pico_farad/README.md) · [Sheet](../parts/electronic_capacitor_0805_15_pico_farad/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 66 | 10.2 kΩ 0402 resistor | `electronic_resistor_0402_10200_ohm` | In progress |
| 67 | 499 kΩ 0402 resistor | `electronic_resistor_0402_499000_ohm` | In progress |
| 68 | 49.9 kΩ 0402 resistor | `electronic_resistor_0402_49900_ohm` | In progress |
| 69 | 28 kΩ 0603 resistor | `electronic_resistor_0603_28000_ohm` | In progress |
| 71 | 8.2 Ω 0603 resistor | `electronic_resistor_0603_8_2_ohm` | In progress |
| 75 | ADS7128IRTER, WQFN16 | `electronic_ic_converter_analog_to_digital_converter_wqfn_16_texas_instruments_ads7128irter` | In progress |
| 79 | MBR120VLSFT1G | `electronic_diode_schottky_sod_123fl_onsemi_mbr120vlsft1g` | In progress |
| 85 | 470 nF 0402 capacitor | `electronic_capacitor_0402_470_nano_farad` · [Page](../parts/electronic_capacitor_0402_470_nano_farad/README.md) · [Sheet](../parts/electronic_capacitor_0402_470_nano_farad/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 86 | 390 nF 0603 capacitor | `electronic_capacitor_0603_390_nano_farad` · [Page](../parts/electronic_capacitor_0603_390_nano_farad/README.md) · [Sheet](../parts/electronic_capacitor_0603_390_nano_farad/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 87 | 680 nF 0603 capacitor | `electronic_capacitor_0603_680_nano_farad` · [Page](../parts/electronic_capacitor_0603_680_nano_farad/README.md) · [Sheet](../parts/electronic_capacitor_0603_680_nano_farad/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 88 | 14 kΩ 0402 resistor | `electronic_resistor_0402_14000_ohm` | In progress |
| 89 | 2 MΩ 0402 resistor | `electronic_resistor_0402_2000000_ohm` | In progress |
| 90 | 374 Ω 0402 resistor | `electronic_resistor_0402_374_ohm` | In progress |
| 91 | 453 kΩ 0402 resistor | `electronic_resistor_0402_453000_ohm` | In progress |
| 93 | 62 kΩ 0402 resistor | `electronic_resistor_0402_62000_ohm` | In progress |
| 94 | 715 Ω 0402 resistor | `electronic_resistor_0402_715_ohm` | In progress |
| 95 | 866 Ω 0402 resistor | `electronic_resistor_0402_866_ohm` | In progress |
| 97 | 124 kΩ 0603 resistor | `electronic_resistor_0603_124000_ohm` | In progress |
| 98 | 1.4 MΩ 0603 resistor | `electronic_resistor_0603_1400000_ohm` | In progress |
| 99 | 16.2 kΩ 0603 resistor | `electronic_resistor_0603_16200_ohm` | In progress |
| 100 | 169 kΩ 0603 resistor | `electronic_resistor_0603_169000_ohm` | In progress |
| 102 | 2.49 kΩ 0603 resistor | `electronic_resistor_0603_2490_ohm` | In progress |
| 103 | 2.55 kΩ 0603 resistor | `electronic_resistor_0603_2550_ohm` | In progress |
| 104 | 360 kΩ 0603 resistor | `electronic_resistor_0603_360000_ohm` | In progress |
| 105 | 365 kΩ 0603 resistor | `electronic_resistor_0603_365000_ohm` | In progress |
| 107 | 453 kΩ 0603 resistor | `electronic_resistor_0603_453000_ohm` | In progress |
| 108 | 487 kΩ 0603 resistor | `electronic_resistor_0603_487000_ohm` | In progress |
| 109 | 4.3 Ω 0603 resistor | `electronic_resistor_0603_4_3_ohm` | In progress |
| 110 | 59 kΩ 0603 resistor | `electronic_resistor_0603_59000_ohm` | In progress |
| 111 | 590 Ω 0603 resistor | `electronic_resistor_0603_590_ohm` | In progress |
| 114 | 68.1 kΩ 0603 resistor | `electronic_resistor_0603_68100_ohm` | In progress |
| 115 | 732 kΩ 0603 resistor | `electronic_resistor_0603_732000_ohm` | In progress |
| 116 | 787 Ω 0603 resistor | `electronic_resistor_0603_787_ohm` | In progress |
| 117 | 806 kΩ 0603 resistor | `electronic_resistor_0603_806000_ohm` | In progress |
| 120 | 0.22 Ω 0805 current-sense resistor | `electronic_resistor_0805_0_22_ohm` | In progress |
| 123 | 0.12 Ω 1206 current-sense resistor | `electronic_resistor_1206_0_12_ohm` | In progress |
| 132 | DMG2307L MOSFET | `electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7` · [Page](../parts/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7/README.md) · [Sheet](../parts/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |
| 133 | DMG3415U SOT-23 MOSFET | `electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmg3415u_7` · [Page](../parts/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmg3415u_7/README.md) · [Sheet](../parts/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmg3415u_7/data/intake_contact_sheet.png) | Reviewed; shared outputs pending |

## Checks and evidence

The contact sheets linked above collect the part rendering, physical drawing, schematic symbol, footprint and manufacturer evidence for visual review. Successful focused tests include [capacitor land patterns](../tmp/terra_c0g_land_tests.log) (2 passed), [MOSFET renders](../tmp/terra_mosfet_render_tests.log) (14 passed and 5 subtests), [footprint retirement](../tmp/terra_footprint_retirement_test.log), and [deferred packaging](../tmp/terra_deferred_package_tests.log). The ledger identifies further tests, individual build logs, exact manufacturer source pages and specific unresolved issues. The restart prompt check passed, and queue reconciliation confirmed 122 remaining original ranks, 12 removed, no duplicates and no missing ranks.

## Restart and publication

The five requested capacitors (original ranks 39, 57, 60, 63 and 65) passed individual builds and visual review. Their shared publication is still pending, along with 12 other reviewed parts listed above. As of this handoff, the independent full-catalogue build started at 09:27 on 9 December 2026 is still active (command session 15646, Python process 792); it is writing catalogue assets. Do not start another shared KiCad packager or navigation writer until it finishes. Recheck process and session status on restart rather than assuming either ID is still active.

1. Consult the newest entries at the top of the ledger. Preserve the user’s family-first order. The launcher can show the restart prompt with `python -m kicad_agents.astra_part_intake --count 3 --show-prompt`.
2. After the independent catalogue-wide build ends, run the deferred packaging and navigation commands in [the intake guide](../kicad_agents/ASTRA_PART_INTAKE.md), check success and inspect the affected library manifest and category pages. Update the ledger and remove the 17 individually reviewed ranks from the live queue only when shared publication has been verified.
3. Review each subsequent part’s exact check, build, asset report, render provenance, page, manifest and contact sheet. Leave evidence blockers and unfinished definitions in the queue.
