# Terra CAD research and draft footprints

For multiple agents use the [20-worker workflow](TERRA_CAD_SWARM.md). Run shared text searches once through the coordinator. Isolate page renders with `inspect --output-dir` and use `--worker 1` through `--worker 20` with draft previews and pad maps. Check the [latest findings](component_records/CAD_POST_B1_RESULTS.md) before repeating a search.

For the remaining blocked reviews see [post-B1 commands](TERRA_CAD_POST_B1.md) for searching PDF contents, checking order evidence, measuring finished holes and stencil apertures, numbered pad maps, electrical comparison and resumable recording.

Use from the electronics repository root. [Batch list](TERRA_CAD_BLOCKER_BATCHES.md) · [Retry guide](TERRA_CAD_RETRY.md) · [Draft example](examples/cad_draft.yaml)

The search, inspection, staging and draft preview commands leave the catalogue and review queue unchanged. Import writes component evidence. Only run it for an authorised ID after inspecting the document. A blocked ID stays blocked until a separate review changes it.

## 1. Find existing evidence

Install missing packages with `python -m pip install -r requirements-cad-research.txt`. Use installed Chrome for the browser fallback and KiCad CLI for draft previews. On Windows use UTF-8 for the PowerShell pipeline.

```powershell
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$rows = python -B -X utf8 -m kicad_agents.cad_research find --batch B1 | ConvertFrom-Json
if ($LASTEXITCODE) { throw 'Evidence search failed' }
$rows | Select-Object id,status,mpn,action
$rows[0].candidates.copies
$rows[0].issues
$id = $rows[0].id
python -B -X utf8 -m kicad_agents.cad_review --retry --part $id
```

Replace B1 with the assigned batch. Use `find --id $id` for one review row, or `find --all-blocked` for a fresh inventory. Read the current status and newest result evidence first. Batch assignments describe a snapshot. Preserve later reviews.

The search checks the exact source paths, the queue PDF field, PDF references in current and previous evidence, Downloads, source_file, shared parts_source folders, tmp/terra_cad/sheets and staged captures. Add `--downloads <folder>` for a relocated Downloads folder, `--sheet-dir <folder>` for another cache or `--match <token>` for a drawing code. Names and truncated MPN stems are leads only. Identical files are grouped by SHA-256 and retain their individual paths. Inspect issues even when another candidate opens. A blank result can mean an opaque filename, an image scan or a missing file.

## 2. Inspect the actual drawing

For the first B1 item this example locates the TPS62000 land drawing. Inspect a path before selecting it. Substitute the appropriate pages and search terms for other parts.

```powershell
$pdf = 'tmp/terra_cad/sheets/ti_tps62000.pdf'
python -B -X utf8 -m kicad_agents.cad_research inspect $pdf --find 'land pattern' --find 'DGS'
$inspection = python -B -X utf8 -m kicad_agents.cad_research inspect $pdf --pages 29 30 | ConvertFrom-Json
if ($LASTEXITCODE) { throw 'Check the PDF and physical page numbers' }
$inspection.rendered_pages
$inspection.sha256
```

Open the returned PNGs. Pages are one-based physical PDF pages. Record printed page numbers separately when different. Pages without extractable text are listed under `no_text_pages`. Examine those visually. Verify the manufacturer, exact suffix, pin table, view direction, drawing revision, tolerances and PCB land drawing. A package outline alone rarely establishes a land pattern. Record uncertain items explicitly.

### Drawing checks for B1

| Item | Physical PDF pages | What to check |
|---|---|---|
| TPS62000 | 29–31 | DGS body, 1.45 × 0.30 mm lands on 4.40 mm row centres, mask and stencil |
| ADXL345 | 35–36 | Fig 59 land dimensions and Fig 60 pin-one corner |
| BMP388 | 49 | Fig 26 bottom view, pad orientation and pin-one corner. Mirror once |
| L86-M33 | 43–44 | Fig 26 component underside and Fig 27 recommended footprint. Check row centres separately from the body width |
| JST BM16B | 1 and 3 | Use the top-entry PCB layout and verify the 16-position ordering row and two solder anchors |

**L86-M33 correction.** Fig 27 shows a 13.00 mm gap between the inner land edges and a 2.50 mm land length. This implies 15.50 mm between pad centres. The 16.00 mm dimension spans the module outline. Recheck the actual drawing and numbered orientation before a selection. The old review prose described 16 mm as row spacing.

## 3. Capture a missing drawing in the browser

Use the in-app browser first. Open the exact product page, verify the drawing link and use Download or Save As. Check that a complete PDF exists on disk. Use the approved isolated Chrome fallback if the in-app tool cannot download. Set `$url` to the verified HTTPS link to the actual PDF. A supplier product page or guessed link is insufficient.

```powershell
python -B -X utf8 -m kicad_agents.browser_research_agent check-browser
if ($LASTEXITCODE) { throw 'Check Chrome, Selenium and the installed browser driver' }
$pdf = python -B -X utf8 -m kicad_agents.browser_research_agent stage-datasheet --source-url $url
if ($LASTEXITCODE) { throw 'Record the browser error for this URL and continue other IDs' }
python -B -X utf8 -m kicad_agents.cad_research inspect $pdf --find 'package'
```

The self-test downloads a local PDF with Chrome and compares its hash. A supplier may still deny access. Staging keeps the drawing and capture record under `tmp/cad_research/<sha256>/`. Repeat step 2 with the new file and appropriate pages. Confirm that the source URL and hash belong to this copy. Capture failures, HTML, incomplete PDFs, repaired files, locked documents and mismatched hashes require investigation. Record the exact URL and failure. Try an official manufacturer document or an authorised distributor link. Never substitute a direct HTTP script, bypass a challenge or claim a download on the strength of an open tab.

## 4. Import approved evidence only

For a manual browser save, set `$pdf` to that local PDF, `$url` to its actual source and repeat the inspection. For a cached file without reliable provenance, locate a documented original browser capture or recapture it. Keep the previous evidence while confirming revisions. Preserve the existing shared owner if it already supplies the correct sheet.

```powershell
if (-not $inspection.sha256) { throw 'Inspect the selected file before import' }
python -B -X utf8 -m kicad_agents.browser_research_agent import-datasheet $id $pdf --source-url $url --sha256 $inspection.sha256
if ($LASTEXITCODE) { throw 'Check the existing sheet and provenance before proceeding' }
Get-Content "parts_source/$id/datasheet_source.yaml"
```

Check the resulting hash, URL and filename. Keep the same original capture metadata on repeat imports. Use `--replace` only for a reviewed replacement. For ordinary populate definitions follow [ADDING_COMPONENTS.md](../ADDING_COMPONENTS.md) for the correct file-copy source. Never use temporary files directly in a production definition. Record the evidence, unresolved questions and specific next check. A valid PDF does not approve CAD.

## 5. Test an isolated footprint

```powershell
python -B -X utf8 -m kicad_agents.cad_custom draft_example --preview kicad_agents/examples/cad_draft.yaml
```

Open the SVG printed by KiCad. Copy the [synthetic YAML](examples/cad_draft.yaml) into tmp for a new draft. Replace the ID, citation, pins and geometry. Use `python -B -X utf8 -m kicad_agents.cad_custom $id --preview $draft` with that path. The ID must match. Output stays in `tmp/cad_research/previews/`. No registration or library generation is required. Never register the training example.

| YAML field | Behaviour |
|---|---|
| `view: bottom` | Reflect X once for all coordinates. Use top for an already component-side layout. Y increases downwards. |
| `pin_one: {layer: F.Fab, dot: [-1, -1, 0.4]}` | Filled dot at X, Y with outer diameter in mm. Use F.Fab inside the body or F.SilkS outside. Pad 1 must be uniquely nearest. Silk requires over 0.20 mm clearance from pad and hole bounds. Check actual mask expansion separately. |
| `[1, 2.25, -1, 2.5, 1, oval]` | Numbered oblong SMD land. Axes must differ. Radius is half the smaller dimension. Keep exposed pads rectangular. |
| `anchors: [[0, 2.5, 1.2, 1.8]]` | Unnumbered rectangular front copper with mask and paste. For isolated mechanical solder joints only. Give electrical shields and grounded tabs real pad numbers. |

All geometry uses millimetres. Existing five-value SMD pads, seven-value drill rows, NPTH, slots and explicit thermal paste windows retain their semantics. Anchors count towards courtyard and overlap checks but have no electrical pins. Review electrical types, tolerances, assembly and final PCB clearance independently. Use the [full review procedure](TERRA_CAD_RETRY.md) before any release.
