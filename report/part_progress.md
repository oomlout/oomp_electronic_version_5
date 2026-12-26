# Catalogue review, 26 December 2026

**12 of the original 75 parts reached 100/100.** They account for 416 placements across 166 projects after checking the board values. An additional 34 scores rose. The remaining 29 gained purchasing notes or warnings without gaining points.

Across the full catalogue, 90 parts reached 100 and 221 scores rose. The review covered the original 75, another 97 FOJAN resistors and 86 JST cable parts. All were outside the queue.

[All 258 decisions](part_progress.csv) · [Updated priorities](part_priorities.md) · [Board references to review](part_match_review.csv) · [Starting list](part_next.md)

| Measure | Before | After |
| --- | ---: | ---: |
| Mean across 3,208 parts | 87.9 | 89.0 |
| Complete parts | 1,151 | 1,241 |
| Mean for the original 75 | 76.5 | 84.4 |
| Used parts with gaps outside the queue | 75 | 61 |
| Projects with those gaps | 240 | 96 |
| Placements with those gaps | 712 | 249 |

The change in placements includes 416 that now pass the checklist and 47 set aside for review. Two catalogue IDs lost all their matches. Both still have gaps. The [scoring rules](../docs/part_completeness.md) stayed the same. The ranking excludes 754 queue IDs. Project counts overlap, and 12 project extracts were unavailable.

## What changed

- **Samsung** — Linked the manufacturer specifications for six CL order codes. Five reached 100. Their shared 2015 PDF still lacks these exact order codes. Use the linked specifications for the chosen variant. The 4.7 µF 0402 still needs a local PDF.
- **FOJAN** — Checked all 22 used FRC resistors and 97 additional FRC entries outside the queue. The [tests](../tests/test_priority_review.py) compare the ordering code with the size, resistance, power and tolerance in the supplier record. The extra 97 rose from 67 to 91. All 119 need a local copy of the [series specification](../kicad_agents/component_records/DISPLAY_RENDER_FOJAN_EVIDENCE.md).
- **JST** — Matched 1 mm SH models SM02B-SRSS-TB, SM03B-SRSS-TB and BM03B-SRSS-TB to C160402, C160403 and C160389 respectively. The prior 0.8 mm SU candidate for the right-angle three-pin connector had the wrong pitch.
- **JST cable parts** — Verified 86 contact and housing order codes against four local family PDFs. The SH, GH, PH and XH pages now link directly to the archived drawings with the relevant page number. This brought 78 more parts from 89 to 100. Eight already passed the checklist.
- **Documents** — Published the archived [DT1042-04SO datasheet](../parts/electronic_diode_tvs_array_sot_26_diodes_incorporated_dt1042_04so/data/datasheet.pdf) and a [TE 1776275-2 catalogue page](../parts/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_te_connectivity_1776275_2/data/datasheet.pdf). Linked [TAJA226K010RNJ](../parts/electronic_capacitor_3216_avx_a_tantalum_22_micro_farad_10_volt/) to the reviewed AVX family sheet. Added Nexperia's product table for 74HC4066BQ.
- **Pinouts** — Corrected the DT1042 ground connection to pin 2 and rebuilt the [AD8495ARMZ pin table and drawings](../parts/electronic_ic_amplifier_thermocouple_amplifier_msop_8_texas_instruments_ad8495armz/). AD8495ARMZ is made by Analog Devices. The old ID retains the incorrect manufacturer name to preserve existing references.

## Review before ordering

| Board evidence | Treatment |
| --- | --- |
| Tiny Reflow Controller C5, C10 and C12 require 16 V | Excluded all three from the 10 V C19702 selection. |
| 31 ferrite placements | Set aside 15 conflicting impedance or current values and 16 with insufficient detail. |
| 13 BAT54W placements | Excluded seven BAT60A and six PMEG4005EJ positions. Verify footprints before remapping. |
| Nine 1206 fuses | Counted at family level. One specifies 250 mA, four specify 500 mA and four omit current. Check trip current and voltage per circuit. |
| AiP74HCT245 and ME6211 | Removed links to incompatible local PDFs and linked the correct external sheets. Replace both PDFs before closing these gaps. |

The matcher and ranking script use the same checks. The separate project repository is unchanged. Online references came from existing evidence records and schematics. Live availability and current revisions were not checked.

## Suggested next work

1. Archive FJ-JS-3001 V2.0 once and confirm the ordering and rating tables for the 119 FRC variants. The 22 used entries reach 42 projects and 94 placements.
2. Obtain the exact CL05A475KP5NRNC specification as a PDF for 23 projects, followed by the ST LIS3DHTR ordering table for 13 projects.
3. Review the [56 flagged positions](part_match_review.csv) against the designs, starting with the three 16 V capacitors. The file includes the nine fuse positions still counted at family level.
