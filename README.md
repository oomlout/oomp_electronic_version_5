# OOMP Electronics

[![OOMP Electronics on a dark blue circuit board with an ATmega328P, a yellow 10 µF capacitor and a 10 kΩ resistor](docs/catalogue/electronics.png)](docs/catalogue/README.md)

**[Browse 3,000+ parts](navigation/README.md)** · **[Install the KiCad libraries](kicad_libraries/README.md)** · **[Search locally](webserver/README.md)** · **[Explore projects](https://github.com/oomlout/oomp_electronic_project_version_5)**

Pick a part for a schematic, find its footprint and print a label for the drawer it lives in. OOMP gives each component one catalogue ID that connects its drawings, supplier references, KiCad files and project history. A short code and three memorable words fit where the full ID won’t.

> **This is an AI repo.** Some of the code is practically unreadable to humans, but it’s useful to your AI. Give your assistant a part ID and the [component guide](ADDING_COMPONENTS.md) to get started. AI can make mistakes. Check pinouts, ratings and footprints against the manufacturer’s datasheet before ordering parts or boards.

For contributors, the [helper library](helper/README.md) shows how drawings, labels and display models work. Double-click [action_launch_documentation.bat](action_launch_documentation.bat) on Windows or run `python action_helper.py docs --open`. The gallery lists paths relative to the project root. The [agent guide](helper/AGENTS.md) explains how to change and test a helper.

## Three parts on the cover

| [ATmega328P-AU][mcu] | [10 µF · 16 V tantalum][cap] | [10 kΩ resistor][res] |
| :---: | :---: | :---: |
| [![ATmega328P in a 32-lead package][mcu-photo]][mcu] | [![AVX B case with the positive end marked][cap-photo]][cap] | [![1206 chip resistor marked 1002][res-photo]][res] |
| TQFP-32 · `2LLNC` | 3528 · `4KKQY` | 1206 · `2O27T` |
| [Pin list][pins] · [KiCad files][cad] | [Polarity][polarity] · [Datasheet][sheet] | [Dimensions][size] · [Drawer label][label] |

The cover is an illustration. [Open the Blender scene and see the model credits](docs/catalogue/README.md).

## Follow one part from screen to drawer

Search for **`2LLNC`**, **dress bitter caught** or **C14877** in [Parts Explorer](webserver/README.md). All three lead to the [Microchip ATmega328P-AU][mcu]. Its 7 × 7 mm body spans 9 × 9 mm including the leads. The distinction matters when you’re checking clearance.

| Check the pins | Place the footprint | Label the drawer |
| :---: | :---: | :---: |
| [![ATmega328P pin names and positions][pin-image]][pin-vector] | [![32 numbered pads and the OOMP silkscreen code][pad-image]][pad-vector] | [![Drawer label for C14877 with the three-word identifier][drawer]][drawer] |
| [Pinout drawing][pin-vector] | [Machine-solder footprint][cad] | [Printable SVG][drawer] |

## Browse by family

[Resistors](navigation/electronic/resistor/README.md) · [Capacitors](navigation/electronic/capacitor/README.md) · [ICs](navigation/electronic/ic/README.md) · [Connectors](navigation/electronic/connector/README.md) · [LEDs](navigation/electronic/led/README.md) · [Switches](navigation/electronic/switch/README.md) · [All electronics](navigation/electronic/README.md) · [Mechanical parts](navigation/mechanical/README.md)

You can browse directly on GitHub. For local search, filters and galleries, run this from the repository root in the project’s Python environment.

```powershell
python -X utf8 -m webserver.app
```

Open [Parts Explorer on port 5703](http://127.0.0.1:5703/explore) or use the port in [your configuration](config_port.yaml). The [Explorer guide](webserver/README.md) covers setup and search.

## Design with OOMP

- **KiCad** — [Install the libraries](kicad_libraries/README.md) and check the [review list](kicad_libraries/NEEDS_REVIEW.md) for missing assets. The [library guide](kicad_agents/KICAD_LIBRARY_GUIDE.md) explains how symbols and footprints are selected.
- **Component records** — Each `parts/<oomp-id>/` directory has a README, a `working.yaml` build record and a `web.yaml` index. Look in `data/` for available drawings, PDFs, renders and KiCad files. Coverage varies by part.
- **Boards** — [OOMP Electronic Projects](https://github.com/oomlout/oomp_electronic_project_version_5) maintains board designs, manufacturing outputs and a component snapshot. The repositories run independently and share IDs. [Repository settings](repository_config.json) control cross-links.

## Add or improve a component

**Missing a part in another project?** Give your agent [Request a part](REQUEST_PART.md). It checks for existing matches and saves the project references, required variant and available evidence in the [request inbox](queue/requests/).

Start with [Adding components](ADDING_COMPONENTS.md). Update the source definition and supporting evidence. Generated part pages pick up the shared templates on the next Make All.

Check a part with `python action_audit_parts.py electronic_resistor_0603_10000_ohm`. The [completeness guide](docs/part_completeness.md) explains the score, [catalogue report](report/part_completeness.md) and [per-part checklist](report/part_completeness.csv).

Start with the [most used parts needing work](report/part_priorities.md) or filter the [priority list](report/part_priorities.csv). Both exclude parts already listed in the queue.

### Rebuild the catalogue

Run `python action_make_all.py` in the repository’s Python environment. It builds the components, packages the combined KiCad libraries once, refreshes catalogue navigation and regenerates the helper documentation. Dedicated [studio renders](kicad_agents/DISPLAY_RENDER_AGENT.md) remain a separate workflow.

**Build without 3D and sync to GitHub.** Double-click [action_make_all_no_render.bat](action_make_all_no_render.bat). It keeps labels, engineering drawings, 2D KiCad previews, part pages and shared indexes. It leaves existing render files in place and skips Blender, OpenSCAD and KiCad 3D exports. Source models can still be collected. Run [action_render_missing.bat](action_render_missing.bat) separately to build missing studio, mat and supported [tabletop pinout](kicad_agents/PINOUT_RENDER.md) views under `C:\oomp_render`. A regular Make All can rebuild deferred KiCad 3D previews.

The no-render launcher calls [action_commit_in_stages.ps1](action_commit_in_stages.ps1) every **250 completed parts**, including parts that completed with a CAD review. The last sync includes the remainder, navigation, shared KiCad libraries, updated helper documentation and drawing coverage. It pushes the current branch to `origin`, including any unpushed commits. Checkpoints select generated files for completed parts, including `parts_source/<id>/working.yaml`. Existing unstaged edits to those outputs can be included. Unrelated staged files stay staged. A sync failure stops the run.

For a local build without Git operations, run `action_make_all_no_render.bat --sync-every 0`. Single-part runs such as `action_make_all_no_render.bat --part electronic_resistor_0603_10000_ohm` also stay local.

**Rendering on a second PC.** Run [action_render_missing.bat](action_render_missing.bat) from the clone on that PC. It runs `git pull --ff-only --no-autostash` on the current branch before scanning, including for `--dry-run`. If the update fails, the launcher stops before starting any jobs. An extracted folder without `.git` uses its local files. Only changes pushed to the upstream branch reach the other PC.

Part pages and web previews show the tabletop pinout first, the measuring mat second and the studio close-up third. When a pinout is unavailable, the mat leads.

The catalogue worker reuses valid studio and mat pairs and checks published parts for missing or outdated pinouts. It renders under `C:\oomp_render\run-*`, validates each completed bundle in `C:\oomp_render\gpu_renders`, then moves it straight into `parts/<id>/data/display_render/`. The run folder holds logs, replaced files under `previous/` and a `review.json` list of recipes needing attention. Only the finished part files belong in Git. Neither render launcher commits or pushes them.

Use `action_render_missing.bat --dry-run` to inspect the queue or `action_render_missing.bat --publish-ready` to retry installing completed bundles without rendering. Both launchers prefer GPU rendering. Blender uses the CPU if it cannot find a compatible GPU. Some specialist studio renderers only support CPU rendering.

Use `action_render_missing.bat --preflight --limit 1` to test Python dependencies, Blender and one queued part without rendering. Run it without arguments to process the backlog. The [six-part launcher](action_render_run.bat) runs a fixed snapshot. Both launchers check their own Python environments and retry incomplete installs. See the [render PC setup guide](queue/project_candidates_2026_12_26/FASTER_PC_README.md).

For YAML intake parts, Make All also builds [engineering drawings](kicad_agents/ENGINEERING_DRAWINGS.md) from the recorded measurements, pin lists and published KiCad footprints. Find the print sheet, pad coordinates and previews in each part’s `data/drawings/` folder. Open `report/drawing_coverage.csv` after a run to find missing views. Run `python -m kicad_agents.drawing_audit` to refresh that inventory alone.

Look in `logs/action_make_all/` for the console log and matching `.summary.json` with stage results, CAD reviews and failed IDs. A component failure stops the shared updates. A later failure identifies the affected stage and leaves earlier completed work in place. See `report/errors_during_run.txt` for diagnostics.

<details>
<summary><strong>Build one part or refresh its README</strong></summary>

Use the repository’s Python environment with the Oomlout framework and Roboclick available. A full part build also uses Inkscape, KiCad and Arial Narrow Bold for drawer labels. See the [component workflow](kicad_agents/AGENT_GUIDE.md) for setup and validation.

```powershell
$partId = 'electronic_resistor_0603_10000_ohm'
python action_generate.py --exact --filter $partId
```

Normal generation retains existing PNGs. For a deliberate redraw, see [the regeneration script](action_regenerate_all.py). To refresh just the Markdown from an existing part record, use the exact ID with the README action.

```powershell
python -c "from kicad_agents.readme_action import regenerate_readmes; regenerate_readmes(part_ids={'$partId'}, output_names={'README.md'})"
```

The [component template](source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2) and [header template](source_file/template_jinja/header_reference/working.md.j2) control the layout. The cover is built separately.

</details>

<details>
<summary><strong>IC naming and migration</strong></summary>

ICs use **function → subtype → package → manufacturer → part number**.

```text
electronic_ic_<function>_<subtype>_<package>_<manufacturer>_<mpn>
```

These occupy taxonomy levels 3, 4, 5, 14 and 15. Levels 6–13 stay empty. The package is the final regular taxonomy field. Short codes and BIP39 labels derive from the current canonical ID. See the [migration notes](migrations/README.md) and [ID map](migrations/ic_package_last_ids.json).

</details>

<details>
<summary><strong>Research, rendering and agent guides</strong></summary>

- [Component tooling](kicad_agents/README.md) · [Expansion ledger](kicad_agents/COMPONENT_EXPANSION_LEDGER.md) · [Evidence records](kicad_agents/component_records/README.md)
- [Supplier research](kicad_agents/JLC_PART_INTAKE_AGENT.md) · [Part integration](kicad_agents/JLC_PART_INTEGRATION_AGENT.md)
- [Studio renders and package markings](kicad_agents/DISPLAY_RENDER_AGENT.md) · [Terra instructions](kicad_agents/DISPLAY_RENDER_TERRA_PROMPT.md)
- [KiCad fallback evidence](source_file/kicad_library/project_fallback_candidates.json) preserves past choices and ambiguity checks. Record new verified selections in the component population data.

</details>

[mcu]: parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/README.md
[cap]: parts/electronic_capacitor_3528_avx_b_tantalum_10_micro_farad_16_volt_avx_tajb106k016rnej/README.md
[res]: parts/electronic_resistor_1206_10000_ohm/README.md
[mcu-photo]: parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/data/display_render/pinout_preview.webp
[cap-photo]: parts/electronic_capacitor_3528_avx_b_tantalum_10_micro_farad_16_volt_avx_tajb106k016rnej/data/display_render/mat_preview.webp
[res-photo]: parts/electronic_resistor_1206_10000_ohm/data/display_render/mat_preview.webp
[pins]: parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/README.md#pins
[cad]: parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/data/kicad/README.md
[polarity]: parts/electronic_capacitor_3528_avx_b_tantalum_10_micro_farad_16_volt_avx_tajb106k016rnej/README.md#pins
[sheet]: parts/electronic_capacitor_3528_avx_b_tantalum_10_micro_farad_16_volt_avx_tajb106k016rnej/data/datasheet.pdf
[size]: parts/electronic_resistor_1206_10000_ohm/data/working_svg_dimensioned.svg
[label]: parts/electronic_resistor_1206_10000_ohm/label_drawer_3x2.svg
[pin-image]: parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/data/working_svg_square_pins_300.png
[pin-vector]: parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/data/working_svg_square_pins.svg
[pad-image]: parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/data/kicad/kicad_footprint_machine_solder_square.png
[pad-vector]: parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/data/kicad/kicad_footprint_machine_solder_square.svg
[drawer]: parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/label_drawer_3x2.svg
