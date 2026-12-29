# Component intake, ranks 301–600

Start with [the ranked preparation guide](../../kicad_agents/RANKED_PREPARATION.md). From the repository root, run `python -B -X utf8 -m kicad_agents.ranked_intake` for the next pending entry or add `--summary` for coverage. The [SO8 draft](example_so8.yaml) shows how to prepare a standard IC with a reviewed STEP model.

Use [progress.csv](progress.csv) to look up a rank, catalogue ID, order code or mechanical review. [local_sources.csv](local_sources.csv) lists the saved evidence by reference with the original URL and SHA-256. [research_sources.csv](research_sources.csv) keeps unresolved leads and rejected drawings separate. These files document why a board match is in doubt. Paths in the indexes start at the electronics repository root.

- **Scene prepared** means the rank has a catalogue record and a recipe. Read the board review before substitution. A prepared part can have a different pin assignment, pad layout or voltage rating from a particular board. No rendered images or board assignments are implied.
- **Research** means an evidence gap or a conflict still prevents identification. Read [research.json](research.json) for the specific reason.
- **Pending** means the rank has no recorded decision.

[references.csv](references.csv) records the source boards and placements. [orders.json](orders.json) associates each prepared rank with one or more exact orders, their expected lettering and the supporting page. A suffix such as `b` separates variants. Several ranks can reference the same catalogue record.

## Reading the evidence

The catalogue uses the filename `datsheet.pdf`. Most primary documents live beside the part's `working.yaml`. See [evidence](evidence) for the capture records, supplemental PDFs, photos and any reused documents kept with this intake. Each reference has a JSON record with the URL and digest. The local index records the actual path, including exceptions.

- When the browser could only capture pages, the listing manifest identifies the saved pages individually. Reference 403 covers selected pages of a preliminary revision. Reference 446 covers all eight pages of revision A/2. References 334 and 491 include listing evidence. The display at 491 still needs a dimensioned drawing before a footprint can be approved.
- Some listing records predate a later PDF download. Use the indexed primary source for current evidence. Excluded and rejected drawings remain separate from accepted evidence.
- A product photo and a package drawing can support different details. Read the marking notes before using text from a cover illustration. Omit variable lot, serial, date and batch identifiers.

## Record a prepared part without rendering

Use [finish.py](finish.py) for a single exact order per rank with a local PDF. Run one writer from the electronics repository root. Keep the original guide and project repository unchanged.

1. Check the ledger for the exact order, earlier evidence and existing definitions. Read the board nets and physical pad layout. Two pads with one pin number still need two physical connections, as on [565](evidence/565/).
2. Save the browser capture metadata in `evidence/<rank>/datasheet.json` and the matching PDF beside the definition. Keep the listing, final PDF URL, physical page count and SHA-256. Inspect package and marking pages. Check the board photo independently. Record conflicts in `drawing_handoff.board_evidence` and any assembly hold in `drawing_handoff.assembly`. For example, [563](evidence/563/) shows PCF8575 in the photo while the schematic specifies PCF8575C.
3. Prepare the exact definition, CAD masters and reviewed recipe. Run `python -B -X utf8 action_generate.py --exact --check --filter <id>`. Check the literal, orientation and physical evidence page against the original. The following command reads the proposed literal and page from the recipe, so that readback alone does not verify what the manufacturer printed.
4. Run the command below with your rank and exact MPN. The example rechecks two existing entries. Add more `--part` arguments to share one scalar process. The default is a dry run that checks only the selected entries. For a new standard IC recipe, pass one `--part` and `--step-draft <file.yaml>` as described in the guide.

```powershell
python -B -X utf8 queue/301_600/finish.py --part 564 'PCT2075D,118' --part 565 PDS560-13
```

After reviewing the output, add `--record` to register the selected orders and rebuild the three CSV indexes once. The script checks existing CAD, geometry and evidence before writing. It uses `OOMP_DETAILED_RENDER_PYTHON` or the local render environment below. It produces no images or board assignments. New rows use the definition's board notes unless a queue review is already present.

Keep split orders, listing-only evidence, research holds, legacy reuse and changed decisions on the manual review path. Preserve rejected sources under `rejected_` names with their metadata. A new photo filename outside the known capture types needs an explicit index entry in [progress.py](progress.py). An unindexed attachment stops registration.

If interrupted after registration, rerun `progress.py` to reconstruct the indexes from `orders.json`. Each file is replaced separately. If the recipe was added before an interruption, rerun the same draft to finish registration. Check the PID in `finish.lock` and confirm the writer has exited before clearing an abandoned lock.

## Checking the intake

From the repository root in PowerShell, run the CAD check and the scalar scene check for the ranks being changed. The latter needs the project's render environment and does not render images. Omit the rank arguments to validate all recorded orders.

```powershell
python -B -X utf8 queue/301_600/check_cad.py 481 482 483 484
$env:OOMP_RENDER_BACKEND = "scalar"
tmp/intake_render_env/Scripts/python.exe -B -X utf8 queue/301_600/check_scenes.py 481 482 483 484
python -B -X utf8 queue/301_600/progress.py
```

The last command verifies source hashes and rebuilds the progress and source indexes. If it fails, compare the original capture, URL and document revision before replacing a file. Preserve the original input JSON and use the separate source audit only when the linked project checkout is available.
