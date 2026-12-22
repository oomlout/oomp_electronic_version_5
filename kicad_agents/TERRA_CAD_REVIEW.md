# KiCad review handoff for Terra

**Start with the [678-part queue](../queue/terra_cad_review.csv).** Eight worked examples are complete. Take the remaining 670 by exact ID. Begin with the three single timers, then the three 4×0402 networks and the two generic resettable fuses. Check the evidence for each variant before reusing a selection. If a drawing or pin assignment is unresolved, record the exact question and continue with the next ID.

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
$rows | Where-Object { $_.status -eq 'open' -and $_.family -eq 'ic/timer' } |
    Format-List id,check,edit_start,machine_solder,machine_pad_numbers,installed_symbol_leads,local_pdf
```

| Status at handoff | Count | Next action |
|---|---:|---|
| `pilot_complete` | 8 | Compare with the examples below. Keep as regression cases. |
| `open` | 625 | Investigate by family. Some have no exact installed master or reliable identity. |
| `manual` | 19 | Keep project fallback disabled. Require direct evidence for the precise variant. |
| `definition` | 3 | Use the YAML definition and intake path in `edit_start`. Fallback is also disabled here. |
| `applicability` | 23 | Decide how the item physically attaches before assigning PCB assets. |

- **Find the part** by `id`. The source is `parts_source/<id>/working.yaml`. Inspect the live `parts/<id>/working.yaml` and `parts/<id>/data/kicad/manifest.json` before changing it. Preserve any newer verified work. `group`, `initial_missing`, `original_issues` and `fallback_disabled_at_start` describe the original review.
- **Read `work` and `check` together.** The three selected master columns and generated pin and pad lists reflect the handoff state, including the eight fixes. Pad numbers follow file order. Repeated numbers can be electrically common. Inspect unnumbered pads for paste, mounting holes or other mechanical features. Compare with `catalogue_pins` and the actual drawing.
- **Trace identity and dimensions.** `mpn` is the catalogue manufacturer part number where populated. `id_suffix` is taxonomy level 15. A product link or stock search can point to a different device. Check suffix, ordering table and drawing revision. The 158 rows with local PDFs include shared documents. File presence alone proves no match. Use the browser for missing manufacturer evidence. The 10 × 5 mm SVG default appears in 276 records, including 259 with no other listed dimensions. Never size a land pattern from that default.
- **Treat leads as search terms.** Installed names were checked locally. Similar names, project history and family patterns can have different pinouts, pad sizes or orientation. A blank lead means further research. Multiple entries are separated by ` | `. Review the source behind `source_evidence` and identify the exact page or figure used.
- **Edit the generating source.** `edit_start` gives a starting file. Search for the full ID and inspect later overrides, especially `working_oomp_populate_unmatched_extra.py`. Family overrides run before final defaults in `working_oomp_populate_kicad.py`. Explicit selections, including blanks, matter. Prefer a narrow mapping until the entire family is proven. Regenerate the tracked source YAML and local assets. Direct edits to generated files disappear on rebuild.

## Worked examples

### Pilot A

**TI NE555DR and TLC555CD**. Both already had `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm` selected for each soldering mode. In [unmatched extras](../working_oomp_populate_unmatched_extra.py) the exact ID entries now select `Timer:NE555D` and `Timer:TLC555xD` respectively. The KiCad D-package defaults match the catalogue body and pitch. The existing two footprint slots use identical geometry.

Check the flattened symbol against the catalogue's eight pins in order. They are 1 GND, 2 TRIG, 3 OUT, 4 active-low RESET, 5 control, 6 threshold, 7 discharge and 8 VCC. KiCad labels the control pin CONT and the threshold pin THRES. Both generated footprints retain pads 1–8. These checks used the local records and installed masters. The master references are [NE555](https://www.ti.com/lit/ds/symlink/ne555.pdf) and [TLC555](https://www.ti.com/lit/ds/symlink/tlc555.pdf).

**Next** — Verify SA555DR against `Timer:SA555D`, and TLC555CDR and TLC555IDR against `Timer:TLC555xD`. Check each suffix and package. TS556IDTTR is a dual 14-pin timer and needs its own mapping.

### Pilot B

**6 V resettable fuses**. In [fuse extras](../working_oomp_populate_fuse_extra.py) keep the two-terminal `Device:Polyfuse` explicit for both IDs. Use the official Fuse family lands. These generic records assume standard chip terminations. Check the chosen vendor's recommendation before substituting a specific orderable part.

| Rating and size | Machine master | Hand suffix appended to machine name | Machine pad → hand pad, mm | Absolute X centre, mm |
|---|---|---|---|---|
| 0.5 A / 1 A, 0805 | `Fuse:Fuse_0805_2012Metric` | `_Pad1.15x1.40mm_HandSolder` | 0.975 × 1.40 → 1.15 × 1.40 | 0.9375 → 1.025 |
| 2 A / 4 A, 1210 | `Fuse:Fuse_1210_3225Metric` | `_Pad1.42x2.65mm_HandSolder` | 1.25 × 2.65 → 1.425 × 2.65 | 1.40 → 1.4875 |

Both variants have pads 1 and 2. Read coordinates from the master because the 1210 hand filename rounds the pad width. **Next** — Check the unrated `electronic_fuse_0805_resettable` and `electronic_fuse_1210_resettable` in D. They also need a symbol. Keep holders and disposable fuses separate.

### Pilot C

**330 Ω and 510 Ω convex 4×0402 arrays**. In [array extras](../working_oomp_populate_resistor_array_extra.py) record the eight passive pins, select `Device:R_Pack04` and make `Resistor_SMD:R_Array_Convex_4x0402` explicit. Disable project fallback. The generic records assume four isolated resistors, following the 47 kΩ 4D02 example in that file. A bussed array would be incompatible.

Check opposite pads in pairs 1–8, 2–7, 3–6 and 4–5. The two columns are at X ±0.50 mm, with rows at Y ±0.75 and ±0.25 mm. No separate official hand master was installed. The empty hand slot produces an advisory and both manifests are complete. **Next** — Check 10 kΩ, 100 kΩ and 1 MΩ individually. Verify convex terminals, topology and the named manufacturer's numbering where available.

### Pilot D

**3.0 and 3.2 mm round plated holes**. In [KiCad defaults](../working_oomp_populate_kicad.py) limit the selection to those exact diameters, round style and plated construction. Assume a single electrically connectable annulus. Select `Mechanical:MountingHole_Pad` and use the same through-hole geometry in both variants.

| Drill | Master | Copper diameter |
|---|---|---:|
| 3.0 mm | `MountingHole:MountingHole_3mm_Pad` | 6.0 mm |
| 3.2 mm | `MountingHole:MountingHole_3.2mm_M3_Pad` | 6.4 mm |

Each has one circular plated through pad numbered 1 with copper and mask on both sides and no extra vias. Check screw and copper clearance in use. **Next** — Keep unplated holes electrically isolated. Preserve exact drill sizes, including 3.302 mm. Slots require width, length, orientation and plating evidence. Historical eyelet footprints are unsafe substitutes.

## Cases needing a separate decision

| Queue filter or part | What to resolve |
|---|---|
| 17 manual 4UCON blocks | Separate 3.5 mm pitch, 16–24 poles, from 5 mm pitch, 17–24 poles. Compare the first-to-last pin span calculated in each row with the drawing. Check drill, pin offset, end walls, wire entry and pin 1. A shorter block stretched to fit misses those details. Nine already have a symbol. |
| SHOU HAN TYPE-C-16PIN-2MD-073 | Reconcile the 16 mating contacts with 12 PCB tails and four shell mounts. Document the joined contacts, slots and board edge. Exclude the G-Switch variant. |
| CP2102-GMR | Use the original CP2102 pin table, including exposed ground 29. Exclude CP2102N. Verify all 28 perimeter pins, paste and thermal pad on the existing footprint. |
| Three `definition` rows | Resolve ADS7128IRTER thermal land and paste, PRTR5V0U2F SOT886 mask clearance and MBR120VLSFT1G SOD-123FL termination. Page references are in `check`. Validate the definition with `python action_generate.py --check --exact --filter $id`. Follow the intake workflow for its assets. |
| 12 MHz crystal, PESD0402 and W25Q16JVUXIQ | Resolve the regular versus small GND24 symbol against the pin table. Identify a valid polymer suppressor symbol for the missing TVS master. Recheck the flash's 32 Mbit symbol against the actual 16 Mbit part and confirm the USON drawing before choosing an alternate footprint. |
| Yellow 16×2 LCD and 4.7 µF 3216 tantalum | Resolve suspect catalogue identities before relying on stock links. Check whether the LED listing describes the whole LCD. Confirm capacitance and case code for the tantalum. |
| 23 `applicability` rows | Identify what actually solders to the PCB. A free-hanging plug may mate to a different board header. Examine heatsinks, wire, contacts, shunts, RF assemblies and breadboard individually. |

The current `build_part` exception accepts explicitly non-PCB connectors in the supported crimp, housing, panel socket or prepared OOBB header categories only. It needs `pcb_mountable: false`, `kicad.applicability: not_applicable`, a reason and no PCB assets. Check the exact predicates in [the builder](kicad_library_agent.py). For other off-board items record the decision needed and leave the review open. Preserve taxonomy, existing assets and fallback guards.

## Rebuild and sign off one ID

1. Record the original state, identity evidence and proposed mapping. Compare pin functions, NC pins, exposed pads, pin 1, orientation, pad dimensions and spacing. Include drill, paste, mask, mounting clearance or edge offsets where relevant. For a generic item document the specific generic assumption.
2. Change the source and inspect the diff. Select a separate official hand master for SMD where available. Leave hand blank when unavailable and record the advisory. Through-hole variants may share geometry. Avoid fabricated pad growth. Inspect existing shared SMD selections individually.
3. For a **legacy** record, use this focused rebuild after making the change. Replace the example ID with the one just edited. It writes that part's source, working files and KiCad assets. Run from the repository root with the KiCad installation available. The definition rows use the intake path above.

```powershell
$id = 'electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr'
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
python -m pytest -q -rs kicad_agents/tests/test_cad_review_pilots.py kicad_agents/tests/test_kicad_libraries.py kicad_agents/tests/test_terra_kicad_gates.py kicad_agents/tests/test_kicad_pin_remap.py kicad_agents/tests/test_terra_repair.py
```

6. Update the row's status to `complete`, supported `not_applicable` or `blocked`. Keep original fields and the eight pilots intact. Refresh the selected masters and generated pin and pad columns. Use `result_evidence` for the drawing revision and page, pin mapping, checked dimensions, hand decision, tests and any blocker or link to detailed notes. Preserve UTF-8 CSV quoting. Keep a count by status so work can resume by ID.
7. Return a list of changed IDs, verified outcomes, exceptions and remaining decisions. When the complete catalogue is ready to publish, package all current parts together with `python -m kicad_agents.kicad_library_agent --package-only`. Use a temporary destination for subset tests. Keep the shared library intact while iterating.

## Handoff verification

The [pilot tests](tests/test_cad_review_pilots.py) rebuild from catalogue definitions without project history. They compare generated pads with installed masters, check pin functions and pairing, exercise plating boundaries and package the eight examples in a temporary directory. The result was **8 parts, 22 assets, 0 reviews**. All eight live manifests also passed `library_current` with local project history. The focused suite passed 15 tests.

The queue is a snapshot. The original run summary remains historical. No shared package, navigation, rendering or project conversion was run for this handoff. The examples establish reproducible catalogue mappings. Specific production substitutions still require manufacturer drawing and board-clearance checks.
