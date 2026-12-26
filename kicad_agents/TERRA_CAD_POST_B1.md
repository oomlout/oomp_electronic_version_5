# Terra CAD handoff after B1

**Closed 25 December 2026.** All 143 reviews are saved. Start with the [next research goal](TERRA_CAD_SWARM.md) and [latest evidence](component_records/CAD_RELEASES.md). The original goal below is historical. The recording commands apply only to pending rows.

[Batch findings](TERRA_CAD_BLOCKER_BATCHES.md) · [B1 evidence](component_records/CAD_B1_RECHECK.md) · [Research](CAD_RESEARCH.md) · [Release procedure](TERRA_CAD_RETRY.md) · [Review checks](TERRA_CAD_REVIEW.md)

B1 finished with five completions. The post-B1 pass covers the other 143 IDs across 23 batches. The live queue owns all outcomes. No need to edit the queue to start. Use one writer.

## Copy into a new Terra chat

```text
/goal Work through the remaining CAD blocker batches in C:\gh\oomp_electronic_version_5. This authorises one post-B1 review of the 143 scoped IDs. Aim for verified production CAD whenever the evidence permits. Preserve all existing approvals.

Read kicad_agents/TERRA_CAD_POST_B1.md in full and follow its commands. Read CAD_RESEARCH.md, TERRA_CAD_RETRY.md, TERRA_CAD_REVIEW.md, the newest TERRA_CAD_CHECKPOINT.md entries and the relevant sections of TERRA_CAD_BLOCKER_BATCHES.md in that directory. Follow ADDING_COMPONENTS.md for evidence and intake.

On startup, resume and after compaction reconcile unfinished edits and commands. Use one writer. Run python -B -X utf8 -m kicad_agents.cad_batches --next 1. This is a separate pass. The earlier zero-open result and five-part stop are historical. Keep going until the unfiltered cad_batches pending count reaches zero. Every five saves checkpoint and give a progress update, then continue immediately.

For each exact ID check the dossier, source, retained assets, existing decisions and latest evidence. Search local filenames AND page contents. Verify actual physical pages, view direction, order, revision and pin table. Use only approved browser workflows for missing documents. Preserve provenance. Use cad_measure and isolated cad_custom previews as applicable. Resolve all independent issues. Check electrical roles, polarity, numbering, contact multiplicities, geometry, mask, stencil and assembly conditions. Keep confirmed DIP defaults and stock silk. No fallback or guessed equivalence.

Where justified, implement reviewed masters and exact guards with negative tests. Rebuild changed IDs twice, compare outputs, inspect the actual KiCad previews and refresh local file tables. Follow release checks. For unresolved parts keep restrictions and retained selections, specify the new finding, exact missing evidence and next check. Do not guess an order, redesign a product identity, approve an assembly process or change canonical IDs. A missing drawing or owner decision on one part must not pause the rest.

Use cad_retry --recheck-batch with the specific assigned batch. Dry-run each outcome then save and verify it. Never bulk-edit statuses. Immediately fetch the next pending ID. Stop early only on user request or a genuine run-wide blocker. Preserve unrelated changes. No whole-catalogue generation, shared packaging, separate project changes, commits or pushes.

Finish with cad_review --verify, cad_review --retry, cad_batches, focused tests and an updated checkpoint. Report outcomes per batch, contact sheets for new releases, and a grouped list of remaining evidence or owner decisions with exact IDs. Distinguish catalogue consistency from fabrication approval.
```

## Run the pass

Use the commands from the electronics root in PowerShell. The batch CSV provides the assignment. Membership and order within each batch are checked against a fixed digest. The recorder also checks the 178-ID retry list. B1 and all earlier completions stay outside this pass.

```powershell
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
python -B -X utf8 -m kicad_agents.cad_batches
$work = python -B -X utf8 -m kicad_agents.cad_batches --next 1 | ConvertFrom-Json
if ($LASTEXITCODE -or $null -eq $work.counts) { throw 'Reconcile the queue before proceeding' }
$work.counts
if ($work.counts.pending -gt 0) {
    $id = $work.next[0].id
    $batch = $work.next[0].batch
    python -B -X utf8 -m kicad_agents.cad_batches --id $id
    python -B -X utf8 -m kicad_agents.cad_review --retry --part $id
    python -B -X utf8 -m kicad_agents.cad_research find --id $id
}
```

- **Pending** means the live status is blocked and the current pass has no saved review. A dry run leaves this count unchanged.
- **Held** means Terra saved fresh evidence and the part remains blocked. It is skipped on restart. Saved reviews include a pass marker and retain the prior evidence in the same queue write.
- **Complete and other outcomes** use live status. Reconcile any unexpected status or changed assignment. Never reset the pass marker or edit the batch list to repeat a review.
- Use `--batch D3` for a scoped query. Always check the unfiltered count before stopping. If a save is interrupted, check the live row and pending count before repeating it.

## Tools by batch

| Groups | First check | Evidence needed before release |
|---|---|---|
| B2, B3 | Measure stock and proposed EP variants separately. Inspect paste coverage, windows, web, mask, thickness, via treatment and net. | Exact package, pin table, EP mapping and acceptable assembly recipe. Never assume via fill or thermal performance. |
| C1, C2, C3 | Search pages for order code and drawing identifiers. Compare stock and approved variants. | Exact formed leads, optics, pin functions, isolation and tolerances as applicable. Retain MMDT3906DW's approved machine footprint. |
| D1–D5 | Check numbered pad map, contact counts, slot fit and maximum tail. | Component side versus mating face, key, shell, common nets, locating features, board edge and access. Verify every family size. |
| E1–E4 | Check bore and slot clearance with actual bounds. | Confirm rest state, polarity, lead form, thermal or service clearance. A relay bottom view needs one reflection. |
| A1–A3 | Compare live source, IDs, purchase records and references. | Resolve conflicting identity and wiring before release. Separate any necessary rename or purchasing decision. Flag A1 risks before purchasing. |
| F1–F3, G1–G3 | Match exact local order or BOM evidence when supplied. | Exact suffix or established standard, orientation and package. An unexplained generic entry stays restricted. |

### Evidence search

```powershell
$hits = python -B -X utf8 -m kicad_agents.cad_research search DG419 TSOP4836 82459 | ConvertFrom-Json
$hits.matches | Format-List
$hits.issues
```

Search checks normalized ASCII letters and digits, accepts multiple terms, and returns physical page numbers for any hit. It indexes repository PDF text under `tmp/cad_research/text-v1` by file hash. The first scan takes longer. Personal Downloads are excluded from page search by default. Filename search still checks Downloads. Search is a lead. Inspect original pages, check suffix and provenance, and use the [capture workflow](CAD_RESEARCH.md) where needed. Scans and drawings without text need visual inspection. A damaged PDF must be recaptured. For example, check the C7243 download carefully.

The initial run located DG419 in `tmp/terra_cad/sheets/j88.pdf`, TSOP4836 in `j532.pdf`, EPM1270 in `j363.pdf`, IR2136 in `j375.pdf`, TLP701 in `j466.pdf` and TLP350 in `j467.pdf`. A device family sheet can still lack the necessary land pattern or order table.

For a supplied UTF-8 comma-separated BOM use `python -B -X utf8 -m kicad_agents.cad_batches --orders $csvPath`. Recognized headers include `id` or `oomp_id`, `mpn` and `lcsc`. Output gives file line, matching fields and conflicting fields. Matching ignores case and surrounding whitespace, retaining punctuation and suffixes. Check the original row and revision. Keep private purchasing details local. Record only necessary technical evidence. Use `cad_batches --requests` to obtain remaining questions with IDs and newest evidence, optionally filtered by batch.

### Geometry and electrical checks

```powershell
$m = python -B -X utf8 -m kicad_agents.cad_measure pads --master Package_SO:TI_SO-PowerPAD-8_ThermalVias --ep 9 --map | ConvertFrom-Json
$m.stencil
$m.pads | Format-Table number,kind,xy,size,drill,layers
$m.map
python -B -X utf8 -m kicad_agents.cad_measure bore --hole 0.70 0.70 --lead 0.60 0.60 --offset 0
python -B -X utf8 -m kicad_agents.cad_measure overlap --land 0.30 0.90 --lead 0.20 0.30 --offset 0.15 0.10
```

- **Pads** accepts a library master, `--file path.kicad_mod` or `--draft draft.yaml --id exact_id`. Open the numbered SVG from `--map`. It shows nominal pad geometry, including separate paste-only openings. Overlapping contacts can obscure labels. Inspect the KiCad plot too. Use `--span 1 2` for the signed X and Y displacement from one uniquely numbered pad to another. Check that input drawing axes and final positions agree.
- **Stencil** uses a rectangular front EP with a mask layer or a single centred rectangular mask opening strictly inside a copper-only EP. In the latter case coverage uses the smaller opening. It reports EP copper separately, corrects for rounded aperture area, gives a conservative bounding-box web and flags possible drills under paste. Multiple mask-bearing EP lands or paste overrides need manual plotting. Confirm mask openings, board rules, stencil thickness and net separately. The stock TI PowerPAD example has eight drills and four possible intersections. A 100% ratio alone cannot approve it.
- **Bore** uses minimum finished X/Y dimensions after plating and tolerance, maximum rectangular lead X/Y or one round diameter, and maximum relative radial displacement including pitch stack-up. Equal hole axes give a circle. Unequal axes give a round-ended slot. Margin must be positive even before any additional assembly allowance. Use documented bounds. Missing tolerances stay unresolved.
- **Overlap** uses minimum rectangular land and contact sizes and maximum absolute centre offsets along X/Y, including nominal misalignment and positional errors. Do not use bounding boxes as guaranteed contact on rounded lands. Check toe, heel, fillet, adjacent pads and mask separately. The numbers above are demonstrations.

### New thermal draft and reference pins

```powershell
$demo = 'kicad_agents/examples/cad_thermal_draft.yaml'
python -B -X utf8 -m kicad_agents.cad_custom thermal_draft --preview $demo
python -B -X utf8 -m kicad_agents.cad_measure pads --draft $demo --id thermal_draft --contacts kicad_agents/examples/cad_thermal_contacts.csv --ep 3 --map
```

The [synthetic draft](examples/cad_thermal_draft.yaml) has rounded perimeter lands, rectangular exposed copper and a separate `thermal.mask_margin`. A paste window can use `[x, y, width, height, corner_radius]` or omit radius for square corners. Enter actual calculated percentage including rounding. The example gives 59.5708%. Never register training examples.

Create a [reference CSV](examples/cad_thermal_contacts.csv) independently from the manufacturer pin table. Use exact KiCad number after documented remaps, expected label, electrical type and physical numbered pad count. Check pad zero mappings, common terminals, shared contacts and drilled thermal pads individually. Exclude isolated unnumbered mechanical features from the CSV and inspect them visually. Use `--contacts $csvPath` with a combined draft, `--symbol Library:Name` or `--symbol-file $singleSymbolLibrary`. Differences give exit code 1. Do not derive expected values from generated outputs. Alternate units or repeated symbol pins require manual review.

## Record once and continue

Follow the [generation and approval procedure](TERRA_CAD_RETRY.md#evidence-and-generation) for the exact ID. Use the post-B1 commands below in place of the open-only recorder example. Set `$outcome` and `$evidence` for each ID. Include citation, actual measurements, pin checks, assembly constraints, tests and unresolved issues as applicable. A blocked result must preserve the retained selections. Keep the same session variables only for this ID.

```powershell
python -B -X utf8 -m kicad_agents.cad_retry $id $outcome $evidence --recheck-batch $batch
if ($LASTEXITCODE) { throw 'Resolve dry-run errors before saving' }
python -B -X utf8 -m kicad_agents.cad_retry $id $outcome $evidence --recheck-batch $batch --save
if ($LASTEXITCODE) { throw 'Reread live queue and reconcile' }
python -B -X utf8 -m kicad_agents.cad_review --retry --part $id --verify
if ($LASTEXITCODE) { throw 'Investigate verification errors' }
python -B -X utf8 -m kicad_agents.cad_batches --next 1
```

After five results checkpoint and continue. At zero pending run the full consistency checks and report remaining holds.

```powershell
python -B -X utf8 -m kicad_agents.cad_review --verify
python -B -X utf8 -m kicad_agents.cad_review --retry
python -B -X utf8 -m kicad_agents.cad_batches
python -B tools/run_component_tests.py -q kicad_agents/tests/test_cad_batches.py kicad_agents/tests/test_cad_measure.py kicad_agents/tests/test_cad_research.py kicad_agents/tests/test_cad_drafts.py kicad_agents/tests/test_cad_retry.py kicad_agents/tests/test_b1_cad.py
```
