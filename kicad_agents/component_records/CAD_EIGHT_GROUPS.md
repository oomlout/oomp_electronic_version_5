# CAD review of eight package groups

Reviewed on 23 December 2026. The [live queue](../../queue/terra_cad_review.csv) gives the current outcome by exact ID. Of 85 candidates, 73 now have a symbol and both footprints, two have only footprints, nine have an explicit mechanical exception and one remains blocked. A complete CAD set does not certify a manufactured assembly.

| Group | Outcome | Scope |
| --- | --- | --- |
| TI DIP-14 | 13 complete | LF347N, LM224N, LM348N, CD4001BE, CD4011BE, CD4013BE, CD4047BE, CD4066BE, CD4069UBE, CD4071BE, CD4072BE, CD4081BE, CD4082BE |
| onsemi DIP-6 | 5 complete | 4N25M, 4N33M, 4N35M, MOC3021M, MOC3023M |
| 4UCON | 17 complete | 19710–19718 and 17592–17599 |
| SOT-23-5 | 9 complete, 2 footprint-only, 1 blocked | Stock KiCad copper for the 11 five-pin candidates |
| TO-220 | 14 complete | 8 positive and 3 negative regulators, 3 dual Schottky diodes |
| Three-row headers | 9 complete | Straight 3 × 2 through 3 × 8, straight 3 × 21 and right-angle 3 × 3 |
| XSD heatsinks | 9 optional | Board fixation may still be required |
| BOOMELE sockets | 6 complete, conditional fit | Narrow 14, 16, 18, 20 and wide 32, 40 |

## Preview sheets

[CD4082BE](../../parts/electronic_ic_logic_dual_4_input_and_gate_dip_14_texas_instruments_cd4082be/data/kicad/contact_sheet.png) · [4N33M](../../parts/electronic_ic_optocoupler_darlington_output_optocoupler_dip_6_onsemi_4n33m/data/kicad/contact_sheet.png) · [4UCON 19710](../../parts/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_16_pin_green_4ucon_technology_19710/data/kicad/contact_sheet.png) · [TPS79318](../../parts/electronic_ic_power_management_linear_voltage_regulator_1_8_volt_sot_23_5_texas_instruments_tps79318dbvr/data/kicad/contact_sheet.png) · [SE5218 footprints](../../parts/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218/data/kicad/contact_sheet.png) · [STPS20S100CT](../../parts/electronic_diode_schottky_dual_common_cathode_to_220_stmicroelectronics_stps20s100ct/data/kicad/contact_sheet.png) · [63-pin header](../../parts/electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_63_pin/data/kicad/contact_sheet.png) · [14-pin socket](../../parts/electronic_connector_ic_socket_2_54_mm_pitch_through_hole_14_pin_7_62_mm_row_spacing/data/kicad/contact_sheet.png)

## Decisions for the next reviewer

1. Keep both SE5218 and SE5218ALG footprint-only until the manufacturer, full voltage suffix and pin functions are established. The [decision registry](../../config/kicad_review_decisions.csv) pins both footprint hashes. Do not substitute a five-pin regulator symbol based on the package alone.
2. Resolve [Si7211-B-00-IV](DISPLAY_RENDER_SILABS_SI7211_PACKAGE_RESEARCH.md) against the purchased device. The data sheet and current selector specify three leads. The old guide and catalogue say five. A confirmed three-pin device needs an ID and package migration before release. A five-pin purchase needs its own confirmed order code.
3. Check TO-220 finished holes, socket fit, header orientation and optocoupler insulation at board design time. For the XSD heatsinks, missing mechanical details and absent generated assets are accepted. The nine exact `cad_optional` rows remain PCB-mountable with a reason and zero CAD assets. Never infer an off-board classification from their manifest status.

## DIP land patterns and symbols

The [footprint and symbol adaptations](../reviewed_tht.py) are selected by the [exact master registry](../../config/kicad_reviewed_masters.csv). Both DIP packages retain stock 2.54 mm pitch, 7.62 mm row spacing, 1.60 mm pads and 0.80 mm drills. Compare both outputs to the installed master when updating KiCad. Pin 1 is upper left in the component view.

- [TI N drawing 4040049/E](https://www.ti.com/lit/ml/mpdi002/mpdi002.pdf) allows 19.69 mm length for 14 leads. The [DIP decision](CAD_RETRY_PILOTS.md) retains the shorter stock 18.30 mm courtyard. Reserve body clearance separately. CD4072BE and CD4082BE have explicit hidden NC pins 6 and 8. Check both gate units and supply pins when updating the masters.
- onsemi drawing MKT-N06BREV4 permits 8.89 mm excluding mould flash. The stock KiCad courtyard is retained. Check body overhang. The nearest opposing pad edges are nominally 6.02 mm apart. Check the required creepage, clearance and any isolation slot for each application. The 4N33M uses a Darlington block with A, K, NC, E, C, B. The MOC parts use 1 A, 2 K, 3 NC, 4 and 6 triac, 5 NC.

## Stock KiCad selections

The owner accepted the installed defaults for these two groups. Use existing electrical evidence. Copper geometry is unchanged, even where a supplier recommends different lands.

- **SOT-23-5** uses `SOT-23-5` and `SOT-23-5_HandSoldering`. TC7SU04F is an unbuffered inverter and TC7S32F is an OR gate. TPS76318 and TPS76333 have NC on pin 4. TPS793285 uses NR. TPS79318 and TPS79330 have legacy NR and newer NC revisions. Verify the die revision before wiring a bypass capacitor. RT9080-33 assumes the fixed non-N device with NC on pin 4. The N sense variant is excluded. AP2112K-3.3 assumes the fixed 3.3 V orderable. Check those two supplier suffixes before assembly.
- **TO-220** uses `TO-220-3_Vertical` for both variants. The 1.10 mm drill may be too small for a maximum 0.88 × 0.70 mm lead with a 1.124 mm diagonal. Even 0.88 × 0.64 mm leaves little tolerance. Check the actual lead and finished hole before fabrication. L78xx pins are IN, GND, OUT with tab GND. L79xx pins are GND, IN, OUT with tab IN. MBR1545CTG, STPS20S100CT and MBR20200CTG have anodes on 1 and 3 and common cathode on 2 and the tab. The older MBR20200CTG ID still says independent.

## Connector drawings and limits

Each 4UCON order code has its own drawing. The generic three-row headers use series references. Chrome acquisitions are stored as `parts_source/<id>/datasheet.pdf` with `datasheet_source.yaml` and a SHA-256 digest. The socket records share the existing PDF. The normal `file_copy` action resolves a shared owner and publishes the sheet under `parts/<id>/data/datasheet.pdf`. Consult the links below for the actual source of each pattern. The two-pin KiCad connector templates supply fields only. Their pads and models are discarded.

- **Green 4UCON** uses 3.50 mm pitch, 1.40 mm holes, 2.50 mm copper, end offsets 2.15 and 1.75 mm, depth 7.40 mm and height 8.60 mm. The row is 3.50 mm from the wire-entry face.
- **Blue 4UCON** uses 5.00 mm pitch, 1.30 mm holes, 2.60 mm copper, 3.00 mm end offsets, depth 7.60 mm and height 10.00 mm. The row is 4.20 mm from the back. Both series use square pad 1 on the left looking at the wire entry, which faces +Y. Reserve screwdriver and cable clearance separately.
- **Headers** use 2.54 mm pitch in both axes, 1.02 mm nominal holes and 1.70 mm pads. OOMP numbers across three columns from the top left, then down. Check the mating orientation. The 63-pin symbol groups columns into three units with numbers 1, 4, …, 61 and so on. Hanxia sheet 1 row 21 specifies A 50.80 and B 53.34 mm, with a B − 0.02 mm body. The C32713289 sheet contains that series table. The part sold as C53452629 has a different 5 mm insulator. Do not claim the same envelope. HCTL right-angle L15.54 extends to X 15.22 mm relative to the first tail centre.
- **Sockets** use the identical DILB 10052485 sheet 1 returned by all six distributor listings. It specifies 1.00 ± 0.05 mm finished holes, 2.54 mm pitch, narrow 7.62 mm and wide 15.24 mm row spacing. Counterclockwise numbering is viewed from above. The KiCad socket drills are increased from 0.80 to 1.00 mm. This is a distributor-based fit assumption. The drawing does not identify the BOOMELE order codes. Compare a supplied sample before fabrication.

## Verification

Run `python -B -X utf8 -m pytest -q kicad_agents/tests/test_reviewed_tht.py kicad_agents/tests/test_cad_decisions.py` and `python -B -X utf8 -m kicad_agents.cad_review --verify` from the repository root. Check each part's `data/kicad/manifest.json` and `contact_sheet.png`. Mechanical exceptions have no preview requirement. Preserve the old queue evidence when changing an approval.

The isolated 84-part package contained 73 symbols and 75 pairs of footprints. KiCad exported 141 symbol views and 150 footprint plots. A temporary schematic with 118 placed units exported 73 components and 960 distinct component pins. All pin sets and footprint references matched their machine footprints. This check establishes numbering and library linkage. It does not exercise an assembled circuit.

## Drawing index

The first link opens the archived PDF. The second opens the source listing or drawing page.

| Part or series | Local sheet | Source |
| --- | --- | --- |
| 4UCON 19710 · 16 poles | [PDF](../../parts_source/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_16_pin_green_4ucon_technology_19710/datasheet.pdf) | [19710](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=19710&seriesno_a=14) |
| 4UCON 19711 · 17 poles | [PDF](../../parts_source/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_17_pin_green_4ucon_technology_19711/datasheet.pdf) | [19711](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=19711&seriesno_a=14) |
| 4UCON 19712 · 18 poles | [PDF](../../parts_source/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_18_pin_green_4ucon_technology_19712/datasheet.pdf) | [19712](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=19712&seriesno_a=14) |
| 4UCON 19713 · 19 poles | [PDF](../../parts_source/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_19_pin_green_4ucon_technology_19713/datasheet.pdf) | [19713](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=19713&seriesno_a=14) |
| 4UCON 19714 · 20 poles | [PDF](../../parts_source/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_20_pin_green_4ucon_technology_19714/datasheet.pdf) | [19714](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=19714&seriesno_a=14) |
| 4UCON 19715 · 21 poles | [PDF](../../parts_source/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_21_pin_green_4ucon_technology_19715/datasheet.pdf) | [19715](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=19715&seriesno_a=14) |
| 4UCON 19716 · 22 poles | [PDF](../../parts_source/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_22_pin_green_4ucon_technology_19716/datasheet.pdf) | [19716](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=19716&seriesno_a=14) |
| 4UCON 19717 · 23 poles | [PDF](../../parts_source/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_23_pin_green_4ucon_technology_19717/datasheet.pdf) | [19717](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=19717&seriesno_a=14) |
| 4UCON 19718 · 24 poles | [PDF](../../parts_source/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_24_pin_green_4ucon_technology_19718/datasheet.pdf) | [19718](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=19718&seriesno_a=14) |
| 4UCON 17592 · 17 poles | [PDF](../../parts_source/electronic_connector_terminal_block_5_mm_pitch_through_hole_17_pin_blue_4ucon_technology_17592/datasheet.pdf) | [17592](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=17592&seriesno_a=14) |
| 4UCON 17593 · 18 poles | [PDF](../../parts_source/electronic_connector_terminal_block_5_mm_pitch_through_hole_18_pin_blue_4ucon_technology_17593/datasheet.pdf) | [17593](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=17593&seriesno_a=14) |
| 4UCON 17594 · 19 poles | [PDF](../../parts_source/electronic_connector_terminal_block_5_mm_pitch_through_hole_19_pin_blue_4ucon_technology_17594/datasheet.pdf) | [17594](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=17594&seriesno_a=14) |
| 4UCON 17595 · 20 poles | [PDF](../../parts_source/electronic_connector_terminal_block_5_mm_pitch_through_hole_20_pin_blue_4ucon_technology_17595/datasheet.pdf) | [17595](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=17595&seriesno_a=14) |
| 4UCON 17596 · 21 poles | [PDF](../../parts_source/electronic_connector_terminal_block_5_mm_pitch_through_hole_21_pin_blue_4ucon_technology_17596/datasheet.pdf) | [17596](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=17596&seriesno_a=14) |
| 4UCON 17597 · 22 poles | [PDF](../../parts_source/electronic_connector_terminal_block_5_mm_pitch_through_hole_22_pin_blue_4ucon_technology_17597/datasheet.pdf) | [17597](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=17597&seriesno_a=14) |
| 4UCON 17598 · 23 poles | [PDF](../../parts_source/electronic_connector_terminal_block_5_mm_pitch_through_hole_23_pin_blue_4ucon_technology_17598/datasheet.pdf) | [17598](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=17598&seriesno_a=14) |
| 4UCON 17599 · 24 poles | [PDF](../../parts_source/electronic_connector_terminal_block_5_mm_pitch_through_hole_24_pin_blue_4ucon_technology_17599/datasheet.pdf) | [17599](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=17599&seriesno_a=14) |
| Hanxia straight 3 × 2 | [PDF](../../parts_source/electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_6_pin/datasheet.pdf) | [C32713289](https://jlcpcb.com/partdetail/C32713289) |
| Hanxia straight 3 × 3 | [PDF](../../parts_source/electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_9_pin/datasheet.pdf) | [C32713290](https://jlcpcb.com/partdetail/C32713290) |
| Hanxia straight 3 × 4 | [PDF](../../parts_source/electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_12_pin/datasheet.pdf) | [C32713291](https://jlcpcb.com/partdetail/C32713291) |
| Hanxia straight 3 × 5 | [PDF](../../parts_source/electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_15_pin/datasheet.pdf) | [C32713292](https://jlcpcb.com/partdetail/C32713292) |
| Hanxia straight 3 × 6 | [PDF](../../parts_source/electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_18_pin/datasheet.pdf) | [C32713293](https://jlcpcb.com/partdetail/C32713293) |
| Hanxia straight 3 × 7 | [PDF](../../parts_source/electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_21_pin/datasheet.pdf) | [C32713294](https://jlcpcb.com/partdetail/C32713294) |
| Hanxia straight 3 × 8 | [PDF](../../parts_source/electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_24_pin/datasheet.pdf) | [C32713295](https://jlcpcb.com/partdetail/C32713295) |
| Hanxia straight 3 × 21 | [PDF](../../parts_source/electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_63_pin/datasheet.pdf) | [C32713289 series table](https://jlcpcb.com/partdetail/C32713289) |
| HCTL angled 3 × 3 | [PDF](../../parts_source/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_triple_row_9_pin/datasheet.pdf) | [C7429379](https://jlcpcb.com/partdetail/C7429379) |
| BOOMELE IC-14PNarrow | [PDF](../../parts_source/electronic_connector_ic_socket_2_54_mm_pitch_through_hole_14_pin_7_62_mm_row_spacing/datasheet.pdf) | [C2325](https://jlcpcb.com/partdetail/2699-IC14PNarrow/C2325) |
| BOOMELE IC-16PNarrow | [PDF](../../parts_source/electronic_connector_ic_socket_2_54_mm_pitch_through_hole_14_pin_7_62_mm_row_spacing/datasheet.pdf) | [C2326](https://jlcpcb.com/partdetail/2700-IC16PNarrow/C2326) |
| BOOMELE IC-18PNarrow | [PDF](../../parts_source/electronic_connector_ic_socket_2_54_mm_pitch_through_hole_14_pin_7_62_mm_row_spacing/datasheet.pdf) | [C2327](https://jlcpcb.com/partdetail/2701-IC18PNarrow/C2327) |
| BOOMELE ICSocket-20PNarrow | [PDF](../../parts_source/electronic_connector_ic_socket_2_54_mm_pitch_through_hole_14_pin_7_62_mm_row_spacing/datasheet.pdf) | [C2328](https://jlcpcb.com/partdetail/2702-ICSocket20PNarrow/C2328) |
| BOOMELE ICSockets-32P | [PDF](../../parts_source/electronic_connector_ic_socket_2_54_mm_pitch_through_hole_14_pin_7_62_mm_row_spacing/datasheet.pdf) | [C2331](https://jlcpcb.com/partdetail/2705-ICSockets32P/C2331) |
| BOOMELE ICSockets-40P | [PDF](../../parts_source/electronic_connector_ic_socket_2_54_mm_pitch_through_hole_14_pin_7_62_mm_row_spacing/datasheet.pdf) | [C2332](https://jlcpcb.com/partdetail/2706-ICSockets40P/C2332) |
