# How complete is a part?

Open the [catalogue summary](../report/part_completeness.md), [10-part sample](../report/part_completeness_sample.md) or [filterable checklist](../report/part_completeness.csv). These snapshots cover the local catalogue on 26 December 2026. Use the script to refresh them after a build.

**91.6/100 average, 100 median, 1,880 of 3,209 parts complete.** The full scan covers all 31 families. Five redirect folders were excluded.

The [A–G review](../report/part_approval_progress.md) brought 639 more parts to 100 and improved another 155 scores. **112 capacitors** still lack only a link. Check the exact voltage, dielectric, package and value against the ordering table before publishing. The [decision log](../report/part_approval_progress.csv) records scores and evidence for every approved ID.

Across the full inventory, **222 ICs** failed the structured pin check and **727 parts** lack both an accepted local sheet and an accepted README datasheet link. These groups overlap and include queued parts. Use the [priority list](../report/part_priorities.md) for work outside the queue.

## Run the audit

From the repository root, use Python with PyYAML. The audit reads the working tree offline. It writes only the requested reports. A full scan can take several minutes.

```powershell
python action_audit_parts.py electronic_resistor_0603_10000_ohm
python action_audit_parts.py --family ic --sample 10 --seed 42
python action_audit_parts.py --sample 10 --seed 42 --markdown report/part_completeness_sample.md
python action_audit_parts.py --all --markdown report/part_completeness.md --csv report/part_completeness.csv
```

Supply multiple IDs separated by spaces for side-by-side review in one file. Use `--family resistor_array` to select that exact family. The sample draws without replacement from sorted folders using the seed. The full scan counts each part once, excludes the build's verified JST PH redirects and keeps missing or unreadable records visible. The unit of analysis is a folder under `parts/`. Unbuilt intake requests are outside this inventory.

## Reading a score

**100 means all applicable checks passed.** A part scores the nearest integer to 100 × earned points ÷ applicable points. The catalogue average gives each part equal weight. The status highlights consequential gaps even on a high-scoring record.

| Status | Meaning |
| --- | --- |
| Invalid | The record is unreadable or its identity is inconsistent. Fix this first. Unreadable records score zero. |
| Review | Missing dimensions, required pins, required maker or MPN, core KiCad files or completion status, README identity or web identity. Also triggered when both local PDF and README link fail. |
| Gaps | Other applicable checks are missing. |
| Complete | All applicable checks pass. |

The weighting is a proposed catalogue policy. Engineering, evidence and CAD receive 65 points because identifying the right package, checking a pinout and tracing a specification matter when selecting a component. A missing label costs two. Presence checks can help prioritise research. Approval for purchasing or board layout still requires independent review.

| Area | Maximum | What earns points |
| --- | ---: | --- |
| Identity | 15 | Ordered taxonomy, folder and working ID agree, including IC layout (8). Readable name (4). Short code and three words (3). |
| Engineering | 25 | Positive numeric length and width (8). A family specification (9). Structured pins with unique numbers, names and types (8). |
| Evidence | 20 | A local PDF starting with `%PDF-` (8). A README link to the published file or a recognised datasheet URL (5). A document, drawing, cited PDF page, datasheet note or JLCPCB page record (7). |
| Sourcing | 10 | Manufacturer and printed MPN where required (5). Product URL or distributor number with URL (5). |
| KiCad | 20 | Matching manifest ID and SHA-256 for the symbol (8) and machine footprint (8). Complete manifest status (4). |
| Catalogue | 10 | README contains the ID (2). Parsed web index has the same ID (3). Dimensioned or assembly SVG (3). Either drawer label SVG (2). |

## Why the checklist varies

- **Generic parts.** The maker and MPN check applies to ICs and records with a manufacturer at taxonomy level 14. Legacy exact parts using other levels may escape this check. A supplier example can support a generic listing. Keep its ratings attached to that example.
- **Engineering.** Resistors and arrays need resistance plus tolerance, power or current. Capacitors need capacitance and rated voltage. Connectors can use connector details or pitch and pin count. Other electrical families use a populated electrical property or a recognised JLCPCB rating. Heatsinks, wires and prototyping items skip this check. A single property is a minimum for searchability. The check cannot establish that all important limits are known.
- **Pins.** The script checks the families in `PIN_FAMILIES` and parts explicitly marked polarised, except CAD-exempt items. Straight 2.54 mm through-hole headers need exactly the numbered contacts in the ID, including the one-pin variant. Other checked parts require at least two distinct terminals. Common numbered IC packages also require the sequence from 1 to the package count. Special pad conventions can need manual review. A symbol alone does not populate the searchable pin list. Generic two-terminal LEDs use the [documented convention](../kicad_agents/ASTRA_PART_INTAKE.md#generic-two-terminal-indicator-leds) and skip commercial, ratings and datasheet checks.
- **Mechanical items.** Mounting holes use size, shape and plating. They skip sourcing, PDF evidence and drawer labels. KiCad exemptions require a matching manifest ID, a reason, no assets and the same exemption in the working record. Partial approval earns credit for existing checked assets. A separate hand-solder footprint and studio render are optional.
- **Document access.** The script looks for the published PDF, the part's source PDF, a direct shared owner, the source-file store or an intake PDF. It recognises the repository's `datsheet.pdf` spelling. A source file alone earns no public link credit. A README link to a shared PDF requires a [reviewed variant](../config/shared_datasheets.json), matching manufacturer and MPN, direct ownership and the reviewed PDF hash. A linked online sheet alone earns no local file credit. A PDF header check cannot establish parseability or variant coverage. URLs are checked offline. SVG checks look for the opening tag. Hash matches demonstrate file consistency only.

The criteria draw on [Adding components](../ADDING_COMPONENTS.md), the [intake evidence checks](../config/zcode_part_details/README.md), [shared PDF ownership](../action_dedupe_datasheets.py), [IC taxonomy](../component_taxonomy.py) and the [KiCad review](../report/cad_review_2026_12_22.md). The [script](../action_audit_parts.py) holds the point values and [tests](../tests/test_part_completeness.py) exercise the rules.

### Maintaining shared links

For a part with `oomp_datasheet_common_with`, check the preferred MPN and ratings against the owner's tracked PDF. Record the ID, MPN and one-based PDF page under its owner in [shared_datasheets.json](../config/shared_datasheets.json). Use `hold` with the reason in place of `page` if the table omits the variant. The [resolver](../shared_datasheets.py) checks the manufacturer, MPN, direct ownership and file hash before the page generator can publish a shared link. Existing local sheets and explicit datasheet URLs take precedence. When replacing an owner's PDF, recheck the entire group and its page references before updating the hash.

## Examples from the working tree

| Part | Score | What to do |
| --- | ---: | --- |
| [100 nF 0603 capacitor](../parts/electronic_capacitor_0603_100_nano_farad/) | 100 | Use as a reference for recording a dielectric, voltage, dimensions and datasheet. |
| [10 kΩ 0603 resistor](../parts/electronic_resistor_0603_10000_ohm/) | 100 | The page links the UNI-ROYAL family PDF and cites page 4 for the preferred 0603WAF1002T5E. It now earns 87 of 87 applicable points. |
| [ATmega328P-AU](../parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/) | 91 | The 32 pins and CAD are present. Capture operating limits such as supply voltage in structured fields. |
| [SK6805-EC15](../parts/electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15/) | 75 | Inspect the interrupted build. The PDF and KiCad files exist. The part page, web index, drawing, label and structured specifications need work. |
| [16×2 yellow LCD](../parts/electronic_display_lcd_character_16_by_2_backlight_yellow/) | 24 | Identify the actual module first. The README records a blocker. A standard-looking 16×2 display cannot establish the pinout or mounting dimensions. |

## Turn the checklist into a work list

The [sorted inventory](../report/part_inventory.csv) gives every ID a position. It puts used parts with gaps first, followed by incomplete parts without measured usage, complete parts and the excluded queue. Only the first section has a usage priority. The [research groups](../report/part_batches.csv) combine eligible parts by family, manufacturer, selected series or subtype and matching gaps. A project counts once within a group. A group with zero measured projects can still benefit from a sheet obtained for a related used part.

The [reviewed additions](../config/component_reviews.json) specify identity checks, ratings and citations for individual parts. Supplier listing details can support a preferred variant's specifications. They do not qualify as document references. Direct links to source-only PDFs and to reviewed published family files must also pass the [PDF registry](../config/shared_datasheets.json) checks. A published file flagged with `datasheet_warning` is reported as `mismatched` and earns no local PDF credit. Replace the file, verify coverage and remove the warning in the review record together.

Open the [first 25 priorities and batch opportunities](../report/part_priorities.md) or [filter the full list](../report/part_priorities.csv). The score measures completeness. The rank measures how widely a fix would be seen in current project records. A part used once in 100 designs comes before a part used 200 times in one design.

Refresh both reports from the repository root after a build. The [ranking script](../action_prioritise_parts.py) checks catalogue IDs against the CSV. Edits within an existing ID require a fresh audit too.

```powershell
python action_audit_parts.py --all --markdown report/part_completeness.md --csv report/part_completeness.csv
python action_prioritise_parts.py
```

The second command expects the sibling checkout `../oomp_electronic_project_version_5`. Pass `--projects PATH` to use another location. It counts confirmed matches in each project's `data/generated_data/project.json`, following the project's `kicad_agents/project_usage_action.py`. A project folder counts once per part. Placements count distinct source file and reference pairs within that project, excluding DNF, BOM exclusions and raw duplicates of classified mounting holes. Projects can overlap across parts. The batch totals count distinct projects across each batch.

The script excludes all IDs in [queue CSVs](../queue/), including closed CAD rows. It joins the remaining [intake ranks](../queue/recommended_parts_ranked.md) to [assigned IDs](../queue/terra_intake_progress.md) and checks open JSON requests for explicit IDs. Unassigned descriptions cannot be matched reliably. Complete parts are omitted. A blank rank means there was no confirmed match in the available extracts. The sort uses distinct projects first and placement count second. Only exact ties use status, then lower score and alphabetical ID.

### Investigate a gap

1. Filter the CSV to `status = Review` and a family you use. Investigate `readme`, `web`, `pins` and `manifest` gaps before trusting a design. Use the exact ID command to inspect the missing points.
2. Filter to `gaps = link` for parts one change away from full coverage. Check the source sheet against the ordered variant before exposing it through the shared template. Look at `pdf_location` and the notes for broken shared ownership.
3. Filter to `pdf = gap` and `link = gap` for evidence research. Reuse a verified family drawing only where the listed variants are covered. Keep unresolved gaps visible.
4. Update the appropriate source definition using the [component guide](../ADDING_COMPONENTS.md), regenerate and rerun the audit. Compare the same IDs and rule set. Never add a guessed value to move the score.
