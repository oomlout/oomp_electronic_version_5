# Terra CAD research with 20 agents

[Results and exact evidence requests](component_records/CAD_RELEASES.md) · [Checkpoint](TERRA_CAD_CHECKPOINT.md) · [Research](CAD_RESEARCH.md) · [Release rules](TERRA_CAD_RETRY.md)

The December post-B1 review is closed. All 143 decisions are saved. A held ID may be investigated for new evidence. It cannot be recorded again in that pass. Keep the batch digest, status, review markers and previous findings intact.

## Copy into a new goal

```text
/goal Work in C:\gh\oomp_electronic_version_5. Investigate the remaining held CAD entries with 20 research agents and one coordinator. Read kicad_agents/TERRA_CAD_SWARM.md and component_records/CAD_RELEASES.md under kicad_agents first, then follow CAD_RESEARCH.md and TERRA_CAD_RETRY.md there.

Run cad_review --verify and cad_batches --swarm 20 using python -B -X utf8 -m kicad_agents.<module>. Freeze the assignment once. Reuse existing work on resume. Launch 20 agents in waves within the runtime limit, one per nonempty shard. Keep a ledger. Each agent owns only its exact IDs and writes only in its own tmp/cad_swarm/agent_NN folder. No nested delegation. Continue through all shards without pausing after five. If a worker cannot run, finish that shard yourself.

Each worker should read the newest evidence and target the specific missing proof. Prioritise A1 purchase and wiring conflicts. Search local document contents and verified purchase records first. Check exact suffix, physical pages, revision, drawing orientation, pin functions, tolerances, lands, mask and assembly constraints. Send missing document requests to the coordinator for approved browser capture with provenance. Produce independent contact CSVs and isolated KiCad drafts when justified. Report only real advances, specific failed leads or exact owner decisions. Do not repeat the previous review as new evidence.

Coordinator alone validates and consolidates. Preserve IDs, approved partial assets, stock silk and confirmed DIP defaults. The previous pass is closed. Do not reset markers or overwrite held results. For held IDs prepare evidence and tested proposals for a separately authorised release pass. If there are genuinely pending rows follow the documented single-ID release or hold procedure with dry run, save and verification. Never guess an order or approve a manufacturing process. Preserve unrelated edits. No full builds, shared packaging, project repo edits, commits or pushes.

Update the Terra instructions and focused tests for repeatable improvements. Finish with full queue verification, retry and batch counts, exact IDs with new evidence, contact sheets for any new releases, outstanding decisions grouped by cause, and a checkpoint. Distinguish research, catalogue completion and board sign-off.
```

## Coordinator setup

Use PowerShell at the electronics root. Give the run a new local folder under `tmp/cad_swarm`. Reuse the same snapshot if resuming. Only the coordinator creates assignments, manages shared caches, uses the browser, imports files or changes catalogue data.

```powershell
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
python -B -X utf8 -m kicad_agents.cad_review --verify
if ($LASTEXITCODE) { throw 'Check live queue consistency' }
$run = 'tmp/cad_swarm/post_release_01'
$plan = "$run/assignment.json"
if (!(Test-Path -LiteralPath $plan)) {
    New-Item -ItemType Directory -Path $run -Force | Out-Null
    $json = python -B -X utf8 -m kicad_agents.cad_batches --swarm 20
    if ($LASTEXITCODE) { throw 'Reconcile the batch assignments' }
    $json | Set-Content -Encoding utf8 -LiteralPath $plan
}
$work = Get-Content -Raw -Encoding utf8 -LiteralPath $plan | ConvertFrom-Json
$work.counts
$work.research_only.psobject.Properties | ForEach-Object { "$($_.Name)  $($_.Value.Count)" }
```

No holds remain on 26 December. Do not dispatch workers on the old list. Skip empty groups. Check the live counts before dispatch. Groups preserve batch order. If the live queue changes, reconcile the existing assignment by exact ID. Never re-split a running assignment. Use a ledger with ID, worker, evidence path, outcome and next action. Checkpoint every five outcomes, then continue. Record the real concurrency and any local fallback.

Have the coordinator run `cad_research search` with exact order and drawing codes to build the shared PDF text cache. Share hits including physical pages with the workers. Search again when staged files arrive. An order CSV can be checked with `cad_batches --orders path.csv`. Record technical matches and conflicts only. A filename, an old project reference or a comparator does not identify the purchased variant.

## Worker instructions

Read the named shard under `research_only`. Use a new subfolder for this run under your own worker folder. Treat `action` as the original question. Read `evidence`, current source and the retained manifest before picking a lead. Skip any ID that is now complete. A missing supplier choice is an owner decision. Keep the other IDs moving.

```powershell
# Example for worker 4. Set $id to a single exact ID assigned to this worker.
$n = 4
$dir = 'tmp/cad_swarm/agent_04/followup_01'
New-Item -ItemType Directory -Path $dir -Force | Out-Null
python -B -X utf8 -m kicad_agents.cad_batches --id $id
python -B -X utf8 -m kicad_agents.cad_research find --id $id
# Set $pdf and replace the example physical pages with the relevant ones.
python -B -X utf8 -m kicad_agents.cad_research inspect $pdf --pages 2 8 --output-dir "$dir/$id/pages"
# Only for an evidence-backed draft and independent drawing-derived CSV.
python -B -X utf8 -m kicad_agents.cad_custom $id --preview "$dir/$id.yaml" --worker $n
python -B -X utf8 -m kicad_agents.cad_measure pads --id $id --draft "$dir/$id.yaml" --contacts "$dir/$id.csv" --map --worker $n
```

Use CSV header `number,name,type,pads`. Count numbered physical lands per symbol pin. Distinguish separate pins on a shared net, repeated physical lands under one number, board anchors and unnumbered apertures. Check top versus bottom once, mating versus insertion view, pressed versus resting states, shell nets, keying, pitch tolerances and maximum tails. A six-pin MQ sensor is not necessarily MQ-6. Check live pins before repeating old conflicts such as Xinglight.

Write a UTF-8 JSON object in `holds.json` with each unresolved exact ID as a key. Give one line per value with manufacturer, order, document ID, revision, physical page, SHA-256 where available, measurements, remaining issue and next check. Include a concrete failed lead if no new document was found. No duplicate keys, history, pass markers or invented evidence. Omit the file if empty. Keep promising release proposals in separate notes with drawing crops, paths, hashes, draft and independent CSV. Return a per-ID inventory, including unchanged holds. No worker uses `--write`, `--save` or imports evidence.

## Coordinator checks

1. Reconcile the returned inventory against every exact ID in the frozen assignment, including release proposals. Reject overlaps and missing IDs. Inspect each cited page yourself. Follow [browser staging and import](CAD_RESEARCH.md#3-capture-a-missing-drawing-in-the-browser). If a manufacturer denies access, try a document linked by the exact authorised supplier listing in Chrome. Verify the PDF on disk and preserve its provenance. Check older addenda for exact suffixes. The TI APWRG4 row was in a file named for a different option.
2. Run `python -B -X utf8 -m kicad_agents.cad_handoff @reports` with an array of nonempty JSON report paths for this run. This checks duplicate keys, overlaps and membership. The output classifies pending IDs only for recording. **ready** means evidence was submitted. It grants no approval. **already_recorded** includes held rows. Keep their follow-up evidence in the report until a separately authorised pass has its own guarded recorder.
3. Only for a still pending ID, use the hold procedure below or the [release procedure](TERRA_CAD_POST_B1.md#record-once-and-continue). The dry-run token binds one proposed hold to its source, evidence and queue row. Review the text before confirming. Stop a conflicting write and reread the live state. Never loop over confirmations without individual review.

```powershell
$draft = python -B -X utf8 -m kicad_agents.cad_handoff @reports --hold $id | ConvertFrom-Json
if ($LASTEXITCODE -or !$draft.token) { throw 'Check ID, evidence and state' }
$draft.evidence
# After checking this specific hold
python -B -X utf8 -m kicad_agents.cad_handoff @reports --hold $id --confirm $draft.token
if ($LASTEXITCODE) { throw 'Reconcile before continuing' }
python -B -X utf8 -m kicad_agents.cad_review --retry --part $id --verify
```

## Lessons from the six releases

* Additive definitions use `config/zcode_part_details/<id>/working.yaml` and `zcode_part_details.check_reviewed_intake`. Check manufacturer, order, supplier identifiers, pin roles, reviewed masters and assembly note. For legacy entries check the exact order in `working_oomp_populate_kicad_reviewed.py`. Keep unapproved selections blank and project fallback disabled.
* For a documented rectangular mask opening smaller than the copper in both axes, use `thermal.mask_opening: [2.6, 3.1]` as in TPS5430DDAR. Do not combine it with `thermal.mask_margin`. The helper emits one numbered copper pad plus a centred mask-only rectangle. Coverage uses the exposed rectangle. Add `--ep 9` to the measurement and inspect the actual KiCad copper, mask and paste plots individually. A 100% ratio here covers only the opening. Board thermal planes, vias, fill, isolation and process sign-off remain separate.
* For a permitted release, build only the changed ID twice and compare hashes. Check native plots and the emitted symbol and footprint against the independent CSV using `cad_measure pads --file ... --symbol-file ... --contacts ...`. Inspect the README body as well as its file list. Use `readme_action.regenerate_readmes(part_ids={key}, output_names={'README.md'})` before refreshing its web manifest. Keep imported PDFs in the correct source route.
* Finish with the [post-B1 checks](TERRA_CAD_POST_B1.md#record-once-and-continue). Include `test_cad_handoff.py` and `test_post_b1_cad.py` in the focused suite. Report exact IDs with genuinely new proof, proposals still awaiting approval, owner questions and any remaining unassigned work.
