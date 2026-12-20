# Terra guide to electronics helpers

Run commands from the root of this checkout, the folder containing [action_helper.py](../action_helper.py). Double-click [action_launch_documentation.bat](../action_launch_documentation.bat) on Windows to open [helper/documentation.html](documentation.html). The launcher builds the gallery if it is missing. Rebuild it explicitly after editing. All displayed source paths start at the project root.

Read [AGENTS.md](AGENTS.md), then find your part in [the index](documentation.md) or [coverage report](coverage.md). Use [the six comparison examples](pilots.html) for a visual check. A match means that the registry selected a helper. Verification covers the supplied examples and tests. A preview may come from an existing catalogue render or a neutral geometry check. See each helper's notes.

## Where to edit

| Task | Project-relative paths | What to preserve |
| --- | --- | --- |
| Select a helper | `helper/catalogue.py`, `helper/CATEGORY/NAME/helper.yaml` | Explicit assignments, exact IDs, family rules and then defaults. Resolve ties before building. |
| Draw an outline | `helper/dimension/NAME/working.py`, `helper/dimension/drawing.py` | Single-row header priority, populated package drawings, pin one, orientation, extents and styles. |
| Draw a sheet | `helper/dimension/sheets.py`, `views.py`, `annotations.py`, `texts.py`, `primitives.py`, `schematic.py` in the same directory | Named entry points in `working_svg.py` forward to these modules. |
| Format labels | `helper/label/NAME/working.py`, `helper/label/common.py`, `helper/label/layout.py` | Both physical sizes, Arial Narrow Bold, manual overrides, identity and ratings. `working_drawer_labels.py` handles build actions. |
| DC-022B socket | `helper/mechanical/dc_022b/working.py`, `helper/three_d/dc_022b/working.py` | Shaft flats, panel cutout options and drawing limitations. |
| Inspect a reviewed STEP | `helper/three_d/kicad_step/working.py`, `step.py` and `orientation.py` alongside it | Source hash, colours, units, orientation and any specialised adapter in the recipe. |
| Inspect procedural geometry | `helper/three_d/NAME/working.py`, `geometry.py` and optional `parameters.json` in that folder | Variant-specific pin maps, retained bodies, evidence, bounds and material groups. |
| Change presentation | `helper/render/studio/` and `helper/render/radial/` | Camera and lighting, markings, texture placement, sleeve polarity and source digests. |

## Work on one family

For A4 work, start with the [print guide and two review drawings](a4_review/README.md). Keep standalone drawings and the opt-in print proof separate until the layout has been reviewed. Drawer labels in both sizes carry the catalogue BIP39 words and the six-character MD5 prefix.

1. Inspect `git status --short`. Save unrelated changes as they are. Find the exact part and record the existing choices before editing. For example, run these commands.

   ```sh
   python action_helper.py explain --part electronic_resistor_0603_1000_ohm
   python action_helper.py search crystal
   python action_helper.py example dimension/crystal
   ```

2. Read the selected folder's `reference.md`, `usage.md`, `notes.md`, `helper.yaml`, `working.py`, example input and test. Existing families including crystals are already migrated. For dedicated drawings still to add, start with [symbolic outlines](dimension/generic/usage.md). Check supplier evidence and part overrides first. Preserve the fallback if measurements are missing.
3. Capture current behaviour on a fresh copy of the input. For a new helper, copy [the template](_template) into a lowercase category/name directory. Replace its metadata, example, notes and assertions. Declare shared input files under `dependencies` with project-relative paths. Discovery needs no new import list. Do not copy verification receipts.
4. For a drawing, use `action(thing, width=22, height=10, pos=None)`. Append primitives to `thing.setdefault("svg_components", [])` and return extents in drawing units. Test a nonzero origin, a second variant, a populated drawing and an unrelated family that must stay on its previous helper. Quote numeric taxonomy values such as `"0603"`. Match `drawing: [standard]` only when the family uses that route. See [the pilot comparison](test_pilots.py).
5. Replace `dimension/crystal` below with the helper being edited. The plural `examples` refreshes local previews. Inspect them before accepting a change. The singular `example` runs an example. Recheck selection for the positive and negative cases.

   ```sh
   python action_helper.py examples dimension/crystal
   python action_helper.py example dimension/crystal
   python action_helper.py test dimension/crystal
   python action_helper.py test --changed
   python -m unittest helper.test_pilots helper.test_migration helper._framework.test_registry
   python action_helper.py docs
   python action_helper.py docs --check
   git diff --check
   ```

6. Review the gallery, clickable source paths, usage counts, examples and diff. Report exact IDs, changed files, comparisons, tests and remaining gaps. Never replace the [pilot digests](pilot_digests.json) to mask a regression.

## Checking 3D work

- Run `python action_helper.py example three_d/kento_3528r` for a procedural example or `python action_helper.py example three_d/kicad_step` for STEP. Set `OOMP_INTAKE_CAD_PYTHON` or `OOMP_KICAD_3DMODEL_DIR` if the local defaults are unavailable. Inspect [common.py](three_d/common.py) and [reviewed.py](three_d/reviewed.py) for validation. These checks do not publish meshes or rerender a part.
- Read the exact ID in `source_file/display_render/recipes.json`. The original model paths under `kicad_agents/display_model_*.py` are historical references. The active `geometry.py` and the recorded source must match the reviewed digest. Preserve these bytes, including line endings. Use a new reviewed source and recipe for a changed design. Never alter a hash to silence a mismatch.
- The older `harwin_housing`, `open_shunt` and `xinglight_radial_3mm` examples are for comparison only. Do not give them automatic matches. Some STEP recipes need extra family adapters.
- For an authorised renderer change, preserve prior source bytes under their SHA-256 names in `source_file/display_render/renderer_versions/` before replacing them. Check all affected `RENDER_SOURCES` tables in `kicad_agents/display_render.py` and `kicad_agents/display_render_radial.py` against the reviewed modules. Test old and new recipes, including markings. Review a small isolated render before publishing anything.

Keep test outputs outside generated part folders. Leave other repositories, KiCad installations and published evidence alone. Do not run Make All, commit or push for a helper edit. If blocked, report the part ID, command, missing dependency or evidence and the checks that still passed.

## Example goal

```text
/goal Read helper/AGENTS.md and helper/TERRA.md. Inspect the buzzer entries in helper/dimension/generic/usage.md. Add a dedicated outline only for variants with sufficient evidence. Preserve populated package drawings, verify matching and controls, review the local preview, run the documented tests and refresh helper docs. Report file paths relative to this project, part IDs, results and evidence gaps. Leave catalogue outputs and other repositories untouched. Do not commit or push.
```
