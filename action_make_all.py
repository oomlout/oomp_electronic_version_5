import argparse
import copy
from datetime import datetime
import os
from pathlib import Path
import subprocess
import sys
#import working_scad

def main(**kwargs):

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

    if False:
        import action_delete_generated_files
        action_delete_generated_files.main(**kwargs)

    kwargs["run_oomp_populate"] = True

    kwargs["run_oomp"] = True

    kwargs["run_action"] = True
    #kwargs["run_action"] = False

    kwargs["run_scad"] = True

    kwargs["run_svg"] = True

    kwargs["generate_stl"] = True

    import working
    working.run(**kwargs)
    from helper._framework.discovery import ROOT
    from helper._framework.documentation import generate_documentation
    generate_documentation(ROOT)

def run_with_log():
    """Run the CLI in a child so native tools' output is captured too."""
    started = datetime.now().astimezone()
    log_dir = Path(__file__).resolve().parent / 'logs' / 'action_make_all'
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
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env,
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
