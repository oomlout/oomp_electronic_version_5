# Astra catalogue intake

Before downloading or creating a definition, [search the shared PDF registry and check for an existing order](INGESTION_TOOLS.md#look-for-existing-evidence-first). Use the family draft and drawing checks where applicable.

For published parts, follow [Engineering drawings](ENGINEERING_DRAWINGS.md). Make All generates each supported view automatically after KiCad. Check the A4 sheet, the logical pins against the front pad map, and the drawing manifest before marking artwork reviewed. Record any gap separately from CAD status and assembly approval.

When the assignment is preparation only for a ranked JSON queue, follow [ranked preparation](RANKED_PREPARATION.md). That path uses saved evidence and the in-app browser, checks geometry without rendering and defers publication. The image and publication instructions below apply to a full build.

For `--requests`, follow [the request inbox workflow](../REQUEST_PART.md#electronics-maintainer-only).
Use each JSON request as the assignment and progress record. Apply the component
checks below. Skip ranked selection, family expansion and the historical ledger.

For full builds with a detailed studio recipe, inspect the third
[tabletop pinout render](PINOUT_RENDER.md) after generating KiCad files.
Verify pin order, polarity, scale and markings before publication. Record
any unsupported layout. Provisional renders retain the two existing views.

For each newly added part, show the tabletop pinout first where supported,
followed by the OOMP millimetre mat and reviewed studio close-up. Lay radial LEDs on their sides on the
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
For a placed footprint over 70 mm, new mat renders use the 135 mm extended
mat with a 120 mm grid at the same 1 mm spacing. Footprints over 125 mm need
a larger reviewed mat; never shrink a model to make it fit. Previously reviewed
mat images remain valid and are not regenerated merely for this change.

For each new intake, apply the [mandatory physical scale audit](DISPLAY_RENDER_TERRA_RUNBOOK.md#mandatory-physical-scale-audit): compare measured final scene geometry with independently documented part dimensions and the scene's 1 mm grid, record the evidence and measurements, and hold or correct failures before publication. Preserve products that already had renders.

Use the [ranked queue](../queue/recommended_parts_ranked.md) to select parts for the component catalogue. Board matching belongs to the separate project workflow. The separate [JLC intake guide](JLC_PART_INTAKE_AGENT.md) tracks purchasing identities by C-number and has its own progress ledger.

Use the progress ledger before reopening a queue row. If earlier rows have passed
their individual builds and a running job owns shared publication, take the first
row with individual work available. Record the pending publication in the ledger
and retain those ranks in the queue. Use the deferred flags below for the focused
build. For an existing definition, inspect its asset report, saved source and
last build log before searching again. Compare land shape and size, pad centres,
pin functions and the orientation cue early so the first rebuild carries the
correct footprint. Track recommended PCB geometry separately from mechanical
dimensions and the status of the studio model.

1. Read the row, including any variant or matcher caveats. Search the exact MPN, equivalent value spellings, family population, YAML intake definitions and both catalogue trees. Enrich the owning source when an exact part already exists. For generic two-terminal indicator LEDs, use the [package polarity convention](#generic-two-terminal-indicator-leds) below. For other generic values and packages, select one documented orderable part and identify the chosen variant in the catalogue.
2. For an orderable variant, open the manufacturer's datasheet and check the ordering table, electrical ratings, pin numbers and package drawing. For passives, distinguish dimensions, voltage, tolerance and power per element. For connectors, compare the shell lands, stakes, mounting face and board cutout. Save the verified PDF alongside the definition as `datsheet.pdf`, the filename the importer reads.
3. Inspect the installed KiCad symbol, actual footprint pads and its referenced STEP model. Use the [definition schema and create-only command](../config/zcode_part_details/README.md). Astra can use native web search, direct manufacturer downloads and local KiCad masters. Record source URLs and page numbers with the definition.
4. Follow the [display guide](DISPLAY_RENDER_AGENT.md). For a named part, derive its marking from the selected MPN's documentation or exact-part reference photo. Identify fixed characters, underlines and variable trace codes. For a generic two-terminal indicator LED, reuse the [package polarity convention](#generic-two-terminal-indicator-leds). Check the actual model hash against a supported template. A provisional scene label identifies the part externally. Use the [render backlog](DISPLAY_RENDER_BACKLOG_AGENT.md) for established family adapters and reviewed geometry.
5. Run `python action_generate.py --exact --check --filter <id>`. For a new or enriched intake, build the exact ID with `python action_make_all.py --part <id>`. Inspect the asset report in `parts/<id>/data/intake_assets.yaml`, the page, the rendered image and its manifest. A missing CAD asset or uncertain marking is a specific follow-up. Report the rank, exact ID, part evidence, build outputs and any open component questions.

For a serial batch, `python action_make_all.py --part <id> --defer-kicad-package` runs the same individual build but postpones the full shared KiCad library packaging. Track every deferred part, then run `python -c "from kicad_agents.kicad_library_agent import package_libraries; from pathlib import Path; print(package_libraries(Path('parts'), Path('kicad_libraries')))"` once after the batch. Check its exit status and library manifest before marking the batch complete. Never run another shared-library packager at the same time; a deferred build alone does not complete publication of the shared library.

For the same serial batch, `--defer-navigation` postpones the shared navigation refresh. After all individual builds, run `python action_generate_navigation.py` once, check its exit status and inspect the affected category pages. Record both pending shared steps for every deferred part; do not mark any complete until both succeed. Never run simultaneous shared navigation writers.

The one-part and count batch files at the repository root launch this workflow. To resume a known rank, run `python -m kicad_agents.astra_part_intake --start-rank 16 --count 4`. Add `--show-prompt` to inspect the assignment before opening a session.

On Windows, create the catalogue's render environment with `python -m venv tmp/intake_render_env` and `tmp/intake_render_env/Scripts/python.exe -m pip install -r requirements-intake-render.txt`. The catalogue Python also needs Pillow and pypdf. The detailed renderer reads the STEP copied into the part folder and verifies its hash. For LLVM acceleration, put the installed LLVM bin directory on PATH. Use `OOMP_DETAILED_RENDER_PYTHON` to select an existing compatible renderer.

## Generic two-terminal indicator LEDs

Use the existing generic size, emission-colour and lens taxonomy. In OOMP/KiCad
generic symbols and footprints, pad 1 is cathode (K) and pad 2 is anode (A).
Check the library entry once for a package and reuse the same orientation cue
across all its colours and lens treatments. In drawings and renders use the
following illustrative cues. Show the underside or include a pin-1 callout if
the main view hides the marker. Keep the lens unlit and follow the recorded lens
treatment. Follow the display guide's recipe and image-reuse checks.

| Standard size | Generic cathode indicator | Optional LCSC stock example |
| --- | --- | --- |
| 0201 (0603 metric) | Short green bar across the underside at the K end | [C55613443](https://www.lcsc.com/product-detail/C55613443.html) (red) |
| 0402 (1005 metric) | Short green bar across the underside at the K end | [C25503345](https://www.lcsc.com/product-detail/C25503345.html) (red) |
| 0603 (1608 metric) | Short green bar across the underside at the K end | [C2286](https://www.lcsc.com/product-detail/C2286.html) (red, JLCPCB Basic) |
| 0805 (2012 metric) | Short green bar across the underside at the K end | [C2297](https://www.lcsc.com/product-detail/C2297.html) (green, JLCPCB Basic) |
| 1206 (3216 metric) | Short green bar across the underside at the K end | [C2827254](https://www.lcsc.com/product-detail/C2827254.html) (red) |
| 3 mm radial | Flat on the flange at K | [C779429](https://www.lcsc.com/product-detail/C779429.html) (red, tinted) |
| 5 mm radial | Flat on the flange at K | [C779438](https://www.lcsc.com/product-detail/C779438.html) (red, clear) |
| 10 mm radial | Flat on the flange at K | |

Treat the bar and flange flat as catalogue conventions. Keep a radial flat
visible when framing the mat or studio view, including when the leads are clipped
to equal lengths. For assemblies using an orderable LED, check the actual part's
polarity and terminal numbering. Use part-specific intake for named MPNs,
addressable or multi-terminal LEDs, and reverse-mount or side-view packages.

The source code is optional. Reuse a suitable match from the saved LCSC stock
research if one is available, or make one quick listing lookup. Match package,
emission colour and specified lens, and prefer well-stocked JLCPCB Basic or
Promotional Extended parts when identified. Record the listed C-number as an
example in `procurement_notes` or the intake notes. Leave it blank if no suitable
example is easy to verify. Skip datasheet lookup, links, downloads and marking
research on this path. The examples above come from the 9 December 2026 LCSC
stock snapshot and the saved JLCPCB house-parts capture.
[Stock research](component_records/DISPLAY_RENDER_GENERIC_LED_LCSC_RESEARCH.md) ·
[House-parts capture](jlc_house_parts/catalogue.json)
