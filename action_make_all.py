import argparse
from datetime import datetime
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def main(*, no_render=False, sync_every=0, **kwargs):
    if sync_every < 0 or (sync_every and kwargs.get("part_id")):
        raise ValueError("Use a positive checkpoint interval for a full run, or 0 to disable sync")
    # Roboclick launches each Python action in a separate process. Keep this
    # switch out of the saved recipes so a later render job can use them.
    key = "_OOMP_DEFER_3D"
    previous = os.environ.get(key)
    if no_render:
        print("3D rendering deferred. Building 2D drawings and catalogue outputs.", flush=True)
        os.environ[key] = "1"
    try:
        return _build(no_render, sync_every, **kwargs)
    finally:
        if previous is None:
            os.environ.pop(key, None)
        else:
            os.environ[key] = previous


def _build(no_render, sync_every, **kwargs):

    part_id = kwargs.pop("part_id", None)
    defer_kicad_package = kwargs.pop("defer_kicad_package", False)
    defer_navigation = kwargs.pop("defer_navigation", False)
    if (defer_kicad_package or defer_navigation) and not part_id:
        raise ValueError("Deferred shared outputs require --part")
    if part_id:
        # Use the same populate, enrichment and Roboclick build actions as the
        # full run, limited to one exact part and without touching other parts.
        from action_generate import generate
        generate(part_id, exact=True, package_kicad=not defer_kicad_package,
                 update_navigation=not defer_navigation)
        return

    from kicad_agents.run_error_report import CheckpointFailure, PartBuildFailures, finish_make_all, log_run_error

    kwargs.update(run_oomp_populate=True, run_oomp=True, run_action=True,
                  run_scad=not no_render, run_svg=True, generate_stl=not no_render)
    summary = None
    completed = {}
    stage = "components"
    try:
        import working
        sync = None
        if sync_every:
            stage = "sync_setup"
            from kicad_agents.build_checkpoints import Checkpoints
            sync = Checkpoints(ROOT, sync_every)
            kwargs["on_part_complete"] = sync.completed
            stage = "components"
        summary = working.run(**kwargs)
        completed[stage] = "complete"

        # The part actions have already built the individual KiCad assets.
        stage = "kicad_package"
        print("Packaging shared KiCad libraries...", flush=True)
        from kicad_agents.kicad_library_agent import package_libraries
        completed[stage] = package_libraries(ROOT / "parts", ROOT / "kicad_libraries")

        stage = "navigation"
        print("Refreshing catalogue navigation...", flush=True)
        import action_generate_navigation
        action_generate_navigation.generate()
        completed[stage] = "complete"

        stage = "helper_documentation"
        print("Refreshing helper documentation...", flush=True)
        from helper._framework.documentation import generate_documentation
        changes = generate_documentation(ROOT)
        completed[stage] = {"files_changed": len(changes)}

        stage = "drawing_coverage"
        from kicad_agents.drawing_audit import audit
        summary = dict(summary or {})
        summary["drawing_coverage"] = audit(ROOT)
        print("Drawing inventory: report/drawing_coverage.csv", flush=True)
        if sync:
            stage = "sync_final"
            sync.finish(changes)
            summary["checkpoints"] = sync.count
    except CheckpointFailure as error:
        log_run_error('action_make_all.sync_checkpoint', error)
        finish_make_all(error.summary, completed, 'sync_checkpoint', error)
        raise
    except PartBuildFailures as error:
        finish_make_all(error.summary, completed, stage, error)
        raise
    except Exception as error:
        # working.run already records the failing component substage.
        if stage != "components":
            log_run_error(f"action_make_all.{stage}", error)
        finish_make_all(summary, completed, stage, error)
        raise
    return finish_make_all(summary, completed)

def run_with_log():
    """Run the CLI in a child so native tools' output is captured too."""
    started = datetime.now().astimezone()
    log_dir = ROOT / 'logs' / 'action_make_all'
    log_dir.mkdir(parents=True, exist_ok=True)
    stamp = started.strftime('%Y-%m-%d_%H-%M-%S_%f')
    log_path = log_dir / f'{stamp}.log'
    suffix = 0
    while True:
        try:
            log = log_path.open('xb')
            break
        except FileExistsError:
            suffix += 1
            log_path = log_dir / f'{stamp}_{suffix}.log'
    env = os.environ.copy()
    env['_OOMP_MAKE_ALL_LOG_CHILD'] = '1'
    env['_OOMP_MAKE_ALL_LOG_PATH'] = str(log_path)
    with log:
        header = f'Started: {started.isoformat()}\nLog: {log_path}\n\n'.encode('utf-8')
        log.write(header)
        log.flush()
        print(f'Logging to: {log_path}', flush=True)
        process = subprocess.Popen(
            [sys.executable, '-u', str(Path(__file__).resolve()), *sys.argv[1:]],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, cwd=ROOT,
        )
        try:
            while True:
                chunk = process.stdout.read1(8192)
                if not chunk:
                    break
                log.write(chunk)
                log.flush()
                sys.stdout.buffer.write(chunk)
                sys.stdout.buffer.flush()
            returncode = process.wait()
        except KeyboardInterrupt:
            process.terminate()
            process.wait()
            log.write(b'\nInterrupted by user.\n')
            raise
        log.write(f'\nFinished: {datetime.now().astimezone().isoformat()}\nExit code: {returncode}\n'.encode('utf-8'))
        return returncode


def cli():
    from kicad_agents.run_error_report import PartBuildFailures
    parser = argparse.ArgumentParser(description='Run the full OOMP build, or one exact part through its build pipeline.')
    parser.add_argument('--part', dest='part_id', help='Build only this exact OOMP part ID')
    parser.add_argument('--no-render', action='store_true', help='Keep 2D drawings, defer 3D renders and OpenSCAD')
    parser.add_argument('--sync-every', type=int, default=0, metavar='PARTS',
                        help='Commit and push completed output folders every N parts and at the end (0 disables sync)')
    parser.add_argument('--defer-kicad-package', action='store_true', help='For a batch, defer shared KiCad library packaging; follow the final packaging and verification instructions in kicad_agents/ASTRA_PART_INTAKE.md')
    parser.add_argument('--defer-navigation', action='store_true', help='For a batch, defer navigation generation; follow the final verification instructions in kicad_agents/ASTRA_PART_INTAKE.md')
    try:
        main(**vars(parser.parse_args()))
    except PartBuildFailures:
        # The folder runner printed the retry list. Preserve the failure exit
        # status without a second traceback for the summary itself.
        raise SystemExit(1) from None


if __name__ == '__main__':
    if os.environ.pop('_OOMP_MAKE_ALL_LOG_CHILD', None) == '1':
        cli()
    else:
        sys.exit(run_with_log())
