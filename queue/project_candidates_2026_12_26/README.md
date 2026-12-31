# Project component intake · 26 December 2026

[Package markings by exact order](markings.yaml) · [Photo evidence](photo_markings.md) · [Terra goal for studio and mat views](../../kicad_agents/PROJECT_CANDIDATE_RENDER_TERRA.md)

[Ranked queue](queue.csv) · [Original candidate list](oomp_electronic_component_candidates.yaml) · [PDF evidence](evidence.csv) · [Intake guide](../../kicad_agents/ASTRA_PART_INTAKE.md)

The upload groups 2,195 placements on 885 boards into 301 ranked candidates. Read the original YAML by rank for project IDs, reference designators, BOM values, package evidence and the verification request. Counts indicate potential coverage. An orderable example does not establish what every board used.

Only the `components` list is queued. The five existing-part examples are rematching work. Six conflicts remain in `resolve_before_adding`. No project files are changed by this batch.

The queue now covers 298 distinct orders across 291 ranks. Rank 219 shares rank 14's order. [Nine evidence holds](assembly_photos/README.md) remain, covering seven resistor values, one switch and one regulator. The [board review](assembly_photos/board_review.md) gives fitting and wiring checks for twelve additional orders. Two comparison resistors identified from photographs remain outside the literal order count. A `built` row records an individual build. Check deferred renders, shared navigation and CAD packaging before publication.

Run `python -B -X utf8 queue/project_candidates_2026_12_26/verify.py` to check ranks, placements, unique orders, IDs, PDF hashes, photographed markings, review windows and comparison orders. The evidence index retains the acquisition method, original listing and any alternate family listing. Supplemental drawings in ignored research folders may be available only by URL on other machines. Use `--write` only when intentionally refreshing the index on the machine holding the complete capture records. Verify the new receipts before building.

## Working through the list

1. Start with the lowest unreviewed rank. Check both catalogue trees and the intake definitions for aliases. Link a duplicate to its owner. Check the source boards, order table, pinout, package drawing and land pattern before selecting a variant.
2. Keep the canonical source in `config/zcode_part_details/<id>/` with `working.yaml`, the importer’s `datsheet.pdf` and capture details in `research/`. Retain the exact order code and note any unresolved placements. Use `needs_evidence` for a specific gap and continue with the next rank.
3. Run `python action_generate.py --filter <id> --exact --check` for each orderable variant. Enter the full ID in `id` and change `queued` to `details_checked` once all its definitions and PDFs pass. Separate variants with ` | `. Existing owners can use `matched` without regenerating them. Complete this pass across the entire list before starting more renders.
4. For the second pass, run one worker from the repository root. It visits only `details_checked` and `retry` rows in order. It verifies individual output files and the copied PDF. Review `tmp/project_candidates_2026_12_26/NNN.log` for a `build_failed` or interrupted `building` row. Fix the cause and set `retry` only after confirming the worker has stopped for that row.
5. For `built` rows inspect the labels, README, CAD, drawings and available studio and mat views. Compare bounds against the drawing. Document missing models or symbols explicitly. Refresh shared navigation and KiCad libraries once after individual builds, then verify inclusion before setting `added`. Leave specific limitations in the resolution.

```powershell
python -B -X utf8 queue/project_candidates_2026_12_26/build.py --through 301
```

## Evidence notes

* Rank 1 uses KMR221NGLFS, 2 N without ground terminal. The provisional model spans 4.60 × 2.80 × 1.90 mm including leads, consistent with B–12. The measuring grid and preview agree. Keep slim footprints separate.
* Rank 2 uses the fixed 3.3 V MIC5225. The studio and mat show a 2.80 × 2.90 × 1.45 mm envelope, matching M5 lead span, body length and maximum height. The 1 mm grid and preview agree. Only QT is underlined in QT33. Pin 4 is NC. Review older LP298X bypass connections individually.
* Rank 4 uses 10 µF, 16 V case A. Its mat bounds of 3.20 × 1.60 × 1.60 mm match nominal dimensions. The positive stripe is on the pad 1 side. The legacy board orientation differs.
* Rank 7 separates SO16 and TSSOP16. Mat envelopes of 6.00 × 9.90 × 1.75 mm and 6.40 × 5.00 × 1.10 mm agree with the drawing spans, lengths and height limits. The generic 4050 symbol omits the two NC terminals.
* Rank 14 covers the adjustable SOT-223 circuit and owns the order matched at 219. Check the feedback divider on each board.
* Rank 143 uses VPG Y40226R00000D9W. Confirm the supplied revision before exceeding 200 mW. The March 2026 FRSM sheet gives 300 mW at 70 °C. Use 0.64 mm as the maximum height. The sheet gives no nominal height. Review the land pattern and the green foil finish before relying on generic resistor artwork.
* Rank 216 covers WCH CH340G on the SparkFun RedBoard Plus (U1) and Serial Basic (U2). Check the 12 MHz clock and V3 wiring. Keep CH340C separate.

## Asset review

Dimensions below are in millimetres. The measurements use the model envelope in the studio and 1 mm mat manifests, including leads. Ranks 20 and 52 now have supplier drawings. Their renders are deferred. Treat generic model heights as display approximations. Use the package drawings for clearance checks.

| Rank | Findings |
| --- | --- |
| 3 | Adafruit 1833 supplied 4UCON 20329 Rev A3. Symbol, page and both drawer labels checked. No verified footprint or model. Preserve the two front slots, rear shell holes and separate locator pair when drafting the footprint. |
| 5, 10, 13 | AYZ0202AGRL, EG1390B and SSSS811101 have symbols. The switches need custom mounting geometry. |
| 6 | EVQ-Q2K02W uses the white no-ground version, 1.3 N and 2.5 mm height. Check the smaller KiCad lands. No rendered model was available. |
| 8 | MAX17048G+T10 has an 8-terminal TDFN footprint with ground pad 9. See the separate 21-0168 drawing. No exact symbol or model was available. |
| 9, 17 | The SMA models span 5.00 × 2.70 × 2.22. Check cathode pad 1. The B340A span, width and height fall within the drawing limits. |
| 11 | MBR0540 spans 3.80 × 1.60 × 1.26, inside the drawing ranges of 3.60–3.90, 1.40–1.80 and 0.88–1.28. |
| 12 | PMEG4005EJ,115 spans 2.50 × 1.25 × 0.73, consistent with 0.725 nominal height. |
| 14 | LM1117IMPX-ADJ/NOPB spans 7.00 × 6.50 × 1.70, within SOT-223 limits. |
| 15 | 74AHC1G125GV,125 spans 2.80 × 2.90 × 1.10, within the SOT753 limits. |
| 16 | NSR0320MW2T1G span and width agree at 2.50 × 1.25. Model height 1.11 exceeds the 1.00 maximum. Check polarity on MINI and flat-lead boards. |
| 18 | AP3602AKTR-G1 span and length agree at 2.80 × 2.90. Model height 1.55 exceeds the 1.45 maximum. |
| 19 | BME280 model is 2.50 square, 0.78 high. Use 0.93 ±0.07 for clearance. Keep the vent clear. |
| 21 | MBT3904DW1T1G spans 2.10 × 2.00 × 1.10. This matches the nominal span, body length and maximum height. |
| 22, 23 | ATSAMD21E18A-MU and DF40C-70DP-0.4V(51) have symbols and footprints. No studio or mat pair was available for scale review. |
| 24 | FT232RL-REEL spans 7.80 × 10.20 × 2.10. Model height exceeds the drawing maximum by 0.10. |
| 25, 28, 29, 34 | No studio and grid pair available. RKB2 switch force is a choice for the series. Review the centre pads on MAX98357A and CP2104, and the drain shape on DMG3415UFY4Q. |
| 26, 27 | CAT24C32 at 6.00 × 4.90 × 1.75 and PCA9685 at 6.40 × 9.70 × 1.10 agree with package spans, lengths and maximum heights. |
| 30 | PAM8302A measures 4.90 × 3.00 × 0.95, consistent with the 1.10 maximum height. |
| 31 | MBR0530 measures 3.80 × 1.60 × 1.26. Compare to the nominal 3.68 × 1.60 × 1.17 and check cathode orientation. |
| 32 | TB6612FNG generic SSOP spans 7.80 × 8.20 × 2.10. Toshiba specifies 7.60 span, 7.80 body length and 1.60 maximum height. Use Toshiba dimensions for clearance and check lands at 0.65 pitch. |
| 33 | ATSAMD21G18A spans 9.00 square with a model height of 1.10, below the 1.20 limit. |
| 35, 36, 41, 45 | SOT models span 2.80 × 2.90 × 1.55. Height exceeds the source maximum by 0.25 for 35 and 36 and by 0.10 for 41. For 45 it exceeds nominal by 0.35. |
| 37, 47 | Models measure 4.90 × 3.00 × 0.95 and 2.80 × 2.90 × 0.95. Heights are within limits. |
| 38, 39, 44, 49 | No studio and mat pair available. Check microphone aperture on 49. The matching pin layout does not imply matching sound port clearance. |
| 40 | The 7.00 square body agrees with the drawing. Model height 0.77 is below nominal 0.90. |
| 42, 46 | FT231XS-R measures 6.20 × 8.70 × 1.10 compared with 5.99 × 8.66 nominal and 1.753 maximum height. PCA9306DCUR measures 3.10 × 2.00 × 0.85 within limits. |
| 43 | Narrow SOIC measures 6.00 × 4.90 × 1.75. Wide SOIC measures 7.80 × 5.30 × 2.16 compared with 7.90 × 5.23 × 2.16. USON measures 3.00 × 1.98 × 0.55, 0.05 above maximum. Verify floating exposed pad. |
| 48 | LM66200DRLR measures 1.60 × 2.10 × 0.695. Model height exceeds the 0.60 maximum. |
| 50, 51 | Both models measure 2.10 × 2.00 × 1.10, consistent with lead spans and height limits. |
| 53 | AP2127 measures 2.80 × 2.90 × 1.55. Display height exceeds the package maximum of 1.45. |
| 54 | No studio and mat pair available. Check the ground pad size against the exact 44PW outline. |
| 55, 56 | MIC5225 measures 2.80 × 2.90 × 1.45 and PCF8523 measures 6.00 × 4.90 × 1.75. Both match the lead spans and height limits. |
| 57 | PMEG2020AEA,115 spans 2.50 × 1.25 × 1.11, 0.01 above the height limit. Review polarity and bent leads on all eight boards labelled SOD-323F. |
| 58 | TXB0104D measures 6.00 × 8.70 × 1.75, 0.05 longer than nominal. PWR measures 6.40 × 5.00 × 1.20, consistent with the drawing. |
| 59 | 74AHCT245PW,118 measures 6.40 × 6.50 × 1.20 and SN74AHCT245DBR measures 7.80 × 7.20 × 2.10. Each exceeds the drawing height by 0.10. No render available for the DHVQFN20 variant. |
| 60 | 74LVC4066D,112 measures 6.00 × 8.70 × 1.75, within the SOT108-1 limits. Check switch control connections individually against the 4066 symbol. |

Studio, mat and preview comparisons through rank 60 passed for available pairs. In-browser text bounds for all 64 parts built through rank 60 fit both drawer formats. Offline SVG rasterizers can substitute wider fonts.

