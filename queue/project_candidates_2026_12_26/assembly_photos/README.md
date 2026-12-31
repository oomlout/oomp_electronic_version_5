# Open component evidence

Nine source values or order codes still need confirmation. The [original candidates](../oomp_electronic_component_candidates.yaml) and [queue](../queue.csv) preserve the requested parts. A visible code can identify a value on one assembly. It cannot identify the manufacturer or prove the value used on another revision.

| Rank | Evidence and next check |
| --- | --- |
| 122 | 450 kΩ 0603. Two boards show 64D (453 kΩ). Two more have no readable code. Obtain the BOM by revision and check feedback or boost settings. A component placeholder is insufficient. |
| 132 | HOOYA MSS-22C01G2, C18207611. Require a terminal drawing, DPDT truth table, actuator, peg and dry-circuit limits. EG1390B is rated for 4 V DC and the board can use 5 V. Confirm both switch poles before selecting. [Review](132/review.json) · [Listing extract](132/listing_notes.json) |
| 221 | MIC5225 fixed 2.8 V SOT-23-5. C17550964 has no manufacturer proof. With pin 4 open neither board supports the adjustable variant. Obtain the custom order and limits. Do not change the sensor rail to 2.7 or 3.0 V. [Review](221/review.json) · [Listing extract](221/listing_notes.json) |
| 250 | 1.125 MΩ 0603 R7 on Hardware/Extra/Boost.brd. PRT-14411 shows another assembly. No exact surface-mount order verified. Obtain the auxiliary board BOM and feedback target. Do not substitute 1.13 MΩ or the axial CMF60. [Different board](250/reference.jpg) · [Source](250/reference_review.json) |
| 273 | 4.2 Ω 0603. Photographed 4R3 is 4.3 Ω. Confirm design intent, current and dissipation. Neither this value nor 4.22 Ω is an exact match. |
| 277 | 49 kΩ 0402. No legible code on WiFly Shield R3. Verify GSX BOM revision and fitted value. No exact order and package drawing confirmed. |
| 282 | 580 kΩ 0603. R2 reads 74D (576 kΩ) in the assembly photograph. Confirm threshold network and BOM revision before any substitution. 583 kΩ differs too. |
| 290 | 87 kΩ 0603. R3 reads 91C (86.6 kΩ) in the assembly photograph. Confirm OVLO thresholds with R2 and resistor tolerances. 87.6 kΩ also differs. |
| 291 | 875 kΩ 0603. R2 reads 91D (866 kΩ) in the 12 V assembly photograph. Confirm feedback setpoint and tolerances. 876 kΩ also differs. |

## Photographed assemblies

The [image manifest](manifest.json) records the source, capture date, SHA-256, review window and board location for each observation. The 6359 photograph covers two resistors. Value examples link to catalogue definitions for comparison only. Confirm the complete circuit before approving a change.

| Rank | Photograph | Location | Mark | Value example |
| --- | --- | --- | --- | --- |
| 122 | [4703-08.jpg](4703-08.jpg) | R3 | Unreadable | — |
| 122 | [4711-07.jpg](4711-07.jpg) | R2 | 64D | [453000 Ω](../../../config/zcode_part_details/electronic_resistor_0603_453000_ohm/working.yaml) |
| 122 | [4920-07.jpg](4920-07.jpg) | R2 | 64D | [453000 Ω](../../../config/zcode_part_details/electronic_resistor_0603_453000_ohm/working.yaml) |
| 122 | [5420-00.jpg](5420-00.jpg) | R24 | Unreadable | — |
| 273 | [6354-04.jpg](6354-04.jpg) | R2 | 4R3 | [4.3 Ω](../../../config/zcode_part_details/electronic_resistor_0603_4_3_ohm/working.yaml) |
| 277 | [52015a3f757b7f031f7b5446.jpg](52015a3f757b7f031f7b5446.jpg) | R3 | Unreadable | — |
| 282 | [6359-04.jpg](6359-04.jpg) | R2 | 74D | [576000 Ω](../../../config/zcode_part_details/electronic_resistor_0603_576000_ohm/working.yaml) |
| 290 | [6359-04.jpg](6359-04.jpg) | R3 | 91C | [86600 Ω](../../../config/zcode_part_details/electronic_resistor_0603_86600_ohm/working.yaml) |
| 291 | [5644-03.jpg](5644-03.jpg) | R2 | 91D | [866000 Ω](../../../config/zcode_part_details/electronic_resistor_0603_866000_ohm/working.yaml) |

For the two additional Yageo value examples, see [576 kΩ](candidate_282.json) and [866 kΩ](candidate_291.json). The orders apply only to these comparison parts. The photographed manufacturer remains unknown.

The [4920 assembly photograph](4920-07.jpg) also shows R47 on L1, consistent with 0.47 uH. The board file specifies 2.2 uH. Confirm the inductor order and converter stability before fitting ranks 1032 and 1068 from the separate 601-1100 queue.
