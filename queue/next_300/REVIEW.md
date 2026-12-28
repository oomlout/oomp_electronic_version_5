# Review of the 300 requests

[Rank ledger](progress.csv) · [Placement checks](references.csv) · [Recheck instructions](README.md)

All 300 ranks have catalogue scenes for **301 distinct orders**. Rank 082 splits into two voltages. Ranks 021 and 044 reuse existing catalogue entries. Ranks 138, 157 and 225 cover the board connector only. Rank 206 uses the photographed SSOP device as a display candidate. No part images were generated or visually approved in this pass.

The catalogue check found exactly one population source for each ID. There are 300 definitions under `config/zcode_part_details` and one legacy USB-C record. All have maker and order tokens at levels 14 and 15. Moving those tokens on 81 definitions preserved every ID. All 195 IC definitions passed the package-last check. Run the normal catalogue build separately to publish the new pages.

Of the 301 recipes, 201 use verified literal markings, 19 use illustrative text and 81 use the unmarked illustration policy. That last count means no top text in the standard recipe. It includes unresolved legends and some parts with details elsewhere on the body. Consult `marking_notes` before identifying a device from an image. The renderer now respects vertical offsets as well as horizontal ones. Recheck AP63357DV-7 on its next render because it also specifies a vertical offset.

[Marking checks](orientation.json) record the evidence for 24 recipes. Sixteen angles changed after comparing pin indicators with package drawings and photographs. The SPX3819 prefixes are verified, but their angles are illustrative. Omit the variable week codes. The orientation test reads the STEP index relative to the lettering and runs without image output.

[MCP2222 artwork](evidence/188/marking.json) supports an illustrative name. Keep the pin layout from the REB drawing. The [Macronix notice](evidence/195/marking.json) identifies vendor-dependent characters but does not establish a fixed legend for MX25R8035FZUIL0.

## Scale check

All 301 prepared model envelopes agreed with `scene_xyz_mm` within 0.001 mm on each axis in the dry checks. The 43 definitions with an explicit maximum height passed that limit. This comparison checks the scene configuration. It cannot establish mechanical interchangeability.

| Rank | Display envelope (X × Y × Z, mm) | Basis |
|---|---|---|
| [007](evidence/007/README.md) | 12.550 × 5.500 × 6.500 | KLS T3 p. 3, including terminal toes and locating posts |
| 055 | 2.400 × 3.000 × 1.000 | Diodes p. 7, typical span and height, maximum length |
| 056 | 2.700 × 2.900 × 1.025 | MCC p. 1, midpoints of the tabulated limits |
| 147 | 2.800 × 2.900 × 1.250 | MAX4866 p. 10 specifies U6-1. [Outline 21-0058 Rev I](evidence/147/outline.pdf) pp. 11–12 includes U6-1 and places the pin index at lower left when readable. Only the shared mechanical outline applies. |

## Board review before assembly

These are priority checks. The ledger carries the individual qualifications for each order. Display studies and scenes do not authorize board substitutions.

| Rank | Action |
|---|---|
| 001 | Keep the approved Samtec choice. Confirm finished holes on all 50 sites. The original 0.508 mm drills are below the 0.574 mm nominal pin diagonal. The new footprint uses 0.71 mm. |
| [007](evidence/007/README.md) | Hold assembly on all 20 sites. Check KLS T3 pad overlap, peg clearance, height, key and cable contact 7. Preserve the original 4UCON references. |
| [044](evidence/044/README.md), [079](evidence/079/README.md), 167 | Check USB shell slots, SD locator and tab positions, and FunHouse switch land overlap respectively. |
| 082, 100, 138, 157 | Leave Mr. Roboto IC1 unassigned. Exclude 868 MHz builds from the 915 MHz order. Verify the display and GPS module independently of their flex sockets. |
| 087, 181, [184](evidence/184/README.md), 279 | Check MOSFET gate and drain numbering, motor direction, diode polarity and lead spacing, and SIM5320A speaker polarity. The American modem choice does not apply to every region. |
| 089, 212, 266 | Check tantalum derating on 15 V. Hold the 3.3 V WS2811 substitution. Never power the selected 1.8 V S70KS1281DPBHV020 from the board’s +3V3 rails. |
| [097](evidence/097/README.md) | AT97SC3204T-X2A1B-10 is a commercial display candidate. Hold assembly until the pinout, operating limits and legacy land overlap are verified. |
| 109, 158, 205 | Verify Simblee isolation pads. Both L3GD20 boards ground pad 15 where ST requires VDD. Check grounded GPIOs and module revision before powering STM32WB5MMG. |
| [206](evidence/206/README.md) | Jotrin lists WT WTV020SD-20SS in SSOP20. Two photos support the text and orientation. Hold assembly until the 20SS drawing, ratings, pinout and firmware option are confirmed. The family PDF describes 20S at 1.27 mm pitch. |
| 215, 265 | Verify A4988 pin 18 ground continuity. Review the missing nRF52840 DCCH, P1.11 and NFC2 contacts and thermal land. |
| [225](evidence/225/README.md), 248 | TE flex contact order reverses with aligned tabs. Verify the Vishay receiver orientation and supply and output nets before wiring. |

## Audit limits

The guide covers 1,511 placements on 656 boards. In the local project checkout, 721 placements had a matching original board hash and 678 had a matching schematic hash. Only 44 converted file hashes matched. Conversion differences do not establish circuit changes. For EAGLE identity, 667 comparisons were consistent, 843 were unchecked and one was flagged. Assembly population was unspecified throughout. No project aliases were applied.

Separate browser checks matched the upstream SparkFun board and schematic hashes for both crypto boards at rank 097 and the audio board at 206. The local checkout counts above exclude those six upstream files.

The flagged row is SparkFun IOIO OTG U2 at rank 242. The guide lacks the original EAGLE identity object. Both hash-matched originals name TPS62133RGTT. The board uses QFN16-3X3MM_1:1_V03. Retain the automated review flag to distinguish this manual check from a complete guide record.

Review document redistribution rights before publishing, particularly ranks 028, 031, 116, 222, 236, 237, 266, 278, 279, 285 and 288. Some publicly linked documents carry confidentiality notices. Local provenance and checksums do not grant publication rights.
