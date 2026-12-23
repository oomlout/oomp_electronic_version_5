# KiCad review handoff for Terra

**December CAD retry**. Start with the [retry guide](TERRA_CAD_RETRY.md) and the [live queue](../queue/terra_cad_review.csv). Use stock KiCad footprints for confirmed DIP ICs, including the original drills and courtyards. Preserve the electrical checks. Earlier mechanical overrides for DIP ICs are retired.

Read the [eight package decisions and drawings](component_records/CAD_EIGHT_GROUPS.md) before reviewing DIP-14, DIP-6, 4UCON, SOT-23-5, TO-220, three-row headers, XSD heatsinks or BOOMELE sockets. The specified KiCad defaults apply to the listed IDs only. Preserve the independent electrical holds. The exact `cad_optional` heatsinks may omit mechanical details and generated CAD while remaining PCB-mountable.

Start with the live [queue](../queue/terra_cad_review.csv). Read the newest entry in the [checkpoint](TERRA_CAD_CHECKPOINT.md) for context. Earlier counts, examples, prompts and the original `work` column describe past decisions. Use current `status` and `result_evidence` by exact ID. Default KiCad silkscreen is accepted. The timer examples below describe an earlier pass.

## December decisions and the five-part trial

Use [the five-part test](TERRA_CAD_FIVE.md) when asked for a trial. Stop after the five specified IDs. An earlier note about holding a part because its body touches the default silkscreen is superseded. Leave default graphics intact. Continue checking identification, pin 1, pad clearance, manufacturer lands, maximum body versus courtyard, and actual mechanical fit.

[Exact decisions](../config/kicad_review_decisions.csv) are applied during population. The queue tracks work independently. Read the current decision before the historical evidence following “Previous review” in the CSV.

- **Re-ingestion**. The earlier 222-ID pass included six with approved partial files. A `recheck` row deliberately keeps the unverified candidates out of exports and disables project fallback. Review the actual part before promotion. Keep unrelated guards until each underlying issue is resolved.
- **Promotion**. After verification, replace the single decision row with the exact selection in [reviewed masters](../config/kicad_reviewed_masters.csv). Resolve any earlier family selections that conflict, including an SMD hand field copied from machine. Address independent guards in the part-specific source. Preserve fallback restrictions. Run a fresh Python process, rebuild the exact ID and inspect the emitted files. Never remove a whole family of rows. If the check fails, keep the previous approved subset or pending decision and document the independent blocker.
- **Partial approval**. Only the recorded symbol or footprint files are approved. Both the master hash and generated file hash are pinned. A change requires fresh review. Never fill a missing half from project history. An open retry can still carry a `partial_approved` manifest. Keep the existing assets available until a complete mapping is verified.
- **Off-board**. Exact accessory IDs use `not_applicable`, a reason and zero PCB assets. Keep board-mounted mates separate. Check a new accessory's actual role before adding an exact exception.
- **Holes**. The 34 local [masters](../source_file/kicad_library/OOMP_MountingHole.pretty) come from `python -m kicad_agents.mounting_holes`. The X and Y opening dimensions are nominal finished sizes. Round holes are circular. Slots have round ends and run along positive and negative Y. PTH pad 1 has a 0.50 mm radial copper ring. NPTH is unnumbered with pad size equal to drill. Mask openings inherit board settings. A rectangular courtyard extends 0.25 mm around the pad or cutout. Confirm routing tool, copper clearance, plating tolerance and fastener envelope with the fabricator for the intended use. Existing official hole selections are unchanged.

## Start a review

From the electronics root run these read-only checks. The first lists remaining work. The others show how to inspect a group and verify one ID.

```powershell
python -X utf8 -m kicad_agents.cad_review
python -X utf8 -m kicad_agents.cad_review --status open --package soic_8 --topic silk --list
python -X utf8 -m kicad_agents.cad_review --part electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr --verify
```

1. Finish unreviewed rows first. Check the current owner before editing a row. If another session is modifying the queue, keep this pass read-only. Never rewrite an old copy of the CSV over new progress.
2. For blocked rows, find the exact ID in [blocked decisions](TERRA_CAD_BLOCKED_DECISIONS.md). Reopen a group when a new drawing, installed master, corrected mapping or engineering decision can change the outcome. Pick one representative and a near-miss before applying a shared fix. No new evidence means report the decision needed and move on.
3. Search with `--topic silk`, `courtyard`, `holes`, `grouped`, `offboard`, `temporary` or `retained`. These searches can overlap. Review the actual evidence before counting a part as fixable. Use `--list` to see matching IDs and `--part` to get a complete row.
4. For each group report the stage that needs work, any independent blockers and the precise next check. An item can have a verified symbol and a rejected footprint. Preserve the evidence for each separately. Do not sign off an entire family based on the sample.

Work in the component repository. Follow the [component workflow](AGENT_GUIDE.md), [KiCad library guide](KICAD_LIBRARY_GUIDE.md) and [intake instructions](../ADDING_COMPONENTS.md). Preserve existing changes. Return the updated queue, source changes, test results and unresolved questions. Leave shared packaging until the reviewed batch is ready.

## What was audited

The 20–21 December 2026 run `2026-12-20_16-11-52_308551` recorded 2,529 completed builds, 678 CAD reviews, one separate build failure and five aliases. This assignment covers the 678 reviews only. The source and working KiCad selections agreed for every review. Existing assets matched their recorded file hashes. Those checks establish what was generated. Manufacturer fit still needs the checks in each row.

| Group | Assets when flagged | Required decision | Original | Pilots | Left |
|---|---|---|---:|---:|---:|
| A | Machine and hand footprints | Verify the symbol pin by pin against both footprints | 153 | 2 | 151 |
| B | Symbol | Verify the existing symbol and find the exact land pattern | 19 | 2 | 17 |
| C | Machine footprint | Verify pad numbering, add the symbol and check hand availability | 10 | 2 | 8 |
| D | None | Establish PCB applicability, then verify the full set | 496 | 2 | 494 |
| **Total** | | | **678** | **8** | **670** |

### Read the queue

Run from the repository root in PowerShell. Import as UTF-8 text to keep long IDs and part numbers intact.

```powershell
$rows = Import-Csv -LiteralPath queue/terra_cad_review.csv -Encoding UTF8
$rows | Group-Object status,group | Select-Object Count,Name
$rows | Where-Object { $_.status -eq 'open' } | Select-Object -First 3 |
    Format-List id,check,edit_start,machine_solder,machine_pad_numbers,installed_symbol_leads,local_pdf
```

| Live status | Action |
|---|---|
| `open`, `manual`, `definition`, `applicability` | Check the exact ID and the original restrictions. Use the intake path for YAML definitions. |
| `blocked` | Keep the safety restriction until each documented issue has been resolved. |
| `complete`, `pilot_complete` | Check for regressions with `--verify`. Preserve validated selections. |
| `partial_approved` | Preserve the exact approved subset. Missing assets are documented. |
| `not_applicable` | Verify the supported non-PCB predicate, reason and absence of assets. |

- **Find the part** by `id`. The source is `parts_source/<id>/working.yaml`. Inspect the live `parts/<id>/working.yaml` and `parts/<id>/data/kicad/manifest.json` before changing it. Preserve any newer verified work. `group`, `initial_missing`, `original_issues` and `fallback_disabled_at_start` describe the original review.
- **Read `work` and `check` together.** The three selected master columns and generated pin and pad lists reflect the handoff state, including the eight fixes. Pad numbers follow file order. Repeated numbers can be electrically common. Inspect unnumbered pads for paste, mounting holes or other mechanical features. Compare with `catalogue_pins` and the actual drawing.
- **Trace identity and dimensions.** `mpn` is the catalogue manufacturer part number where populated. `id_suffix` is taxonomy level 15. A product link or stock search can point to a different device. Check suffix, ordering table and drawing revision. The 158 rows with local PDFs include shared documents. File presence alone proves no match. Use the browser for missing manufacturer evidence. The 10 × 5 mm SVG default appears in 276 records, including 259 with no other listed dimensions. Never size a land pattern from that default.
- **Treat leads as search terms.** Installed names were checked locally. Similar names, project history and family patterns can have different pinouts, pad sizes or orientation. A blank lead means further research. Multiple entries are separated by ` | `. Review the source behind `source_evidence` and identify the exact page or figure used.
- **Edit the generating source.** `edit_start` gives a starting file. Search for the full ID and inspect later overrides, especially `working_oomp_populate_unmatched_extra.py`. Family overrides run before final defaults in `working_oomp_populate_kicad.py`. Explicit selections, including blanks, matter. Prefer a narrow mapping until the entire family is proven. Regenerate the tracked source YAML and local assets. Direct edits to generated files disappear on rebuild.

## What to check when a package is blocked

| Problem | Next check and decision |
|---|---|
| Body touches default silkscreen | Accept the stock artwork. Check copper, mask, paste, pin 1, courtyard and mating clearances independently. Never block solely on body-to-ink overlap. |
| Courtyard, pads or holes | Measure the maximum assembly outline, leads, tolerances and recommended lands. Check plated finished holes against the maximum lead diagonal plus required fit. A courtyard violation needs a placement check even if the pads match. Never infer a safe drill by rounding. |
| Mounting holes and slots | Split plated and unplated, then round and slotted. Keep the exact finished dimensions and axis. Require a verified master or an approved fabrication specification for clearance, annulus, mask and slot ends. NPTH holes stay unnumbered. |
| Grouped pin numbers | Inspect the actual symbol pin numbers and pad list. For TL431 variants, prove connectivity at individual pads by a KiCad netlist or use a verified explicit-pin symbol. A literal bracketed string alone cannot prove connectivity. Check reference, cathode, NCs and package fit for every suffix. |
| Off-board item | Check the exact exception and verify the separate mating header still needs PCB CAD. |
| Connector or switch with ambiguous identity | Start with the BOM order code and supplier drawing. Compare mounting side, contact pairs, keying, pitch, retention holes and edge offsets. For 4UCON separate the two pitch families and check each pole count, end walls and pin 1. |
| Missing or temporary evidence | Search local records before downloading. Preserve the manufacturer link, revision, page, drawing code and measured values in durable evidence. Follow the component guide for approved PDF capture. A path under `tmp/` can disappear. Keep a reliable citation even when local redistribution is unavailable. |

Before changing a generator, check [reviewed masters](../config/kicad_reviewed_masters.csv), family extras, [reviewed overrides](../working_oomp_populate_kicad_reviewed.py) and the final [KiCad guards](../working_oomp_populate_kicad.py). Resolve conflicting sources in the owning definition. A queue edit has no effect on generation. Preserve unrelated render, web, drawing and label assets. Avoid one-off scripts that replace generated pages or strip metadata. Correct unsafe previews at the source and rerun only the affected actions. Verify a second rebuild retains the correction.

## Worked examples

### Pilot A

**Reopened timer footprints.** The [NE555](https://www.ti.com/lit/ds/symlink/ne555.pdf) and [TLC555](https://www.ti.com/lit/ds/symlink/tlc555.pdf) pin evidence remains a starting point. Check GND, TRIG, OUT, active-low RESET, control, threshold, discharge and VCC against the exact ordering code. Never apply the single-timer mapping to TS556.

The 5.00 mm maximum TI D0008A body reaches the stock SOIC-8 silk inner edge at Y ±2.50 mm. The owner accepts this artwork. Check pad geometry, orientation and the courtyard separately. The trial uses only a temporary copy of the timer selection.

### Pilot B

**6 V resettable fuses**. In [fuse extras](../working_oomp_populate_fuse_extra.py) keep the two-terminal `Device:Polyfuse` explicit for both IDs. Use the official Fuse family lands. These generic records assume standard chip terminations. Check the chosen vendor's recommendation before substituting a specific orderable part.

| Rating and size | Machine master | Hand suffix appended to machine name | Machine pad → hand pad, mm | Absolute X centre, mm |
|---|---|---|---|---|
| 0.5 A / 1 A, 0805 | `Fuse:Fuse_0805_2012Metric` | `_Pad1.15x1.40mm_HandSolder` | 0.975 × 1.40 → 1.15 × 1.40 | 0.9375 → 1.025 |
| 2 A / 4 A, 1210 | `Fuse:Fuse_1210_3225Metric` | `_Pad1.42x2.65mm_HandSolder` | 1.25 × 2.65 → 1.425 × 2.65 | 1.40 → 1.4875 |

Both variants have pads 1 and 2. Read coordinates from the master because the 1210 hand filename rounds the pad width. Keep unrated records, holders and disposable fuses separate.

### Pilot C

**330 Ω and 510 Ω convex 4×0402 arrays**. In [array extras](../working_oomp_populate_resistor_array_extra.py) record the eight passive pins, select `Device:R_Pack04` and make `Resistor_SMD:R_Array_Convex_4x0402` explicit. Disable project fallback. The generic records assume four isolated resistors, following the 47 kΩ 4D02 example in that file. A bussed array would be incompatible.

Check opposite pads in pairs 1–8, 2–7, 3–6 and 4–5. The two columns are at X ±0.50 mm, with rows at Y ±0.75 and ±0.25 mm. No separate official hand master was installed. The empty hand slot produces an advisory and both manifests are complete. Verify convex terminals, topology and the named manufacturer's numbering for each variant.

### Pilot D

**3.0 and 3.2 mm round plated holes**. In [KiCad defaults](../working_oomp_populate_kicad.py) limit the selection to those exact diameters, round style and plated construction. Assume a single electrically connectable annulus. Select `Mechanical:MountingHole_Pad` and use the same through-hole geometry in both variants.

| Drill | Master | Copper diameter |
|---|---|---:|
| 3.0 mm | `MountingHole:MountingHole_3mm_Pad` | 6.0 mm |
| 3.2 mm | `MountingHole:MountingHole_3.2mm_M3_Pad` | 6.4 mm |

Each has one circular plated through pad numbered 1 with copper and mask on both sides and no extra vias. Check screw and copper clearance in use. Keep unplated holes electrically isolated. Preserve exact drill sizes, including 3.302 mm. Slots require width, length, orientation and plating evidence. Historical eyelet footprints are unsafe substitutes.

## Cases needing a separate decision

| Queue filter or part | What to resolve |
|---|---|
| 17 manual 4UCON blocks | Separate 3.5 mm pitch, 16–24 poles, from 5 mm pitch, 17–24 poles. Compare the first-to-last pin span calculated in each row with the drawing. Check drill, pin offset, end walls, wire entry and pin 1. A shorter block stretched to fit misses those details. Nine already have a symbol. |
| SHOU HAN TYPE-C-16PIN-2MD-073 | Reconcile the 16 named contacts with the 12 PCB lands and four shell mounts. Verify the paired contacts, slots and board edge. Exclude the G-Switch variant. |
| CP2102-GMR | Use the original CP2102 pin table, including exposed ground 29. Exclude CP2102N. Verify all 28 perimeter pins, paste and thermal pad on the existing footprint. |
| Three `definition` rows | Resolve ADS7128IRTER thermal land and paste, PRTR5V0U2F SOT886 mask clearance and MBR120VLSFT1G SOD-123FL termination. Page references are in `check`. Validate the definition with `python action_generate.py --check --exact --filter $id`. Follow the intake workflow for its assets. |
| 12 MHz crystal, PESD0402 and W25Q16JVUXIQ | Resolve the regular versus small GND24 symbol against the pin table. Identify a valid polymer suppressor symbol for the missing TVS master. Recheck the flash's 32 Mbit symbol against the actual 16 Mbit part and confirm the USON drawing before choosing an alternate footprint. |
| Yellow 16×2 LCD and 4.7 µF 3216 tantalum | Resolve suspect catalogue identities before relying on stock links. Check whether the LED listing describes the whole LCD. Confirm capacitance and case code for the tantalum. |
| 23 `applicability` rows | Identify what actually solders to the PCB. A free-hanging plug may mate to a different board header. Examine heatsinks, wire, contacts, shunts, RF assemblies and breadboard individually. |

The [builder](kicad_library_agent.py) accepts explicitly non-PCB cable components, panel sockets, prepared OOBB headers and the named accessory exceptions. Supply `pcb_mountable: false`, `kicad.applicability: not_applicable`, a reason and no PCB assets. Preserve taxonomy and fallback guards.

## Rebuild and sign off one ID

1. Record the original state, identity evidence and proposed mapping. Compare pin functions, NC pins, exposed pads, pin 1, orientation, pad dimensions and spacing. Include drill, paste, mask, mounting clearance or edge offsets where relevant. For a generic item document the specific generic assumption.
2. Change the source and inspect the diff. Select a separate official hand master for SMD where available. Leave hand blank when unavailable and record the advisory. Through-hole variants may share geometry. Avoid fabricated pad growth. Inspect existing shared SMD selections individually.
3. For a **legacy** record use this focused rebuild only after making a supported change. Set the ID to the exact PCB part being resolved. This example expects a complete symbol and machine footprint. For an unresolved row check for `needs_review` and the expected retained or suppressed assets instead. Use the intake path for definition rows.

```powershell
$id = Read-Host 'Exact OOMP ID being resolved'
@'
from pathlib import Path
import sys, yaml, working_oomp_populate, working_oomp
from kicad_agents.kicad_library_agent import Masters, build_part, library_current, project_candidates

key = sys.argv[1]
directory = Path("parts") / key
source = Path("parts_source") / key / "working.yaml"
assert source.is_file() and source.parent.name == key
working_oomp_populate.main(exact_part_id=key)
working_oomp.main(exact_part_ids=[key], regenerate_pngs=False)
part = yaml.safe_load((directory / "working.yaml").read_text(encoding="utf-8"))
assert part["kicad"] == yaml.safe_load(source.read_text(encoding="utf-8"))["kicad"]
masters = Masters()
history = project_candidates(Path("parts"))
m = build_part(directory, masters, history)
print(key, m["status"], m["issues"])
print([(a["kind"], a["source"]) for a in m["assets"]])
assert m["status"] == "complete"
assert {"symbol", "machine_solder"} <= {a["kind"] for a in m["assets"]}
assert library_current(part, directory, masters, history)
'@ | python -X utf8 - $id
if ($LASTEXITCODE -ne 0) { throw "Inspect this part before continuing" }
git diff -- "parts_source/$id/working.yaml"
```

4. Inspect the generated symbol and each pad against the drawing and chosen master. Verify the OOMP ID and machine footprint link, expected hand decision and every number, including shared pins and intentional omissions. A green freshness check alone cannot detect an incorrect physical selection. Use the separate exception criteria above for a supported non-PCB part.
5. Add regression coverage for any new family rule and a close variant it must exclude. Run the focused tests below. Confirm the KiCad test ran without a skip.

```powershell
python -B tools/run_component_tests.py -q -rs kicad_agents/tests/test_cad_review.py kicad_agents/tests/test_cad_decisions.py kicad_agents/tests/test_cad_review_pilots.py kicad_agents/tests/test_reviewed_masters.py kicad_agents/tests/test_kicad_libraries.py kicad_agents/tests/test_terra_kicad_gates.py kicad_agents/tests/test_kicad_pin_remap.py kicad_agents/tests/test_terra_repair.py
```

6. Reread the queue before saving. Update only the reviewed IDs and preserve original audit fields, CSV quoting and UTF-8. Record the current outcome, selected masters, generated pins and pads. In `result_evidence` include the source and page, measurements, pin mapping, hand decision, tests and any independent blockers. Keep the blocked decision entry and latest checkpoint consistent. Leave earlier history intact.
7. Run `python -X utf8 -m kicad_agents.cad_review --verify` after the batch. Investigate each consistency error. If the queue changed during verification, rerun against a stable copy. Record the number of resolved, blocked and pending IDs separately. Report blocked rows with retained assets using `--status blocked --topic retained --list`. The packager includes partial assets from review manifests, so inspect those rows before any shared release.
8. Leave shared packaging untouched during review. Use a temporary destination for subset tests. A clean verification checks files and selections. Physical sign-off still requires the documented pin, land and assembly checks.
