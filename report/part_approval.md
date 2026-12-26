# Part improvements for approval

**Approved and reviewed on 26 December 2026.** See the [results and remaining decisions](part_approval_progress.md). This page preserves the original scope and starting counts.

26 December 2026 · [Ordered list of 1,341 parts](part_approval.csv) · [56 board references](part_match_review.csv) · [Usage ranking](part_priorities.md)

**Recommended first run A–E** covers the 56 board checks and 695 catalogue entries. It includes all 61 used parts with gaps across 96 projects and 249 placements. **A–G** adds 646 parts with no confirmed use in the available projects. These are review counts. A part reaches 100 only if every applicable check passes.

Approve by letter, for example **“Run A–E”**, **“Run A–G”** or **“Run A, D and E locally”**. Approval covers catalogue edits, local research, retrieving public technical documents when available, tests and updated reports. It leaves project designs, purchasing decisions and the queue unchanged.

## A · Check requirements before selecting parts

Review [56 references across 37 projects](part_match_review.csv). This is a separate board checklist. The nine fuse positions also count towards C at family level. The other 47 are already excluded from usage.

| Start with | References | Decision to record |
| --- | ---: | --- |
| Tiny Reflow Controller C5, C10, C12 | 3 | Keep the 16 V requirement separate from the 10 V part. Check capacitance, dielectric and footprint before proposing a candidate. |
| 0603 ferrites | 31 | Separate 15 conflicts from 16 underspecified positions. Check impedance at the specified frequency and current rating. |
| BAT54W matches | 13 | Check the actual BAT60A and PMEG4005EJ values against footprint and polarity. |
| 1206 resettable fuses | 9 | Separate one 250 mA, four 500 mA and four unspecified positions. Check hold current, trip current and voltage before identifying a variant. |

Record the evidence for each position. Flag unresolved choices for the designer. Keep unsupported matches excluded and do not change board files.

## B–G · Catalogue batches

Filter the [CSV](part_approval.csv) by `work` for the rows in each batch. Each part appears once. The original usage rank stays visible. Start each family with its most-used variants.

| Work | Parts | What to do | Evidence needed |
| --- | ---: | --- | --- |
| B1 | 119 | Archive FOJAN FJ-JS-3001 V2.0 once. Check the FRC codes, including tolerance, resistance, package and rated power. | Series PDF. The 22 used variants reach 42 projects and 94 placements. |
| B2 | 6 | Start with Samsung CL05A475KP5NRNC (23 projects) and ST LIS3DHTR (13). Follow with YAGEO CC0402JRNPO9BN121, AiP74HCT245TA20.TR, ME6211A33PG-N and AHW1608FE100KTF. | Exact sheets or verified ordering tables. Keep the two mismatched IC sheets hidden until replaced. |
| C | 33 | Work through the other used parts in rank order. Start with the fuse review in A, the six-pin dual-row header, ADXL343, BAS40T-05 and 1N4148WT. | Board requirements and exact manufacturer or supplier records. Check the 8 pF capacitor separately because the current table lists 8.2 pF. |
| D1 | 17 | Fill in straight header pins and check the diagrams. | Confirm numbering, orientation and pin count against the footprint. |
| D2 | 124 | Fill in generic LED polarity by package, then check colour variants. | Confirm the catalogue convention of pin 1 cathode and pin 2 anode against the symbol and pads. |
| D3 | 11 | Document bridge rectifier terminals by package. | Verify both AC terminals, positive and negative against the exact package drawing. |
| E | 385 | Review existing PDF coverage for 255 capacitors, 129 resistors and one connector. Start with 224 Fenghua capacitors and 98 UNI-ROYAL resistors. | Check the exact code or specification table and cite the relevant page before publishing a link. |
| F | 204 | Verify supplier records for 203 connectors and one transistor. Start with JST PH, XH and SH families and straight headers. | Match the order code, orientation, pitch and contact count where applicable. |
| G | 442 | Group the remaining parts by manufacturer, family and missing checks. Start with 227 resistors missing specifications and document evidence, then 88 capacitors missing PDFs and links. | Validate each variant. Record gaps requiring research or design input. |

B covers 28 used parts across 73 projects and 170 placements. C covers 33 used parts across 33 projects and 79 placements. Project counts overlap. D–G have no confirmed use in the available extracts.

## How the run will proceed

1. Refresh the queue and ranking before each batch. Skip newly queued or completed parts. Check shared changes for unintended effects on queued parts.
2. Start with A, then attempt B and C in order. If a document or decision is unavailable, log the exact missing evidence and continue with the next approved task. D and E can start from local records.
3. Work one family at a time. Regenerate affected pages and diagrams, test the changes, check local links and re-score the changed parts using the existing rules. Keep a record of the source, page, before and after score and unresolved issues.
4. Refresh the full audit, priority list and summary in the [scoring guide](../docs/part_completeness.md). Report completed parts, project coverage, remaining decisions and any test failures. Stop after the last approved batch.

## Scope checked

The latest scores cover 3,208 catalogue IDs. The list excludes 754 queued IDs and 1,113 complete parts outside the queue. The usage check read 903 project extracts. Twelve projects lack extracts and 43 intake ranks have no ID to compare. Usage measures distinct projects, then placements. Production quantities are unknown.
