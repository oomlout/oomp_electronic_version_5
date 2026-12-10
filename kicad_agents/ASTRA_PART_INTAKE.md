# Astra catalogue intake

For each newly added part, deliver the OOMP millimetre mat as the main image
alongside the reviewed studio close-up. Lay radial LEDs on their sides on the
mat and inspect framing and scale. The detailed intake path builds the mat via
`zcode_part_assets.py`. Complete the detailed render and mat before marking
an intake part complete. If the new intake's mat fails, retry the intake action;
its pending marker retains the mat requirement across retries. For an intake
interrupted before that marker was introduced, explicitly run
`python -m kicad_agents.mat_render_action --part <id>` and republish that part.
The automatic path preserves existing products that already have a studio image.
The separate provisional STEP path also creates a mat for new intake, retaining
the explicitly provisional studio close-up. Review both views and their main-image
selection before marking the part complete; a provisional model does not verify
package markings. The retry marker remains in place if either mat render fails.

Use the [ranked queue](../queue/recommended_parts_ranked.md) to select parts for the component catalogue. Board matching belongs to the separate project workflow. The separate [JLC intake guide](JLC_PART_INTAKE_AGENT.md) tracks purchasing identities by C-number and has its own progress ledger.

1. Read the row, including any variant or matcher caveats. Search the exact MPN, equivalent value spellings, family population, YAML intake definitions and both catalogue trees. Enrich the owning source when an exact part already exists. For a generic value and package, select one documented orderable part and identify the chosen variant in the catalogue.
2. Open the manufacturer's datasheet and check the ordering table, electrical ratings, pin numbers and package drawing. For passives, distinguish dimensions, voltage, tolerance and power per element. For connectors, compare the shell lands, stakes, mounting face and board cutout. Save the verified PDF alongside the definition as `datsheet.pdf`, the filename the importer reads.
3. Inspect the installed KiCad symbol, actual footprint pads and its referenced STEP model. Use the [definition schema and create-only command](../config/zcode_part_details/README.md). Astra can use native web search, direct manufacturer downloads and local KiCad masters. Record source URLs and page numbers with the definition.
4. Follow the [display guide](DISPLAY_RENDER_AGENT.md). Derive a marking from the selected MPN's documentation or exact-part reference photo. Identify fixed characters, underline and variable trace codes. Check the actual model hash against a supported template. A provisional scene label identifies the part externally. Use the [render backlog](DISPLAY_RENDER_BACKLOG_AGENT.md) for established family adapters and reviewed geometry.
5. Run `python action_generate.py --exact --check --filter <id>`. For a new or enriched intake, build the exact ID with `python action_make_all.py --part <id>`. Inspect the asset report in `parts/<id>/data/intake_assets.yaml`, the page, the rendered image and its manifest. A missing CAD asset or uncertain marking is a specific follow-up. Report the rank, exact ID, part evidence, build outputs and any open component questions.

For a serial batch, `python action_make_all.py --part <id> --defer-kicad-package` runs the same individual build but postpones the full shared KiCad library packaging. Track every deferred part, then run `python -c "from kicad_agents.kicad_library_agent import package_libraries; from pathlib import Path; print(package_libraries(Path('parts'), Path('kicad_libraries')))"` once after the batch. Check its exit status and library manifest before marking the batch complete. Never run another shared-library packager at the same time; a deferred build alone does not complete publication of the shared library.

For the same serial batch, `--defer-navigation` postpones the shared navigation refresh. After all individual builds, run `python action_generate_navigation.py` once, check its exit status and inspect the affected category pages. Record both pending shared steps for every deferred part; do not mark any complete until both succeed. Never run simultaneous shared navigation writers.

The one-part and count batch files at the repository root launch this workflow. To resume a known rank, run `python -m kicad_agents.astra_part_intake --start-rank 16 --count 4`. Add `--show-prompt` to inspect the assignment before opening a session.

On Windows, create the catalogue's render environment with `python -m venv tmp/intake_render_env` and `tmp/intake_render_env/Scripts/python.exe -m pip install -r requirements-intake-render.txt`. The catalogue Python also needs Pillow and pypdf. The detailed renderer reads the STEP copied into the part folder and verifies its hash. For LLVM acceleration, put the installed LLVM bin directory on PATH. Use `OOMP_DETAILED_RENDER_PYTHON` to select an existing compatible renderer.
