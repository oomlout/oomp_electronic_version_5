# Next 300 component intake

[Progress by rank](progress.csv) · [Board references](references.csv) · [Original guide](oomp_next_300_full.json)

Each row in the guide is a research request. A catalogue part can be useful even when a historical BOM cannot establish who made the component. A prepared scene does **not** approve a substitution, change a board or confirm an assembly variant.

## Read a row

* **Pending** means the guide is indexed. **Research** means the reason for holding the rank appears under `board_review`. **Scene prepared** means a single order, source record, document and display recipe are linked. Check the board notes before using it.
* For the exact order, follow `catalogue_id` to `config/zcode_part_details/<catalogue_id>/working.yaml` and the adjacent `datsheet.pdf`. That filename is intentional. All paths here start at the electronics repository root.
* New downloads have a capture record in `queue/next_300/evidence/<rank>/`. Existing local evidence can be reused. The original rank 014 PDF has a circular cross-reference index. The local copy corrects the pointer and the verifier checks the exact difference.
* The display source is either a KiCad library path relative to the 3D model root or a drawing-based Python model in this repository. Find the recipe by catalogue ID in `source_file/display_render/recipes.json`. The same model, pose and marking evidence are intended for future studio and measuring-mat views.
* `marking` uses a slash between lines. See the recipe for the literal text. Blank means no text will be applied. Read `marking_notes` to distinguish a known blank surface from an unresolved legend. Never fill in missing lot, factory or date codes. Illustrative legends are unsuitable for identification.
* In `references.csv`, each key is a board and reference pair. A matching file hash establishes file identity only. `unchecked` means source comparison was incomplete. Assembly `unspecified` is not evidence of population. Preserve all unresolved references, exclusions and previous matches.

## Check without generating part images

Run these commands in PowerShell from the electronics root. The source audit reads the adjacent project checkout and rewrites only the local reference ledger. It can be skipped when checking scenes against the saved ledger.

```powershell
python -B -X utf8 queue/next_300/check_sources.py
python -B -X utf8 queue/next_300/progress.py
$env:OOMP_RENDER_BACKEND = "scalar"
tmp/intake_render_env/Scripts/python.exe -B -X utf8 queue/next_300/check_scenes.py
```

Pass one or more rank numbers to the last command to limit checks. Use the existing CAD environment with CadQuery, Mitsuba, the reviewed fonts and the pinned KiCad library. For a new definition run `python -B -X utf8 action_generate.py --filter <catalogue_id> --exact --check`. These checks do not replace visual review when images are eventually requested.

## Fit decisions

* Rank 001 uses the approved Samtec FTSH-105-01-L-D choice. The 0.508 mm holes in the old layouts are smaller than the nominal 0.574 mm square-pin diagonal. The new footprint follows the 0.71 mm Samtec drawing. Verify finished holes before assembly.
* Keep drawing-based display geometry separate from fabrication data. Check voltage, pin order, orientation, pad sizes, slots, mounting hardware and polarity against the actual board. Do not map by package name alone.
* Work one rank at a time. Read `ADDING_COMPONENTS.md` and `kicad_agents/ASTRA_PART_INTAKE.md` before extending the catalogue. Add an order to `check_scenes.py` only with evidence. Keep open research in `research.json`. Refresh the ledger after changes. Do not change the project checkout as part of this intake.
