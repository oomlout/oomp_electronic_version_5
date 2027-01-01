# Render on another Windows PC

For the current catalogue, run [action_render_missing.bat](../../action_render_missing.bat)
in the Git clone on the render PC. Both render launchers pull the current branch
with `git pull --ff-only --no-autostash` before setup and stop if the update fails.
The six-part ZIP below contains a fixed snapshot. Without a `.git` folder the
launcher skips the pull, even when extracted inside another repository.

The catalogue queue also builds a [tabletop pinout](../../kicad_agents/PINOUT_RENDER.md)
when it can match the reviewed package to the symbol and machine footprint.
Both checkout launchers render under `C:\oomp_render\run-*`. After each part
finishes, the worker checks the recipe and file hashes, then moves the bundle
from `C:\oomp_render\gpu_renders\<id>\data\display_render` into
`parts/<id>/data/display_render/`. A bundle contains the studio and mat images,
their WebP previews and both manifests. A supported pinout adds its PNG,
WebP, packed Blender scene and manifest. Logs and temporary files stay on C:.
Review and sync the finished part files through Git. The launchers leave
committing, pushing and rebuilding part pages to separate steps.

The catalogue scan includes older recipes outside the recent intake list.
It records unsupported studio adapters and missing or changed marking
evidence in `review.json` and excludes those jobs from the automatic queue.
The worker checks source hashes again before rendering. For TSSOP-14,
the checkout includes the unchanged [KiCad 10.0.5 STEP file](https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/10.0.5/Package_SO.3dshapes/TSSOP-14_4.4x5mm_P0.65mm.step)
under `source_file/display_render/kicad-10.0.5/` (© 2025 KiCad, CC BY-SA 4.0
with the KiCad library exception). Only recipes matching its hash use it.

Show the pinout first on part pages and web previews, followed by the mat
and studio view. Lead with the mat if a pinout is unavailable. For published
parts with a verified studio and mat pair, the worker copies the pair outside
the checkout and generates the missing or outdated pinout. See the `pinout`
group in `discovery.json` under the printed run directory. The worker installs
ready bundles first, then processes new parts, damaged bundles and pinouts.

If installation fails, check the part log and `results.jsonl`. An unexpected
file in the destination blocks replacement. Resolve the conflict and run
`action_render_missing.bat --publish-ready` to retry without Blender. The
worker keeps replaced renders in `previous/<id>/` under the run directory.
It skips current parts on later scans. The repository's `queue/` still holds
the component intake lists, evidence and requests.

Sync the generator scripts and device helper with the checkout. A Make All
checkpoint that selects only generated part outputs does not transfer new
Python files. Both updated launchers report the standard studio backend and
the Cycles device during preflight and at startup. Blender tries OptiX,
CUDA, HIP, oneAPI and Metal, then reports a CPU fallback if none is available.
This affects only the worker process. Standard Mitsuba studios use CUDA when
available. Legacy CPU-only adapters and geometry preparation still use CPU.

## Check the render PC

Install 64-bit Python 3.12 with the Windows `py` launcher, Blender 5.3 and
KiCad's 3D models for the catalogue. Run one of these checks from the updated
repository in PowerShell. Neither command renders images.

| Job | Setup and source check | Local Python environment |
| --- | --- | --- |
| Catalogue backlog | `.\action_render_missing.bat --preflight --limit 1` | `C:\oomp_render\env` |
| Six fixed parts | `.\action_render_run.bat --preflight` | `C:\oomp_render\env` |

Run the same launcher without arguments to render. The catalogue's `--dry-run`
lists work without rendering or installing packages. If Pillow or PyYAML is
missing from the system Python, run preflight first to prepare the isolated environment. Both launchers in the updated
checkout test imports and retry interrupted installs from
[`requirements-intake-render.txt`](../../requirements-intake-render.txt).
If setup fails, check the first pip error and internet access, then rerun.
If imports still fail, close the worker and rename only the relevant
environment folder above before retrying. Keep all results and logs.

### GPU rendering in the checkout

The six-part launcher uses the same external worker as the catalogue.
Preflight prints the studio device and Mitsuba variant. The default
`auto_cuda` prefers NVIDIA CUDA and falls back to CPU if unavailable.
Blender selects OptiX or CUDA for the measuring mat when available.
The 50% CPU cap stays in effect.

Check `render.variant` in each studio `manifest.json` for the actual device
(`cuda_ad_rgb` means GPU). The item log records Blender's GPU selection.
Rerunning reuses validated images, including ones previously rendered on CPU.
The original portable ZIP retains its older CPU-only launcher.

## Portable six-part snapshot

These instructions apply only to the original archived ZIP with its own
launcher. The current checkout writes directly to the part folders.
This snapshot renders six individually prepared, hash-pinned candidate recipes.
It does not install or approve them. The other candidates still need evidence,
recipe corrections or separate investigation and are not included.

1. Install 64-bit Python 3.12 (including the `py` launcher) and Blender 5.3 on
   the faster Windows PC. The first run needs internet access to install Python
   packages. If Blender is not in the normal Windows install location or PATH,
   set `OOMP_BLENDER` to the full path of `blender.exe` before running.
2. Extract the entire supplied zip into a short path such as `C:\render_job`.
   Do not copy a Python virtual environment from another machine.
3. Double-click `action_render_run.bat` in the extracted root folder.
   It creates a local environment, verifies the six source hashes and renders
   serially under a Windows Job Object hard cap of 50% aggregate CPU for the
   whole process tree. The window reports each item and stays open at the end.
4. Bring `faster_pc_render_results.zip` back here. It contains the staged views,
   thumbnails, manifests, per-item logs and `results.json`. Ask for the returned
   results to be inspected and incorporated into the original workspace. The
   batch does not change the original queue, catalogue or project repositories.

The zip contains the exact working source snapshot, including uncommitted local
changes, not just a Git revision. Keep it together; do not replace its files
with another checkout. A valid bundle means source and image checks passed,
not that a human has reviewed the images, scale or catalogue pages.

The batch continues after an individual render failure and includes its logs
and error in the result zip. On rerun, validated completed items are reused.
An incomplete existing item is preserved and reported as failed; move that
item's folder out of `tmp\candidates\faster_pc_results` if a fresh retry is
needed. If setup or preflight fails before results are created, note the error
shown in the window. No images are marked approved automatically.
