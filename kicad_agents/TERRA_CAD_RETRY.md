# Terra guide for the December CAD retry

**26 December update.** All retry rows have outcomes. Read the [current checkpoint](TERRA_CAD_CHECKPOINT.md) and [swarm workflow](TERRA_CAD_SWARM.md) before starting more research. Preserve closed reviews and check the latest finding for each ID.

Work in the electronics repository only. This guide supersedes older instructions for the [178 retry tasks](../queue/terra_cad_retry.csv) and the DIP IC footprint policy. The [main queue](../queue/terra_cad_review.csv) owns status. The retry file gives the order, primary reason and next check. Prior evidence and initial missing fields can describe an earlier build. Check current sources and the manifest. An open row gives permission to investigate. It cannot release CAD into the library.

## Pick work and resume

The 143 post-B1 investigations are closed. Check the [current releases and outstanding evidence](component_records/CAD_RELEASES.md) and run `python -B -X utf8 -m kicad_agents.cad_batches --requests` for remaining holds. The original assignment list includes parts that now have approvals. For research alone, use [local evidence search, browser capture and isolated draft previews](CAD_RESEARCH.md) and keep existing outcomes intact.

## Releasing a reviewed hold

Run these from the repository root with a single writer. Never copy an old queue over newer progress. A research assignment by itself does not authorize changes to the catalogue. For an authorized release, use the live row and inspect the exact evidence before changing the selections.

1. Read the latest finding with `python -B -X utf8 -m kicad_agents.cad_batches --id ID`. Check the order, suffix, functions, pin numbers, polarity and any existing approved files. Preserve the original purchase fields and prior evidence.
2. Register a complete set in the reviewed master table only when the physical mapping and fit are defensible. For an electrical subset, use the exact symbol and approved digest in `config/kicad_review_decisions.csv`. Keep both footprint columns empty. Restrict selections in `working_oomp_populate_kicad_decisions.py` by ID, maker, order and distributor. For an exact custom symbol add a symbol-only recipe in `config/kicad_custom` and a matching `SYMBOL_RECIPES` entry with a clear display value. Recheck missing purchase details when a supplier is added.
3. Follow the targeted build and inspection procedure below. Check two matching builds, pin tables, ERC types and previews. For a schematic subset, confirm the exported Footprint property is empty, fallback is off and changing the purchase or adding a footprint invalidates approval. Include the physical blocker in the assembly note. Use `kicad_agents/tests/test_cad_releases.py` for examples.
4. Run `python -B -X utf8 -m kicad_agents.cad_retry ID partial_approved "NEW EVIDENCE" --release-held` with actual values. Use `complete` for a full release. The recorder requires a post-B1 hold and preserves existing sources and history. Inspect the dry run. Repeat with `--save` only after it passes. This flag cannot promote or replace a previously approved subset.
5. Verify with `python -B -X utf8 -m kicad_agents.cad_review --verify`, check the live counts and update the checkpoint. Board-specific process approvals remain separate.

### Pairing an approved symbol with a footprint

The six completed promotions cover CH342F, CH343P, SLB9665, SLB9670, FDS4935BZ and AP7361C-33. Do not run them again. The recorder's `--complete-symbol` mode only accepts their original post-B1 symbol-only approvals with an unchanged source digest, pin list and master. It requires a new verified machine footprint and fresh evidence. It rejects replacement symbols, hand variants and missing prior reviews. See `PROMOTED_SYMBOL_HASHES` in `working_oomp_populate_kicad_reviewed.py` and `test_footprint_promotion` in `kicad_agents/tests/test_cad_releases.py`.

When reviewing a similar device, check the package code, top view, EP net and physical numbering, land centres, isolation, mask policy, rounded aperture areas, minimum web and drilled vias. Distinguish manufacturer dimensions from KiCad assembly defaults. A library approval never qualifies an assembler's process. Keep unverified purchases explicit. Do not bypass the source guard for an unrelated device.

### Historical function tokens

SN65LVDS32DR, SN74LVCR162245DGGR and ESP8285H16 retain their original ID and taxonomy path. Read the verified `ic_function` and display name when selecting CAD. The driver, registered and Bluetooth text in those historical paths is inaccurate. Do not create duplicate entries from the corrected names. A future rekey must migrate aliases, queue history and external references together.

## Original retry loop

For a continuous retry, use the following loop until the unfiltered retry list has zero open IDs.

1. At start, on resume and after context compaction, check for unfinished commands and reread the live counts and next ID below. Reconcile any unfinished edits before repeating a build or save. Earlier pause reports describe past runs. Follow the user's current scope and any new stop request.
2. Investigate the next ID, verify it and save its outcome as described below. A specific blocker on one ID leaves the rest of the queue available. Leave uninvestigated rows open.
3. After each save, read the remaining count and fetch the next open ID immediately. Every five results, update the checkpoint and give a brief progress update. Continue in the same turn. The five-part trial applies only to an explicit trial request.
4. When the unfiltered list is empty, run the final checks. If a user request or a run-wide obstacle requires stopping early, record the last saved ID, unfinished edits and next command. Report the reason.

Keep the chat small. Inspect selected fields and short log excerpts, retain evidence in the repository and avoid pasting entire manifests or test logs into the conversation.

```powershell
python -B -X utf8 -m kicad_agents.cad_review --retry
python -B -X utf8 -m kicad_agents.cad_review --next 1
python -B -X utf8 -m kicad_agents.cad_review --route pinout --status open --list
$id = 'electronic_ic_audio_audio_player_so_16_my_semi_my1690x_16s'
python -B -X utf8 -m kicad_agents.cad_review --retry --part $id
```

Replace the example ID with a live open one. Check `edit_start`, `result_evidence`, current decisions, catalogue pins and package, any local PDF, installed masters and actual files. Search by exact ID and MPN in definitions, extras, guards and records. Confirm every critical claim against the source. Check a near-miss before extending a rule. Keep independent blockers visible even after resolving the primary one.

## Owner decisions

- For confirmed DIP and PDIP ICs use the installed KiCad Package_DIP master for the correct count, pitch, row width and lead form. Use the same THT footprint for machine and hand. Keep stock pads, drills, courtyard and silk. Document known overhangs, drill fit and isolation requirements. Do not require another mechanical sheet just to replace a standard DIP courtyard. Preserve verified symbol variants and electrical guards. The term DIP in an ambiguous optocoupler order code or a slotted photointerrupter description alone cannot establish a standard DIP footprint. Socket connectors have their own drawings.
- Accept default KiCad silkscreen. Keep the [earlier decisions](component_records/CAD_EIGHT_GROUPS.md) for other packages, approved subsets, optional heatsinks, mounting holes, slots and accessories. No blanket exceptions for similar parts. No project fallback. An assembly warning must remain visible in generated review notes where pertinent.
- [Completed examples and evidence](component_records/CAD_RETRY_PILOTS.md) show the accepted level of detail. A green build or matching pin count alone cannot verify electrical behavior, identity or physical fit.

## Eight routes

| Route | Work to perform | When evidence is insufficient |
|---|---|---|
| variant | Match the exact ordering table, suffix, revision, lead form, direction and package. Share CAD across documented tape, reel or finish changes only when contact geometry, polarity, pin functions and numbering agree. Keep the original purchasing MPN. | Identify the exact suffix or variant distinction still needed. A similar stem is insufficient. |
| generic | For a genuinely generic standard part select stock masters where package, pin count, mounting, polarity and function are unambiguous. Record the assumption and verify actual purchase before fabrication. A reference supplier drawing illustrates a convention without proving the supplier. | Leave an ambiguous socket, locking mechanism, capacitor mounting style, RGB order or transistor pinout unresolved. Name the missing feature. |
| drawing | Look for shared PDF owners and existing downloads first. Follow the browser workflow below. Check the ordering and electrical pages as well as mechanical views. A recognized stock package with confirmed pinout can use the accepted defaults despite missing toleranced detail. | Record any exact drawing or page still needed for a nonstandard feature. Keep prior verified assets available. |
| conflict | Compare catalogue ID, source fields, supplier code, MPN, package and manufacturer order table. Fix proven mistakes in the owning source before CAD. Search for duplicates and references. | If two different products remain plausible, record both identities and the one fact that decides between them. Avoid speculative purchasing edits, renames or merges. Plan a separate migration for an ID change with aliases, both queues and incoming references. |
| pinout | Compare pin 1, latch, key, cable direction and mating versus component view. For a documented generic header use the KiCad numbering convention with the mating orientation stated. Check pitch and row order. Reflect a relay bottom view once and label the coil, common, normally open and normally closed contacts in the unpowered state. | Prove every repeated terminal is electrically common and count every physical pad. If view or rest state is unknown, state which view or continuity test is missing. |
| fit | Measure actual KiCad copper, mask, drill, slots, body overhang, height and courtyard against the drawing. Check maximum rectangular lead diagonal, positional tolerance and finished hole. Check the land contact at min/max lead reach. Apply the DIP decision above. | Use an exact reviewed local footprint when a proven nonstandard layout needs one. Leave uncertain orientation or lead geometry on hold. |
| symbol | Compare every numbered pin, alternate function, inversion, type, supply, NC and hidden unit. Prefer a matching installed symbol. Correct a verified difference with an exact variant or the YAML helper below. | Record the specific mismatch, for example bus direction, power output or exposed base. Retain an existing independent hold until resolved. |
| thermal | Record drawing EP number, KiCad pin, ground or supply net and electrical type. Map drawing 0 to 17 or 25 only with evidence. Check copper, mask, window size, count, paste ratio, web spacing, thermal vias and board assembly requirements. Compare with the recommended stencil. | Record exact numerical discrepancies and unresolved process limits. Never accept an EP solely because the perimeter matches. |

## Evidence and generation

1. Follow [ADDING_COMPONENTS.md](../ADDING_COMPONENTS.md) and the [research procedure](CAD_RESEARCH.md). Run `python -B -X utf8 -m kicad_agents.cad_research find --id $id`. Inspect relevant pages and verify order identity. For missing sheets try the in-app browser, then the isolated Chrome download check and staging workflow. Import only verified evidence with the inspected hash. No direct HTTP substitutions. Record the URL and exact failure and continue other rows if access fails.
2. Check [decisions](../config/kicad_review_decisions.csv), [reviewed masters](../config/kicad_reviewed_masters.csv), [population](../working_oomp_populate_kicad_reviewed.py) and [guards](../working_oomp_populate_kicad.py). For verified legacy promotion add one exact reviewed selection and remove only its superseded decision. Carry forward approved pin transformations. Set fallback false. Keep separate facts in the part record. For definition rows use the intake path and `python action_generate.py --check --exact --filter $id`.
3. Follow [Rebuild and sign off one ID](TERRA_CAD_REVIEW.md#rebuild-and-sign-off-one-id) for legacy IDs. Run a fresh Python process after registry edits. Inspect the source diff. Compare generated KiCad symbols and both pad sets to the actual pin table and coordinates. Keep hand blank if no distinct SMD option exists. Verify a repeat build and library_current. For changed assets run the exact preview and local file table below. Inspect the contact sheet, units and footprints. Check labels, clipping, pad marks and orientation.

```powershell
python -B -X utf8 -c "import sys; from kicad_agents.kicad_render_action import build; build(dict(directory=sys.argv[1]))" "parts/$id"
python -B -X utf8 -c "import sys; from kicad_agents.web_manifest_action import build_web_manifest; build_web_manifest(dict(directory=sys.argv[1]))" "parts/$id"
```

4. A failed candidate must leave the previous restricted state and any verified subset intact. Revert only your attempted changes to that ID. Rebuild it if necessary. Record a precise blocker and move on. For partial_approved or not_applicable the existing evidence, decision and hash rules still apply. Avoid shared packaging, unrelated generation, commits and pushes.
5. Use the recorder first as a dry run. It checks the actual manifest, generated IDs and links, numbered contacts, render hashes and registry. It cannot judge manufacturer equivalence. Replace the example evidence with specific findings. Use blocked for an unresolved item. The default commands below accept open retry IDs only and keep their prior evidence. For post-B1 use [the scoped recorder](TERRA_CAD_POST_B1.md#record-once-and-continue).

```powershell
$outcome = 'complete'
$evidence = 'Document revision and page, exact package, pin map, measured fit, hand option, preview, repeat build and limitations'
python -B -X utf8 -m kicad_agents.cad_retry $id $outcome $evidence
if ($LASTEXITCODE -eq 0) { python -B -X utf8 -m kicad_agents.cad_retry $id $outcome $evidence --save }
python -B -X utf8 -m kicad_agents.cad_review --retry --part $id --verify
```

6. After each group check the changed IDs, run focused tests, report any new guard and its negative case, and update [the checkpoint](TERRA_CAD_CHECKPOINT.md). At the end run the following, then report all routes and exact blockers. A nonzero result needs investigation.

```powershell
python -B tools/run_component_tests.py -q -rs kicad_agents/tests/test_cad_retry.py kicad_agents/tests/test_reviewed_masters.py kicad_agents/tests/test_cad_review.py kicad_agents/tests/test_cad_decisions.py kicad_agents/tests/test_cad_review_pilots.py kicad_agents/tests/test_kicad_libraries.py kicad_agents/tests/test_terra_kicad_gates.py kicad_agents/tests/test_kicad_pin_remap.py kicad_agents/tests/test_terra_repair.py kicad_agents/tests/test_infineon_ms001ab_pdip8.py kicad_agents/tests/test_infineon_ms001ac_pdip14.py
python -B -X utf8 -m kicad_agents.cad_review --verify
python -B -X utf8 -m kicad_agents.cad_review --retry
python -B -X utf8 -m kicad_agents.cad_review --retry --status blocked --list
```

## Local custom masters

Use the [draft preview and tested fields](CAD_RESEARCH.md#5-test-an-isolated-footprint) for pin-one marks, oblong SMD pads and isolated solder anchors before writing a master. For L86-M33 review Fig 27 against the old row-spacing claim.

Copy a [real pin list](../config/kicad_custom/electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_onsemi_74lcx245mtcx.yaml) to `config/kicad_custom/<exact-id>.yaml` only when needed. Set id and evidence. Provide symbol, footprint or both. Register `OOMP_Custom:<exact-id>` in just the matching fields of the exact reviewed row, keeping matching stock assets elsewhere. Custom files are internal templates. The published symbol must still link to OOMP_MachineSolder. Run `python -B -X utf8 -m kicad_agents.cad_custom $id --write` to materialize an optional footprint in `source_file/kicad_library/OOMP_Custom.pretty`. A symbol is built from YAML in memory. Omit --write to verify the footprint against the source. Avoid editing generated masters by hand.

Symbols are one rectangular unit. Each pin is [number, label, electrical type] in top-to-bottom order on its side. Quote YAML-sensitive labels such as "NO" or "ON". Use explicit types from [cad_custom.py](cad_custom.py). Keep package-specific electrical corrections out of unrelated variants.

Footprint coordinates in mm use positive X right and Y down. Specify body as [centre X, centre Y, width, height], a positive courtyard margin, and pads [number, X, Y, width, height]. Add drill X and Y for a through hole. An empty number marks a non-plated hole whose size equals the drill. Specify absolute paste window centres in the same view. The helper covers axis-aligned geometry, one exposed pad with explicit paste windows, and simple rectangular outlines. For rotated lands, special mask expansion, vias or more complex shapes use a separately reviewed implementation and regression test. Check native KiCad export and PCB design rules before relying on a custom footprint.

## Two synthetic footprint examples

These are parser and geometry tests only. Never register these invented dimensions against an actual part. Each block is a separate YAML file. A bottom view reverses X exactly once, including the body. For this example pad 1 lands at (+4, -2). Two physical contacts share terminal 3. The last row is an unnumbered routed hole. Keep a separate drawing-to-schematic map for coil and rest-state contacts.

```yaml
id: relay_example
evidence: Synthetic bottom view for testing
footprint:
  view: bottom
  body: [1, 0, 14, 9]
  margin: 0.5
  common: {3: 2}
  pads:
    - [1, -4, -2, 2, 2, 1, 1]
    - [2, -4, 2, 2, 2, 1, 1]
    - [3, 0, -2, 2, 2.5, 1, 1.5]
    - [3, 0, 2, 2, 2.5, 1, 1.5]
    - [4, 4, -2, 2, 2, 1, 1]
    - [5, 4, 2, 2, 2, 1, 1]
    - ["", 6, 0, 1, 2, 1, 2]
```

A schematic pin and the exposed copper both use number 3 here. The source drawing calls it 0. The two paste openings cover 2 × 0.8 × 1.5 / (2 × 2) = 60%. Replace every value using the actual land and stencil recommendations.

```yaml
id: thermal_example
evidence: Synthetic exposed pad for testing
symbol:
  reference: U
  left: [[1, IN, input], [3, GND, power_in]]
  right: [[2, OUT, output]]
footprint:
  view: top
  body: [0, 0, 4, 4]
  margin: 0.25
  pads: [[1, -2, 0, 1, 0.5], [2, 2, 0, 1, 0.5], [3, 0, 0, 2, 2]]
  thermal:
    drawing_pin: 0
    number: 3
    net: GND
    windows: [[-0.5, 0, 0.8, 1.5], [0.5, 0, 0.8, 1.5]]
    coverage_percent: 60
```

### Stencil apertures for rectangular surface-mount lands

Use `footprint.smd_paste_sizes` when a drawing specifies a different centred aperture for each copper size. Each row gives copper width, copper height, paste width and paste height in millimetres. Include both orientations of rectangular pads and cover every ordinary SMD land size exactly once. The generator rejects unused sizes, oversize apertures, oval lands and rounded corners in this mode. It removes paste from the copper pads and adds separate unnumbered F.Paste rectangles. Exposed pads with thermal windows keep their separate window definitions.

See the [DAN-F10N recipe](../config/kicad_custom/electronic_sensor_gnss_module_u_blox_dan_f10n.yaml) and [independent geometry checks](tests/test_dan_f10n_release.py). Compare position, dimensions and count against the stencil drawing independently of the copper layout. Confirm stencil thickness and fabrication limits with the assembler.
