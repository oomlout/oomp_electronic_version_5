# Render on another Windows PC

For the current catalogue, run [action_render_missing.bat](../../action_render_missing.bat)
in the Git clone on the render PC. Both render launchers pull the current branch
with `git pull --ff-only --no-autostash` before setup and stop if the update fails.
The six-part ZIP below contains a fixed snapshot. Without a `.git` folder the
launcher skips the pull, even when extracted inside another repository.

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
