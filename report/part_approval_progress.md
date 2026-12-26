# A–G results · 26 December 2026

**639 of 1,341 approved parts reached 100/100.** A further 155 gained points. Another 56 received warnings or purchasing details without a score change. The remaining 491 need more evidence. The [decision log](part_approval_progress.csv) records every starting score, final score, remaining check and evidence lead.

**All 61 parts with confirmed project use still have gaps.** They appear in 96 projects and 249 placements. All 639 newly complete parts have no confirmed use in the available extracts. The most useful next step is to obtain the FOJAN series sheet and two exact device sheets.

[Current priorities](part_priorities.md) · [All 56 board decisions](part_board_decisions.csv) · [Full audit](part_completeness.md) · [Original scope](part_approval.md)

## Highest return next

The [follow-up review](part_priority_evidence.md) covers all four priorities, including [individual fuse decisions](part_fuse_1206.md) and [163 other placement checks](part_priority_placements.csv).

| Order | Evidence or decision | Projects | Placements | What it unlocks |
| ---: | --- | ---: | ---: | --- |
| 1 | FOJAN FJ-JS-3001 V2.0 | 42 | 94 | One archive for 119 FRC resistors, including 22 used. Verify each case and code against the sheet. |
| 2 | Samsung CL05A475KP5NRNC | 23 | 55 | Confirm 4.7 µF in 0402 and the exact tolerance and voltage. The available catalogue lacks this combination. |
| 3 | ST LIS3DHTR | 13 | 14 | Archive the LGA-16 ordering table and verify the tape-and-reel suffix. |
| 4 | 1206 resettable fuse selection | 9 | 9 | Separate one 250 mA, four 500 mA and four unspecified positions. Verify trip current, temperature and voltage for each board. |

Project counts overlap. The [individual ranking](part_priorities.csv) orders parts by projects and placements. The table above groups work that can use one source. Network access was unavailable. The document checks used local PDFs, supplier descriptions, project extracts and KiCad assets. External URLs remain leads until retrieved.

## Work completed

| Batch | Reviewed | Reached 100 | Result |
| --- | ---: | ---: | --- |
| A | 56 positions | — | Checked 37 projects. Preserved the 16 V requirement at Tiny Reflow C5, C10 and C12. Recorded 31 bead decisions, 13 Schottky checks and nine fuse requirements. |
| B1 | 119 | 0 | Checked case, tolerance, value and catalogue power against each FRC code and listing. The series PDF is missing. |
| B2 | 6 | 0 | No exact local replacements. Kept the AiP74LVC245 and ME6118 PDFs hidden for the HCT245 and ME6211 entries. |
| C | 33 | 0 | Recorded requirements and rejected mismatches. Added both MAX31856 ordering codes from page 29. Distributor selection is open. |
| D1–D2 | 141 | 141 | Verified 17 header sequences and 124 LED pin maps against symbols and pads. Restored 85 missing model files from the header sources. |
| D3 | 11 | 0 | Added package-specific bridge rectifier warnings where the terminal layout or footprint conflicts with the MDD drawings. |
| E | 385 | 274 | Checked package, value, voltage, dielectric or resistor code before linking sheets. Corrected 19 RALEC references. Left 111 capacitor links unpublished. |
| F | 204 | 112 | Verified 58 JST PH, 31 XH and 23 SH headers. Restored 43 side-entry drawings. Added preparation instructions for 14 OOBB connectors and sourcing notes on three other parts. |
| G | 442 | 112 | Linked another 105 verified sheets. Added six IC pinouts, BAT60A ratings, four LED pin maps and ratings for 151 resistors. Flagged 27 power conflicts. |

## Examples

| Part | Before | After | Change to inspect |
| --- | ---: | ---: | --- |
| [133 kΩ 0201 resistor](../parts/electronic_resistor_0201_133000_ohm/) | 67 | 100 | The UNI-ROYAL sheet covers the preferred code, value and rating. |
| [74VHC125MTCX](../parts/electronic_ic_logic_quad_bus_buffer_tri_state_tssop_14_onsemi_74vhc125mtcx/) | 85 | 100 | The 14-pin diagram distinguishes active-low enables from data inputs and tri-state outputs. |
| [JST PH 10-contact side entry](../parts/electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_10_pin_jst_s10b_ph_sm4_tb/) | 95 | 100 | The drawing now uses the JST outline and 2 mm pitch. |
| [KBPC608 bridge](../parts/electronic_diode_bridge_rectifier_br_6_mdd_microdiode_semiconductor_kbpc608/) | 92 | 92 | The warning explains why the footprint still needs review. |

## Checks before ordering or layout

- The BAT60A drawing confirms pin 1 cathode and pin 2 anode for seven SOD323 candidates. Verify reverse-voltage derating and heat dissipation. The six PMEG4005EJ positions still require a separate check. No board designs or purchasing decisions changed.
- For the 11 bridge rectifiers, compare positive, negative and both AC terminals with the exact package before assembly. The 5 mm Kangnex terminal block has an additional clearance warning because the generic footprint outline differs from the supplier drawing.
- JST product links identify manufacturer series. Confirm packing and plating suffixes. For 21 resistor listings the recorded manufacturer code is incomplete. Their ratings come from the identified supplier description.
- A score of 100 means the applicable documentation checks pass. Manufacturing approval still requires engineering review. Two one-position right-angle headers have verified pad 1 but remain flagged by the existing single-pin rule.

## Coverage and checks

The full catalogue moved from **89.0 to 91.6/100** and the median moved from **94 to 100**. There are now 1,880 complete parts. The scan found one additional catalogue ID beyond the original 3,208, a KMR221NGLFS switch outside the approved set. It appears in the refreshed ranking. Scores for pre-existing IDs outside the 850 edited parts did not change.

The [inventory](part_inventory.csv) excludes 754 queued IDs from prioritisation. Of 703 remaining candidates, 61 have recorded use and 642 have none. The review used 903 project extracts. Twelve projects lacked extracts and 43 intake ranks had no ID. The queue was left unchanged.

All local links on the 850 updated pages resolved after rebuilding the navigation tree. The focused tests passed 1,170 cases and seven subtests.

The broader `kicad_agents/tests/test_agents.py` run passed 36 tests and failed four. The failures were left for a separate repository maintenance pass.

| Check | Finding |
| --- | --- |
| Required build actions | 14 IDs outside the approved list lack a required Roboclick Python action. Thirteen are in the queue. |
| Preview build configuration | The 2.2 kΩ 0402 resistor outside this batch has an empty `file_test` where the test expects `data/kicad/manifest.yaml`. |
| Part folder layout | The test flagged 6,318 files, including root-level drawer labels that the completeness audit expects. Resolve the convention before moving files. |
| Repository links | The test reported 235 missing targets, including the 10-pin straight header's model preview outside the approved list. The separate check of all updated pages found zero broken local links. |
