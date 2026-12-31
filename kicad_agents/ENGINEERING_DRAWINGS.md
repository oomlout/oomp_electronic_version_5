# Component engineering drawings

## Build and inspect

Before building a ranked definition use [the drawing input check](INGESTION_TOOLS.md#make-and-review-one-definition) to review the envelope, pins, mounting information and candidate KiCad selections.

Run from the repository root with the normal KiCad and Inkscape tools installed.

1. Edit the source definition under `config/zcode_part_details/<id>/working.yaml`. Check the exact manufacturer order, pin numbering, drawing page, units, tolerances and mounting face. Keep the source PDF with the definition.
2. For one part, run `python action_make_all.py --part <id> --defer-kicad-package --defer-navigation`. This refreshes its source, CAD, drawings, README, labels and web index. Omit the two defer options when updating shared libraries and navigation.
3. Inspect `parts/<id>/data/drawings/contact_sheet.png`, then open the vector views and `a4.pdf`. Check pin 1, polarity, repeated and unnumbered contacts, actual pitch, scale and clipping against the original evidence. Print A4 landscape at actual size. The written dimensions take precedence.
4. Read `data/drawings/manifest.json` for the source, selected footprint, CAD status, available symbols, gaps and file hashes. Inspect `drawing_handoff` in the part record for assembly restrictions. A drawn footprint does not clear an assembly hold.
5. The full `python action_make_all.py` publishes the catalogue and writes `report/drawing_coverage.csv` and `.json`. Run `python -m kicad_agents.drawing_audit` after an interrupted build to inventory existing files without generating artwork. The report covers built electronic parts and intake definitions awaiting their first build. It counts files, not engineering approvals. Missing optional or specialist views can be expected.

For a drawing-only retry on a previously built intake part, use `python -m kicad_agents.engineering_action --part <id>`. This reads the generated record and local CAD. It does not reimport changes to source definitions or refresh downstream pages.

## Evidence for each view

| Output under `data/drawings/` | Evidence and limits |
| --- | --- |
| `identification.svg` | Part ID, order, BIP39 words and six hexadecimal MD5 digits. |
| `pins.svg` | Complete numbered logical pin list, sorted numerically. Check long names against the source record. |
| `placement.svg`, `pad_map.svg` | Verified local KiCad file, machine solder first, then hand solder. Front copper, holes and available F.Fab lines. Unsupported geometry suppresses the PCB view. Compare numbers to the pin list before connecting anything. |
| `pads.csv` | One row per front pad or mounting hole, including repeated numbers. Millimetres from the footprint origin, +X right and +Y down. Sizes are local before the listed KiCad rotation. For custom shapes the coordinates and size refer to the anchor. Use the original footprint for the full copper outline. |
| `dimensions.svg`, `a4.svg`, `a4.pdf` | Positive physical length and width in `dimensions_mm`. Length runs horizontally. Height adds a profile. The envelope is simplified. It may omit leads, cutouts, projections and tolerances. Never infer dimensions from copper, courtyard or a generic package name. |
| `contact_sheet.png` | Supported views and published KiCad symbol units. Each SVG also has a PNG and a small preview. |

Keep logical pins and copper separate when numbers disagree or CAD review is pending. Leave missing inputs empty and document estimates and restrictions. Never assign a neighbouring part’s `diagram_evidence` to enable output. That flag controls reviewed classic templates. Existing `working_svg_*` drawings and the older component generators keep their own paths.

## Maintenance

`working_oomp.py` schedules `kicad_agents/engineering_action.py` after CAD publication and before the README. The action verifies KiCad asset hashes, draws with `helper/dimension/engineering.py` and `helper/dimension/land_pattern.py`, and exports through Inkscape in a temporary folder. A cache hit requires unchanged inputs and matching output hashes. Only previously owned, unchanged files are retired when a view loses support. Run `python -m pytest -q kicad_agents/tests/test_engineering_action.py kicad_agents/tests/test_make_all.py` after changing these rules.
