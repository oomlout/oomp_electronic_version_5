# Component engineering drawings

## Build and inspect

Before building a ranked definition use [the drawing input check](INGESTION_TOOLS.md#make-and-review-one-definition) to review the envelope, pins, mounting information and candidate KiCad selections.

Run from the repository root with the normal KiCad and Inkscape tools installed.

1. Edit the source definition under `config/zcode_part_details/<id>/working.yaml`. Check the exact manufacturer order, pin numbering, drawing page, units, tolerances and mounting face. Keep the source PDF with the definition.
2. For one part, run `python action_make_all.py --part <id> --defer-kicad-package --defer-navigation`. This refreshes its source, CAD, drawings, README, labels and web index. Omit the two defer options when updating shared libraries and navigation.
3. Inspect `parts/<id>/data/drawings/contact_sheet.png`, then open the vector views and `a4.pdf`. Check pin 1, polarity, repeated and unnumbered contacts, actual pitch, scale and clipping against the original evidence. Print A4 landscape at actual size. The written dimensions take precedence.
4. Read `data/drawings/manifest.json` for the source, selected footprint, CAD status, available symbols, gaps and file hashes. Inspect `drawing_handoff` in the part record for assembly restrictions. A drawn footprint does not clear an assembly hold.
5. The full `python action_make_all.py` publishes the catalogue and writes `report/drawing_coverage.csv` and `.json`. Run `python -m kicad_agents.drawing_audit` after an interrupted build to inventory existing files without generating artwork. The report covers built electronic parts and intake definitions awaiting their first build. It counts files, not engineering approvals. Missing optional or specialist views can be expected.

For a drawing-only retry on an intake part or a classic part with a current build recipe, use `python -m kicad_agents.engineering_action --part <id>`. This reads the generated record and local CAD. It does not reimport changes to source definitions or refresh downstream pages.

## Classic electronic parts

The next normal build or no-render build plans the migration for each part. A single-part refresh uses `python action_make_all.py --part <id> --no-render --defer-kicad-package --defer-navigation`. Old recipes continue to work while an earlier run finishes. A standalone SVG pass no longer owns dimensions for a migrated part.

[The classic drawing selector](../helper/dimension/classic.py) sets `part_page.dimension_route`. The engineering action rechecks the evidence after CAD on every build, even when a pinout thumbnail already exists.

| Route | Published result |
| --- | --- |
| `reviewed` | Exact order review or matching family profile. Use the cited drawing for tolerances and features. |
| `catalogue_reference` | Nominal length and width from `dimensions_mm`, plus height when present. REF denotes a catalogue value. The rectangle represents the envelope only. A verified KiCad pattern may appear separately on the A4 sheet. |
| `withheld` | Read `gaps.dimensions` in the manifest. Resolve the geometry hold, placeholder, incomplete dimensions, pitch mismatch or evidence conflict before publishing. |
| `intake` | Sourced parts with existing classic slots continue through the intake evidence rules. |

The focused view lives at `parts/<id>/data/drawings/dimensions.svg` and the print sheet at `parts/<id>/data/drawings/a4.pdf`. Both views include SVG, PNG and `_300.png` previews. Files at `data/working_svg_dimensioned` and `data/working_svg_dimensioned_titles` mirror the focused and A4 artwork respectively. Repairing a missing copy needs no new Inkscape export. Assembly, pinout and outline drawings stay independent.

For the saved ranked inventory, `python tools/audit_dimension_profiles.py --classic` writes `tmp/ranked_work/classic_review/routes.csv` without drawing parts. For a live build check `dimension_route` in `report/drawing_coverage.csv`. The presence of a sheet alone cannot establish supplier verification.

## Evidence for each view

| Output under `data/drawings/` | Evidence and limits |
| --- | --- |
| `identification.svg` | Part ID, order, four BIP39 words and six uppercase MD5 Alpha characters. |
| `pins.svg` | Complete numbered logical pin list, sorted numerically. Check long names against the source record. |
| `placement.svg`, `pad_map.svg` | Verified local KiCad file, machine solder first, then hand solder. Front copper, holes and available F.Fab lines. Unsupported geometry suppresses the PCB view. Compare numbers to the pin list before connecting anything. |
| `pads.csv` | One row per front pad or mounting hole, including repeated numbers. Millimetres from the footprint origin, +X right and +Y down. Sizes are local before the listed KiCad rotation. For custom shapes the coordinates and size refer to the anchor. Use the original footprint for the full copper outline. |
| `dimensions.svg`, `a4.svg`, `a4.pdf` | Positive physical length and width in `dimensions_mm` or the supported alternatives below. Length runs horizontally. Height adds a profile. The envelope is simplified. It may omit leads, cutouts, projections and tolerances. Never infer dimensions from copper, courtyard or a generic package name. |
| `contact_sheet.png` | Supported views and published KiCad symbol units. Each SVG also has a PNG and a small preview. |

Keep logical pins and copper separate when numbers disagree or CAD review is pending. Leave missing inputs empty and document estimates and restrictions. Never assign a neighbouring part’s `diagram_evidence` to enable output. That flag controls reviewed classic templates.

### Package dimensions

Read the [26-family guide](../helper/dimension/profiles/README.md) before adding a package. The resolver distinguishes approved outlines, unsupported families and conflicts. The latter suppress the mechanical views and appear in the intake manifest. A missing view can coexist with a usable symbol. The cache covers rendered vector views, approved evidence, source definition, handoff, export code and CAD, and verifies the exported hashes.

Use `helper.label.layout.drawing_identity(part)` on every view and identification label. The 10 kΩ 0603 proof must read **obvious soft minimum domain** and **5YJ0QX**. A three-word filename survives only for legacy compatibility.

- For a cylindrical surface-mount capacitor, record `diameter`, `height`, `base_length`, `base_width`, `lead_width` and `terminal_span_max`. Include `terminal_gap` when available. Check the plan polarity against the pin schedule. The plan shows the base envelope and maximum terminal span. The profile shows the can diameter and seated height.
- Where only limits are specified, supply both `minimum_length` and `maximum_length`, both `minimum_width` and `maximum_width`, and `maximum_seated_height`. The solid box shows the maximum and the dashed box shows the minimum. Keep the limits in the source. Do not manufacture a nominal size by averaging them.
- A recorded `maximum_seated_height` or `maximum_height` can supply a profile marked MAX when nominal height is absent. A display-only `model_height` cannot.
- Promote a classic reference to a reviewed sheet through [reviewed drawing dimensions](../config/reviewed_drawing_dimensions.yaml) or a matching family profile. Match the full ID and manufacturer order, cite the drawing and supply all envelope measurements there. Preserve existing CAD holds.

## Maintenance

`working_oomp.py` schedules `kicad_agents/engineering_action.py` after CAD publication and before the README. The action verifies KiCad asset hashes, draws with `helper/dimension/engineering.py` and `helper/dimension/land_pattern.py`, and exports through Inkscape in a temporary folder. A cache hit requires unchanged inputs and matching output hashes. Only previously owned, unchanged files are retired when a view loses support. Run `python -m pytest -q kicad_agents/tests/test_engineering_action.py kicad_agents/tests/test_make_all.py` after changing these rules.
