# Make All repair plan for Terra

**Goal** — Repair the incomplete builds from 15 December 2026, fix the reporting that hid them, and prove the fixes with focused tests. Work only in `C:\gh\oomp_electronic_version_5`. This is an implementation brief. At handoff the investigation is complete and the repairs are still open.

## Baseline and scope

The [full log](../logs/action_make_all/2026-12-15_09-43-03_547571.log) ran from 09:43 to 13:54 and ended with exit code 0. Of 3,208 parts that ran modes, 3,157 wrote a website manifest. The other 51 match the 51 distinct stopped folders. [errors_during_run.txt](../report/errors_during_run.txt) captured only 19 of those failures. Treat this as historical evidence. Local logs may be ignored by Git. The [embedded work list](#work-list) is sufficient to start even without the log.

| Order | Work | Historical cases | Evidence to collect |
|---|---|---:|---|
| 0 | Protect existing work and load the list | 51 stops, 5 aliases, 117 PDF warnings | Verified IDs, tools and baseline |
| 1 | Make failures visible and recognise redirects | All stages | Failure injection, continuation, exit code and retry list |
| 2 | Accept prepared OOBB cable headers | 14 reported | Valid non-PCB manifests and completed pages |
| 3 | Route custom LEDs through their reviewed adapters | 2 log only | Two verified studio and mat pairs |
| 4 | Repair KiCad cache checks and terminal blocks | 2 reported | Verified footprints, symbols and contact sheets |
| 5 | Resolve the TSSOP-14 source change | 30 log only | Reviewed model, 30 verified mats and preserved markings |
| 6 | Resolve missing KiCad assets | 3 reported | Verified CAD or explicit engineering review with evidence |
| 7 | Repair shared PDF ownership | 117 distinct IDs, 234 warnings | Seven source files, 117 reproducible references |
| 8 | Verify and finish shared outputs | One batch | Test results, checked manifests and remaining blockers |

### 0. Prepare once

- Read [AGENT_GUIDE.md](AGENT_GUIDE.md), [KICAD_LIBRARY_GUIDE.md](KICAD_LIBRARY_GUIDE.md), [DISPLAY_RENDER_AGENT.md](DISPLAY_RENDER_AGENT.md) and the batch instructions in [ASTRA_PART_INTAKE.md](ASTRA_PART_INTAKE.md) as needed. Paths below are repository-relative. Read the current functions before editing. This plan describes the audited checkout.
- Record `git status --short` and preserve existing work, including untracked assets. Keep a progress ledger in a new local run directory under `tmp` with group, ID, old state, command, result, output checks, evidence, review reason and pending shared steps. Resume from checked results after interruptions. Keep unrelated files, live logs and last good outputs intact.
- No project repository changes, external Roboclick edits, new catalogue parts, broad regeneration, destructive cleanup, Git reset, stash, commit or push. Do not run bare `python action_make_all.py`, `working_action.main()` on the real catalogue, or an unfiltered library build. The full path runs deletion and generation stages. Test it in isolated fixtures. Only the two shared refreshes in step 8 are catalogue-wide.
- Work serially. Complete one pilot per group, inspect it, then process the remaining IDs. If evidence or a dependency is missing, record the exact blocker and continue independent work. Never convert an actual error to success to reach a count.

Run this **read-only** PowerShell setup from the repository root. Repeat it in any fresh shell. The JSON block is the single source of IDs. The PDF list and redirects are separate from the retry list.

```powershell
Set-Location -LiteralPath 'C:\gh\oomp_electronic_version_5'
$brief = Get-Content -LiteralPath 'kicad_agents/MAKE_ALL_REPAIR_TERRA.md' -Raw -Encoding UTF8
$match = [regex]::Match($brief, '(?s)<!-- queue-begin -->\s*```json\s*(.*?)\s*```\s*<!-- queue-end -->')
if (-not $match.Success) { throw 'Repair work list missing' }
$q = $match.Groups[1].Value | ConvertFrom-Json
$retry = @($q.oobb) + @($q.led) + @($q.terminals) + @($q.tssop) + @($q.review)
$pdfIds = @($q.pdf | ForEach-Object { $_.ids })
$allIds = $retry + @($q.redirects) + $pdfIds
if ($retry.Count -ne 51 -or $q.redirects.Count -ne 5 -or $pdfIds.Count -ne 117 -or
    $q.pdf.Count -ne 7 -or @($allIds | Sort-Object -Unique).Count -ne 173) { throw 'Check work list' }
foreach ($id in $allIds) {
    if ($id -notmatch '^electronic_[a-z0-9_]+$' -or
        -not (Test-Path -LiteralPath "parts/$id" -PathType Container)) { throw "Check ID $id" }
}
python -B -c "import sys, oomlout_roboclick as r; print(sys.executable, r.__file__)"
python -B -c "from kicad_agents.kicad_library_agent import Masters; print(Masters().library_root)"
python -B -c "from kicad_agents.intake_render import cad_python, blender_path; print(cad_python(), blender_path())"
```

If paths have moved, resolve each difference against current sources before writing. A missing Blender installation blocks rendering only. The CAD interpreter may differ from the main Python interpreter. Check `OOMP_DETAILED_RENDER_PYTHON`, `OOMP_INTAKE_CAD_PYTHON`, `OOMP_BLENDER` and `OOMP_KICAD_3DMODEL_DIR` before changing any settings.

**Exact build pattern for steps 2–6.** Use only after that group's code and tests are ready. Set `$id` from the corresponding list. Run each pilot once, record the log path and inspect the outputs. Handle a failed ID before continuing with the next independent case. Track both deferred tasks even if the shell closes.

```powershell
$id = $q.oobb[0]
if ($retry -notcontains $id) { throw 'Expected a repair ID' }
python action_make_all.py --part $id --defer-kicad-package --defer-navigation
if ($LASTEXITCODE -ne 0) { throw "Inspect the exact build log for $id" }
```

`--part` goes through `action_generate.generate` and `action_regenerate_all.run_actions`. It skips browser actions and checks gates differently from the recursive full runner. A successful exact build alone cannot prove the full-run fix. `python action_generate.py --exact --check --filter $id` is only for configured intake definitions here, the two LEDs. The other 49 are legacy population records. Avoid prefix filters. A file that predates the run is insufficient proof of regeneration.

### 1. Report failures accurately and handle verified aliases

- Trace `action_make_all.py` → `working.py` → `working_action.py` → the installed `oomlout_roboclick` module. Its linear recursive loop discards `run_folder` results and returns `None`. Checking the return of `run_folder_recursive` alone will miss the failures again. Inspect `action_regenerate_all.run_actions` for the exact-build path. Also inspect `kicad_library_agent.main`, which currently logs an exception then returns normally. Make a genuine CLI failure exit nonzero, including when an old output is still present.
- Add repository-owned result collection. For the default linear path, a sorted per-folder loop around `run_folder` can retain stop signals. Preserve mode order, existing options, gate semantics, retries and browser behaviour. Capture the failing mode/action and original diagnostic at the action boundary where possible. If only the log has the detail, record its run-specific location. Keep an explicit threaded option equivalent or clearly route it through the checked serial path. Avoid changing the sibling dependency.
- Treat unexpected `exit`, `exit_no_tab`, missing required outputs, child exceptions and nonzero process codes as failures. Check intent before classifying an expected stop. Skip later dependent actions for that part, continue other folders, then return nonzero if any required step failed. Fatal global failures stay fatal. Preserve interruption behaviour and the outer CLI's streamed log.
- Append a summary keyed to this run with part ID, mode, script, reason, log path, totals by outcome and a deduplicated failed-ID retry list. Keep tracebacks. Merge duplicate child and parent reports for counting. Distinguish build failures, outstanding CAD reviews, verified aliases, skipped actions and warnings. Never derive the current exit status from the entire append-only error file.
- For `$q.redirects` verify each folder is a README-only move notice pointing to an existing canonical JST PH part with a working definition. Validate the local target stays inside `parts`. Skip and count only confirmed redirects. Keep the links. Do not recreate old PH definitions. Unexpected recipe-less directories and broken redirects must remain visible.
- Test a fixture with a good part, a failed middle part and a later good part. Include a stale output plus failing child, a missing required output, a valid alias, a broken alias, a review-only case and a clean rerun. Verify both CLI paths, one failure per affected ID, the later part's web action, and correct final status even with an old error log. Use temporary paths and stub heavy stages. The historical cross-check is 14 library stops + 5 KiCad render stops + 30 mat stops + 2 intake stops = 51.

### 2. Accept prepared OOBB cable headers

Inspect `kicad_agents/header_oobb_3d.py`, `working_oomp_populate_connector.py`, `working_oomp_populate_kicad.py`, `kicad_agents/kicad_library_agent.py::build_part` and `working_oomp.py::add_part_build_actions`.

- The existing exemption covers crimps, housings and panel sockets. Add the prepared `taxonomy_2=connector`, `taxonomy_3=header_oobb` family only when `pcb_mountable` is explicitly false, `kicad.applicability` is `not_applicable`, the reason is meaningful and no symbol or footprint is selected. Verify the family against its source variants. Retain the guard against conflicting assets on disk.
- Start with `$q.oobb[0]`. Confirm `data/kicad/manifest.json` and `manifest.yaml` agree, identify the correct part, contain the reason, have `status=not_applicable` and have no assets. No KiCad contact sheet is due. Keep the assembly, render, label and page links intact.
- Test rejection of a PCB header, a missing reason and conflicting assets. Recheck normal crimp, housing and panel-socket cases. Then build the other 13.

### 3. Restore custom LED rendering

Inspect `kicad_agents/intake_render.py::run` and `kicad_agents/zcode_part_assets.py::render_intake_with_mat`. Both IDs have studio and mat files. Their recipes point to local Python geometry. The generic STEP loader cannot resolve those paths.

| Queue position | Part | Dedicated module under `kicad_agents` |
|---|---|---|
| `$q.led[0]` | OPSCO SK6805-EC15 | `display_render_sk6805_ec15` |
| `$q.led[1]` | APA102-2020 | `display_render_apa102_2020` |

1. Verify the two definitions in `config/zcode_part_details/<id>/working.yaml` and the matching entries in `source_file/display_render/recipes.json`. Validate existing bundles against the recipe, model, adapter and artifact hashes. Reuse verified bundles. An existing PNG or stale metadata alone is insufficient.
2. For a missing or stale bundle, dispatch explicitly to the matched adapter. These modules take `--output <fresh-empty-directory>` and **no positional ID**. Use the detailed CAD Python, a subprocess and temporary staging. Inspect the matching `_queue.py` modules and `publish_reviewed_display.py` validation before installing. Preserve old outputs if validation fails. Keep radial capacitor and ordinary STEP routes unchanged. Never run arbitrary Python paths from metadata.
3. Exercise the uncached dispatch in a fixture even when the original image is reusable. Test a recipe mismatch and failed mat retry. Retain provenance checks, `apply_extras`, the intake report and existing pending-marker semantics. Confirm both exact builds, studio and mat images, previews, manifests, README and `web.yaml`.

### 4. Repair stale KiCad generation and the two terminal blocks

The cached manifests said nothing was selected. The current source selections resolve against the audited KiCad 10.99 installation. Physical compatibility still needs verification.

| Exact part | Candidate footprint | Symbol for both |
|---|---|---|
| TE 1776275-2 | `TerminalBlock_4Ucon:TerminalBlock_4Ucon_1x02_P3.50mm_Vertical` | `Connector:Screw_Terminal_01x02` |
| KF235-5.0-2P | `TerminalBlock_Phoenix:TerminalBlock_Phoenix_PT-1,5-2-5.0-H_1x02_P5.00mm_Horizontal` | `Connector:Screw_Terminal_01x02` |

1. Trace the owning `working_oomp_populate_connector*.py` and KiCad enrichment. Compare master pads, hole sizes, pitch, pin order, cable entry, mounting orientation and outline with the actual part drawings. A different manufacturer's library name needs evidence. Record the reference and page. If unresolved, follow step 6.
2. Fix the existence-only `file_test` gates for library manifests and contact sheets in `working_oomp.py`. Re-evaluate when selected IDs, remapping, applicability, relevant resolved library content or expected artifacts change. Invalidate a sheet when its inputs change. Compare current selections with the prior manifest before trusting the cache. Keep unchanged unrelated parts fast. Test an old empty manifest followed by valid selections, a missing promised asset, changed selections and a second unchanged run.
3. Decide whether to render using the **new** asset list at execution time. Inspect `kicad_agents/kicad_render_action.py::build` and the Roboclick `file_output` check as well as `file_test`. Skipping inside the script while promising a PNG will still fail. A legitimate zero-asset review needs a recorded reason and no promised contact sheet. Partial assets must be labelled accurately. A complete manifest with missing files is an error. Never create a dummy PNG or publish an obsolete sheet.
4. Run `$q.terminals[0]` then `$q.terminals[1]`. Verify every promised file, symbol pins, machine/hand variants, contact sheet, page and web links. Exercise the normal cached path in a fixture as well.

### 5. Recover the 30 TSSOP-14 measuring-mat renders

The historical studio renders exist. Generation of `data/display_render/mat.png` stopped on a source digest mismatch in `kicad_agents/mat_package.py::package_geometry`. Different bytes alone do not establish a geometry change.

| Item | Value |
|---|---|
| Relative STEP | `Package_SO.3dshapes/TSSOP-14_4.4x5mm_P0.65mm.step` |
| Reviewed SHA-256 | `3ee5786aae56190997aa793ba3cfc003fd616782770e29719b4562f012982245` |
| Audited KiCad 10.99 SHA-256 | `19b9b2166b135541d1becff84430790f016da306c8a8b90f925b2e66d0bbaee5` |
| Pilot in `$q.tssop` | `electronic_ic_logic_quad_2_input_nand_gate_tssop_14_nexperia_74hc00pw_118` |

1. Read [the original preparation notes](component_records/DISPLAY_RENDER_NEXPERIA_TSSOP14_PREPARATION.md). Verify all 30 recipe and manifest digests before treating them as one geometry. Check installed versions, previous local caches and the configured model root. Search for the reviewed bytes first. Record source, licence, version and digest. Avoid copying a STEP into every part.
2. Prefer a single verified, configurable, versioned model cache usable by future runs. Resolve the exact reviewed digest. Inspect `display_render.locate_model` and `mat_package.package_geometry` for root precedence. `OOMP_KICAD_3DMODEL_DIR` replaces normal search roots, so never point the machine globally at a one-model folder. Preserve path containment and the hash guard. Document how to obtain and select the reviewed model on another machine.
3. If the old source is unavailable, compare the replacement to reviewed bounds, package drawing, lead count, dimensions, 0.65 mm pitch, seating plane, axes, pin one, face colours and material regions. Compare actual meshes when both exist. Inspect the pilot at full resolution against its studio image. Record differences and evidence. Only adopt a verified replacement through the owning recipes, adapters and normal provenance process. Rebuild dependent assets as required. No blanket hash replacement or manual manifest edits. Leave the group blocked if verification fails.
4. Check `mat_render_action.inputs` and `current` before changing shared scripts. Their own file hashes affect unrelated mats. Prefer a resolution fix that preserves valid caches. Test an unrelated known-good mat before and after, and a deliberately incorrect digest in a temporary fixture.
5. Build the pilot, inspect marking `HC00`, orientation, shadow, framing and scale on the millimetre grid. Then run the other 29 serially. Check each ID, individual marking, studio integrity, `mat.png`, `mat_preview.webp` and `mat_manifest.json`. Verify `current(folder)` is true for each display folder. Inspect a contact sheet of all 30 and full-size exceptions. Preserve approved studio images when the source and recipe are unchanged.

### 6. Resolve missing diode and switch library entries

| Part | Findings at audit |
|---|---|
| Nexperia PESD3V3L4UG | `Power_Protection:PESDxL4UF` and `Package_TO_SOT_SMD:SOT-353` did not resolve |
| Toshiba DF5A5.6LFU | `Power_Protection:DF5A5.6LFU` and `Package_TO_SOT_SMD:SOT-353` did not resolve |
| Nexperia 74HC4066BQ | No symbol selected. `Package_DFN_QFN:QFN-14-1EP_3x3mm_P0.5mm_EP1.65x1.65mm` did not resolve |

- Inspect `working_oomp_populate_diode*.py`, `working_oomp_populate_ic*.py`, `working_oomp_populate_unmatched_extra.py` and `working_oomp_populate_kicad.py`. Use `Masters.symbol` and `Masters.footprint_path` with the active installation. Check aliases and alternate names. Inspect candidate contents.
- Use exact manufacturer documentation. Check local records first. Follow [ADDING_COMPONENTS.md](../ADDING_COMPONENTS.md) for evidence collection and respect the user's browser-only download preference. Record page, URL and pin-to-pad table. For diodes verify each protected line, polarity, common terminal and physical orientation. For the switch verify all four channels, controls, supplies, pin one, dimensions and whether an exposed pad exists and how it connects.
- Prefer verified official assets. If a custom asset is required, use a repository-owned source integrated into the generator, with evidence and independent pin/pad tests. Never modify installed libraries or fit an approximate part by name. Verify via the KiCad tools and inspect the previews. Keep a specific `needs_review` entry when evidence is insufficient. A working page with a review flag is still outstanding CAD work.
- Build each `$q.review` ID. Verify that unsupported assets are absent from publication, known partial assets are accurately described and the documentation and website stages run. Report unresolved questions separately.

### 7. Repair the 117 shared datasheet references

At handoff every published `parts/<id>/data/datasheet.pdf` matched exactly one source PDF by SHA-256. Seven files cover 6 capacitors, 105 connectors and 6 diodes. The audit found 111 absent pointers and six stale diode pointers. The same warnings appeared twice because `working_oomp` runs twice. No new downloads are indicated.

**Read-only preflight.** Run after the setup block. If any group has changed, investigate that group before writing. Hash equality proves byte identity. Check the source record and part family to confirm applicability.

```powershell
foreach ($group in $q.pdf) {
    $ownerFile = "parts_source/$($group.owner)/datasheet.pdf"
    $ownerHash = (Get-FileHash -LiteralPath $ownerFile -Algorithm SHA256 -ErrorAction Stop).Hash
    if ($ownerHash -ne $group.sha256) { throw "Changed source $ownerFile" }
    foreach ($id in $group.ids) {
        $copyHash = (Get-FileHash -LiteralPath "parts/$id/data/datasheet.pdf" -Algorithm SHA256 -ErrorAction Stop).Hash
        if ($copyHash -ne $ownerHash) { throw "Check PDF for $id" }
    }
}
```

1. Trace `working_oomp_populate.main`, `oomp_populate_helper.write_extras`, `action_dedupe_datasheets.py` and `working_oomp.resolve_datasheet_copy_source`. Exact population currently returns immediately after writing extras. The full path snapshots and restores pointers, then deduplicates. A snapshot cannot recover a missing pointer. Restoring an old pointer to a former owner fails when the owner no longer has the file.
2. Implement a durable direct `oomp_datasheet_common_with` reference from each verified member to its actual owner. Preserve the part-specific URL, evidence, unrelated fields and the seven canonical PDFs. Handle an owner changing during deduplication, changing part identity or supplying a new local PDF. Reject cycles, chains, self-references, traversal and nonexistent owners. Both exact and full population must preserve correct references without requiring a surviving published copy. Use the embedded mapping only to bootstrap the repair. Production code must not depend on this document or audit logs.
3. Start with one missing capacitor pointer and one stale diode pointer. Test exact repopulation twice, full-style snapshot/restore and owner reassignment in temporary fixtures. Do not run the live catalogue-wide deduplicator. It can remove files. Apply only verified changes to the 117 members. Regenerate only affected source or action metadata where needed.
4. Check all 117 resolved paths and copy plans. In temporary clean output directories, copy from the resolved source and compare the digest to the expected value. Verify no missing-source warnings and no new duplicate PDFs. Do not delete the published files to test recovery.

### 8. Verify the batch and report back

Run new regression tests plus the relevant existing suite from the repository root. This PowerShell command uses the main Python interpreter.

```powershell
python -m pytest -q kicad_agents/tests/test_regeneration_gates.py kicad_agents/tests/test_kicad_libraries.py kicad_agents/tests/test_kicad_pin_remap.py kicad_agents/tests/test_kicad_render_retirement.py kicad_agents/tests/test_intake_render.py kicad_agents/tests/test_intake_mat_retry.py kicad_agents/tests/test_mat_render.py kicad_agents/tests/test_web_manifest.py
if ($LASTEXITCODE -ne 0) { throw 'Resolve or document test failures before publication' }
```

- For all 51 IDs reconcile the ledger with actual action outcomes, `working.yaml`, `README.md`, `web.yaml` and every promised artifact. Verify important links exist. Count clean completions, builds with open engineering review, failed and unattempted IDs separately. They must total 51. Prove correct skips for the five aliases and correct PDF resolution for all 117. Run a second unchanged pilot per group to test caching.
- Inspect changes against the starting status. Before shared packaging check that unrelated library entries would survive, all referenced input files exist and no other writer is active. If unsafe, keep shared tasks pending and say why. Never package only the retry subset into the live shared library. The packager retires omitted entries.
- After all eligible targeted builds, finish each deferred shared task once, serially, following the batch instructions. The direct packaging call below propagates exceptions. Inspect `kicad_libraries/manifest.json`, compare entry counts and affected IDs with the baseline, then check navigation links on the affected category pages. If there were no deferred builds, skip the shared refresh.

```powershell
python -c "from pathlib import Path; from kicad_agents.kicad_library_agent import package_libraries; print(package_libraries(Path('parts'), Path('kicad_libraries')))"
if ($LASTEXITCODE -ne 0) { throw 'Shared KiCad packaging failed' }
python action_generate_navigation.py
if ($LASTEXITCODE -ne 0) { throw 'Shared navigation failed' }
git diff --check
git status --short
```

Return a concise table with before/after counts, tests passed/failed/skipped, evidence paths, visual checks, shared refresh status, any model setup needed on another machine and every outstanding ID with the precise missing evidence or error. Distinguish fixture results and targeted builds from a future real Make All. Keep the next full run for the user.

## Work list

The arrays below are exact IDs from the historical log. The `pdf` objects group warning IDs by verified source owner and digest. Reload using step 0. Do not run the entire JSON as a generation list.

<details>
<summary>Expand the 51 stopped builds, 5 redirects and 117 PDF references</summary>

<!-- queue-begin -->
```json
{
  "oobb": [
    "electronic_connector_header_oobb_2_54_mm_pitch_basic_6_position_3_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_i2c_7_position_4_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_motor_4_position_2_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_motor_stepper_6_position_4_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_power_5_position_2_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_vertical_10_row_12_position_10_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_vertical_2_row_4_position_2_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_vertical_3_row_5_position_3_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_vertical_4_row_6_position_4_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_vertical_5_row_7_position_5_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_vertical_6_row_8_position_6_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_vertical_7_row_9_position_7_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_vertical_8_row_10_position_8_contact",
    "electronic_connector_header_oobb_2_54_mm_pitch_vertical_9_row_11_position_9_contact"
  ],
  "led": [
    "electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15",
    "electronic_led_2020_rgb_apa102_led_color_apa102_2020"
  ],
  "terminals": [
    "electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_te_connectivity_1776275_2",
    "electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_kf235_5_0_2p"
  ],
  "tssop": [
    "electronic_ic_amplifier_operational_amplifier_quad_rail_to_rail_tssop_14_analog_devices_ad8694aruz_reel",
    "electronic_ic_amplifier_operational_quad_rail_to_rail_output_tssop_14_texas_instruments_lmv324ipwr",
    "electronic_ic_converter_thermocouple_to_digital_converter_tssop_14_maxim_max31856",
    "electronic_ic_logic_dual_4_input_nand_gate_tssop_14_texas_instruments_sn74hc20pwr",
    "electronic_ic_logic_dual_d_type_flip_flop_set_reset_tssop_14_nexperia_74hc74pw_118",
    "electronic_ic_logic_dual_d_type_flip_flop_set_reset_tssop_14_nexperia_74lvc74apw_118",
    "electronic_ic_logic_dual_d_type_flip_flop_set_reset_tssop_14_texas_instruments_sn74hc74pwr",
    "electronic_ic_logic_hex_buffer_open_collector_tssop_14_nexperia_74lvc07apw_118",
    "electronic_ic_logic_hex_inverter_tssop_14_onsemi_74vhc04mtcx",
    "electronic_ic_logic_hex_inverter_tssop_14_onsemi_mc74hc04adtr2g",
    "electronic_ic_logic_hex_inverter_tssop_14_texas_instruments_sn74hc04pwr",
    "electronic_ic_logic_hex_schmitt_trigger_inverter_tssop_14_nexperia_74hc14pw_118",
    "electronic_ic_logic_hex_schmitt_trigger_inverter_tssop_14_nexperia_74hct14pw_118",
    "electronic_ic_logic_hex_schmitt_trigger_inverter_tssop_14_nexperia_74lvc14apw_118",
    "electronic_ic_logic_hex_schmitt_trigger_inverter_tssop_14_onsemi_74lcx14mtcx",
    "electronic_ic_logic_hex_schmitt_trigger_inverter_tssop_14_onsemi_74vhc14mtcx",
    "electronic_ic_logic_hex_schmitt_trigger_inverter_tssop_14_texas_instruments_sn74hc14pwr",
    "electronic_ic_logic_quad_2_input_and_gate_tssop_14_nexperia_74lvc08apw_118",
    "electronic_ic_logic_quad_2_input_nand_gate_schmitt_trigger_tssop_14_nexperia_74hct132pw_118",
    "electronic_ic_logic_quad_2_input_nand_gate_tssop_14_nexperia_74hc00pw_118",
    "electronic_ic_logic_quad_2_input_nand_gate_tssop_14_texas_instruments_sn74hc00pwr",
    "electronic_ic_logic_quad_2_input_or_gate_tssop_14_nexperia_74lvc32apw_118",
    "electronic_ic_logic_quad_2_input_or_gate_tssop_14_onsemi_74vhc32mtcx",
    "electronic_ic_logic_quad_2_input_or_gate_tssop_14_texas_instruments_sn74hc32pwr",
    "electronic_ic_logic_quad_bilateral_analog_switch_tssop_14_nexperia_74hc4066pw_118",
    "electronic_ic_logic_quad_bus_buffer_tri_state_tssop_14_nexperia_74hc125pw_118",
    "electronic_ic_logic_quad_bus_buffer_tri_state_tssop_14_nexperia_74lvc125apw_118",
    "electronic_ic_logic_quad_bus_buffer_tri_state_tssop_14_onsemi_74vhc125mtcx",
    "electronic_ic_logic_quad_bus_buffer_tri_state_tssop_14_texas_instruments_sn74lvth125pwr",
    "electronic_ic_logic_serial_in_parallel_out_shift_register_tssop_14_nexperia_74hc164pw_118"
  ],
  "review": [
    "electronic_diode_esd_array_sot_353_nexperia_pesd3v3l4ug",
    "electronic_diode_tvs_sot_353_toshiba_df5a5_6lfu",
    "electronic_ic_logic_analog_switch_qfn_14_nexperia_74hc4066bq"
  ],
  "redirects": [
    "electronic_connector_ph_2_mm_pitch_through_hole_2_pin",
    "electronic_connector_ph_2_mm_pitch_through_hole_3_pin",
    "electronic_connector_ph_2_mm_pitch_through_hole_4_pin",
    "electronic_connector_ph_2_mm_pitch_through_hole_5_pin",
    "electronic_connector_ph_2_mm_pitch_through_hole_right_angle_6_pin"
  ],
  "pdf": [
    {
      "owner": "electronic_capacitor_0402_100_pico_farad",
      "sha256": "705023d3be0454148a96fc2715d249a32d8ff442e70b64d1116d3490ed1d8136",
      "ids": [
        "electronic_capacitor_0402_12_pico_farad",
        "electronic_capacitor_0402_20_pico_farad",
        "electronic_capacitor_0402_22_nano_farad",
        "electronic_capacitor_0402_33_pico_farad",
        "electronic_capacitor_0402_47_pico_farad"
      ]
    },
    {
      "owner": "electronic_capacitor_0402_100_nano_farad",
      "sha256": "96baebe4bd0ce363e87be28b5b003f511f1502e084a6fc4f02333ded56c808f6",
      "ids": [
        "electronic_capacitor_0603_1_nano_farad"
      ]
    },
    {
      "owner": "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_10_pin",
      "sha256": "c93e2d2ecb8095a4a8d79eef501c85f82ec21c1ce2141ce238d4962557fb83aa",
      "ids": [
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_11_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_12_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_13_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_14_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_15_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_16_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_17_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_18_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_19_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_1_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_20_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_21_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_22_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_23_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_24_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_25_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_26_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_27_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_28_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_29_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_2_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_30_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_31_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_32_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_33_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_34_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_35_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_36_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_37_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_38_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_39_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_40_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_5_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_6_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_7_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_8_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_9_pin"
      ]
    },
    {
      "owner": "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_10_pin",
      "sha256": "312eea1ed3cf7256654c9f85085bdfb22de0501ad16bb49ba772d8c1a3f50da4",
      "ids": [
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_11_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_12_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_13_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_14_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_15_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_16_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_17_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_18_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_19_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_1_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_20_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_21_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_22_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_23_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_24_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_25_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_26_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_27_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_28_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_29_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_2_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_30_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_31_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_32_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_33_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_34_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_35_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_36_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_37_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_38_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_39_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_5_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_6_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_7_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_8_pin",
        "electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_9_pin"
      ]
    },
    {
      "owner": "electronic_connector_jst_ph_2_mm_pitch_housing_10_pin_white_jst_phr_10",
      "sha256": "447624f4f2f7d37c58c1eaa7ee314ad757fe7aff48f6186491ef6f69fbc00b96",
      "ids": [
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_10_pin_jst_s10b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_11_pin_jst_s11b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_12_pin_jst_s12b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_13_pin_jst_s13b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_14_pin_jst_s14b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_2_pin_jst_s2b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_3_pin_jst_s3b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_4_pin_jst_s4b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_5_pin_jst_s5b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_6_pin_jst_s6b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_7_pin_jst_s7b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_8_pin_jst_s8b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_9_pin_jst_s9b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_10_pin_jst_b10b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_11_pin_jst_b11b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_12_pin_jst_b12b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_13_pin_jst_b13b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_14_pin_jst_b14b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_15_pin_jst_b15b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_16_pin_jst_b16b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_2_pin_jst_b2b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_3_pin_jst_b3b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_4_pin_jst_b4b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_5_pin_jst_b5b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_6_pin_jst_b6b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_7_pin_jst_b7b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_8_pin_jst_b8b_ph_sm4_tb",
        "electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_9_pin_jst_b9b_ph_sm4_tb"
      ]
    },
    {
      "owner": "electronic_diode_zener_do_27_onsemi_1n5338brlg",
      "sha256": "3f6fc7bbfc7573368b7929fe1ee8d10d4783cbeebfa8ad14a2948896336c76e5",
      "ids": [
        "electronic_diode_zener_do_27_onsemi_1n5350brlg"
      ]
    },
    {
      "owner": "electronic_diode_zener_do_35_st_semtech_bzx55c13",
      "sha256": "3ab833a5f9e705aac7850c8cfcd950b5c84b5ec6a32c6ca2dcc2c86bfd9ed70b",
      "ids": [
        "electronic_diode_zener_do_35_st_semtech_bzx55c24",
        "electronic_diode_zener_do_35_st_semtech_bzx55c3v6",
        "electronic_diode_zener_do_35_st_semtech_bzx55c3v9",
        "electronic_diode_zener_do_35_st_semtech_bzx55c7v5",
        "electronic_diode_zener_do_35_st_semtech_bzx55c9v1"
      ]
    }
  ]
}
```
<!-- queue-end -->

</details>

## Terra goal

```text
/goal In C:\gh\oomp_electronic_version_5, read kicad_agents/MAKE_ALL_REPAIR_TERRA.md and implement steps 0–8 in order. Use the embedded work list, test one pilot per group, then finish the verified batch. Fix error reporting, account for all 51 stopped builds, verify the 5 redirects and repair the 117 PDF references. Preserve unrelated work and all evidence checks. Continue independent work through blockers. Use targeted builds only and refresh deferred shared outputs once when safe. Do not run a full catalogue build, edit sibling repositories, commit or push. Finish with verified counts, test results, evidence paths and any unresolved IDs.
```
