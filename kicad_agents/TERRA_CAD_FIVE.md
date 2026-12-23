# Terra trial for five CAD decisions

Work in the electronics checkout. Read [current rules](TERRA_CAD_REVIEW.md) and the newest [checkpoint](TERRA_CAD_CHECKPOINT.md). This is a five-ID dry run. Use temporary directories. Keep the live queue, decision files, catalogue, shared package and project checkout unchanged. Do not run Make All, commit or push.

## Run the trial

From the electronics root in PowerShell, run the following. The first command rebuilds five IDs in temporary directories. The five test cases include a simulated promotion and a temporary package containing just the approved TL431 footprints. The loop checks the live versions separately.

```powershell
python -B tools/run_component_tests.py -v -rs kicad_agents/tests/test_cad_decisions.py -k "not all_local_masters"
if ($LASTEXITCODE -ne 0) { throw 'Five-part rebuild failed' }

$ids = @(
  'electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr',
  'mechanical_mounting_hole_3_302_mm_round_plated',
  'mechanical_mounting_hole_1_mm_x_2_mm_slot_unplated',
  'electronic_prototyping_breadboard_170_point_white_color',
  'electronic_ic_power_management_shunt_regulator_soic_8_texas_instruments_tl431cdr'
)
foreach ($id in $ids) {
  python -B -X utf8 -m kicad_agents.cad_review --part $id --verify
  if ($LASTEXITCODE -ne 0) { throw "Live verification failed for $id" }
}
```

A skip is inconclusive. Record the exact error if the installed KiCad libraries are unavailable. Use the current queue and `parts/<id>/data/kicad/manifest.json` for each ID. Check actual files and manufacturer evidence as well as test results.

| Part | Expected live result | Independent check |
|---|---|---|
| TI NE555DR | Open, awaiting re-ingestion. The temporary promotion should produce a complete set. | Use the [TI datasheet](https://www.ti.com/lit/ds/symlink/ne555.pdf) and the D0008A drawing. Match 1 GND, 2 TRIG, 3 OUT, 4 active-low RESET, 5 CONT, 6 THRES, 7 DISCH and 8 VCC. Compare pad centres, sizes, pitch, orientation and courtyard with the installed SOIC-8 master. Accept the default ink. Report any separate issue and the actual hand-solder availability. |
| 3.302 mm plated round | Complete | Check pad 1, 3.302 mm circular drill and 4.302 mm copper diameter. Inspect the [sheet](../parts/mechanical_mounting_hole_3_302_mm_round_plated/data/kicad/contact_sheet.png). |
| 1 × 2 mm unplated slot | Complete | Check vertical X 1, Y 2 mm oval drill, no pad number, no connected copper and no symbol pin. Inspect the [sheet](../parts/mechanical_mounting_hole_1_mm_x_2_mm_slot_unplated/data/kicad/contact_sheet.png). |
| 170-point white breadboard | `not_applicable` | Check the explicit reason, false PCB flag, empty asset list and absence of footprint files. The negative test must reject the altered identity. |
| TI TL431CDR | `partial_approved` | Confirm the two approved footprints, no symbol or guessed grouped pins, and a current library check. The negative test must return to review after a simulated approval hash mismatch. |

Finish with one result per ID, the relevant measurements, evidence sources and any residual issues. Distinguish the simulated NE555DR build from its live pending state. Give a recommendation on starting re-ingestion. Stop after these five.
