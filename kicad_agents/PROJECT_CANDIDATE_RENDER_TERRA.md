# Project candidates · marked studio and mat views

Use this goal for the 26 December 2026 electronics intake. The [marking register](../queue/project_candidates_2026_12_26/markings.yaml) has one row per exact order. The [photo notes](../queue/project_candidates_2026_12_26/photo_markings.md) link to individual distributor samples. Run from the electronics repository root.

```text
/goal Produce and verify the studio and 1 mm measuring mat images for the 285 exact orders in queue/project_candidates_2026_12_26/markings.yaml. Read kicad_agents/PROJECT_CANDIDATE_RENDER_TERRA.md, ASTRA_PART_INTAKE.md and the scale and mat sections of DISPLAY_RENDER_TERRA_RUNBOOK.md in kicad_agents. Stay inside this electronics batch. No project edits, full catalogue builds, shared packaging, commits or pushes.

Run the batch verify.py first. Work serially by exact ID. Start with provisional views that have a ready recipe, then all other ready recipes and definitions, then handoffs. Revisit built rows with provisional views. Preserve already verified detailed pairs. Never count a scene label or a placeholder as package lettering. Use the exact package and source. Preserve leading zeroes, case, line breaks, polarity, bars, pin indicators and clear apertures. Do not invent logos, lot codes, date codes or serials. Hold unresolved text and continue. Use the in-app browser for additional evidence and accept all cookies when prompted. If unavailable, record the specific gap and proceed offline.

Use the exact commands and checks in the guide. Inspect both full images and thumbnails. Confirm package text on the body, mat scale, source hashes and the public page selection. Keep a resumable per-ID review log with the evidence, checks and any blockers. Continue automatically between groups of up to five until every ID is reviewed or held with a reason. Finish with totals and contact sheets for newly reviewed pairs.
```

## Reading the register

Join by `id`. Several ranks have multiple packages. A matched row shares its owner's ID. The 22 candidate groups without exact orders are outside this render pass. The batch worker skips built rows and can produce placeholders, so it cannot perform this review by itself.

| Route | Action |
| --- | --- |
| `recipe` | Check the exact entry in `source_file/display_render/recipes.json`. It has pinned STEP and evidence hashes. |
| `definition` | Use the existing `package_marking` in `config/zcode_part_details/<id>/working.yaml` through the intake adapter. |
| `handoff` | Read the note and source first. Check the geometry, materials and marking placement before adding a compatible recipe. A note alone cannot print a marking. |
| `hold` | The value is null. Seek exact evidence and record it before rendering. Keep an explicit hold if it remains unresolved. |

An empty string means leave the top text clear. `unmarked` follows a manufacturer rule. `omit_fields` excludes variable or underside information. `observed_blank` describes one sample. `plain_illustration` is a conservative display choice for hardware and small passives. Retain the distinction when reporting results. Read the original evidence notes for `existing` and `existing_blank` entries.

For `documented` codes read the cited PDF page, counting from one in the local `datsheet.pdf` unless another path is given. Check `evidence.csv` for URLs and hashes. `observed` is a sample transcription and may include just a readable prefix. `illustrative` is inferred. Preserve those qualifications in appearance notes. Do not copy a mark from a near match. The original manufacturer's page or photo takes priority over an inferred code.

* Rank 2 needs a line under QT only. Rank 179 requires a line **above** 50. Hold it if the renderer cannot express that.
* For ranks 58 (PW variant) and 96 check the installed TSSOP-14 STEP against the drawing. The local file differed from the existing recipe hash at review. Inspect geometry and colours before pinning a new version for these IDs.
* For rank 224 keep all three characters in `012`. For rank 216 use `CH340G` and retain the pin 1 indicator.
* Do not cover the BME280 vent with its U. Protect the optical face of the VL53L0X. For rank 204 omit variable production information.

## Run one exact order

Set `$id` to one full register ID. Use a single worker. Make sure no other batch process is running. Run each command separately and check its exit status.

For a new component, perform the definition check and normal population before
installing staged images into `parts/<id>/data/display_render`. An otherwise
empty `parts/<id>` directory with only renders has no `working.yaml` ownership
record: the definition check will correctly stop with “belongs to another
source”. Do not create that directory ahead of population. If this has already
happened, preserve the staged files, verify the render manifest ID and the
exact component definition, and restore source ownership before retrying; do
not bypass the ownership check or overwrite an existing `working.yaml`.

```powershell
$env:OOMP_RENDER_BACKEND = 'scalar'
$env:OOMP_DETAILED_RENDER_PYTHON = (Resolve-Path 'tmp/intake_render_env/Scripts/python.exe').Path
python -B -X utf8 queue/project_candidates_2026_12_26/verify.py
python -B -X utf8 action_generate.py --filter $id --exact --check
# Central recipe only
& $env:OOMP_DETAILED_RENDER_PYTHON -B -X utf8 -m kicad_agents.display_render $id --check
# After reviewing the definition and display recipe
python -B -X utf8 action_make_all.py --part $id --defer-kicad-package --defer-navigation
```

For newly built detailed views with matching KiCad data, also inspect the
[tabletop pinout](PINOUT_RENDER.md) and check the third website thumbnail.
Preserve the existing review status of earlier pairs.

Compare `parts/<id>/data/display_render/manifest.json` → `marking.text` and `mat_manifest.json` → `marking` to the register. Check that the mat is current for that studio manifest. If a detailed studio view exists but its mat is absent or stale, run `python -B -X utf8 -m kicad_agents.mat_render_action --part $id` and republish only that part. Keep provisional files until their replacements pass. Check that the README leads with the detailed mat and links to the studio close-up, and that web.yaml selects the matching mat thumbnail.

Inspect the actual surfaces in both views, including multiline spacing and visible fine strokes. Measure against the 1 mm grid and the independent package drawing. Log source, dimensions, views, page selection and any remaining limitation. A successful build alone proves neither legibility nor physical scale.

