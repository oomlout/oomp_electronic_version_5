import copy

import argparse
import os
from pathlib import Path
import re
import traceback


def defer_render_action(action):
    # Keep the saved recipe usable by the separate render process.
    return (os.environ.get('_OOMP_DEFER_3D') == '1' and
            Path(str(action.get('file_python', ''))).name in ('mat_render_action.py', 'pinout_render_action.py'))


def _verified_redirect(folder):
    """Accept only a README-only local move to a defined JST PH part."""
    folder = Path(folder)
    if sorted(p.name for p in folder.iterdir()) != ['README.md']:
        return False
    content = (folder / 'README.md').read_text(encoding='utf-8')
    matches = re.findall(r'\]\(\.\./(electronic_connector_jst_ph_[a-z0-9_]+)/README\.md\)', content)
    if len(matches) != 1 or 'moved' not in content.lower():
        return False
    root = folder.parent.resolve()
    target = (root / matches[0]).resolve()
    return target.parent == root and (target / 'working.yaml').is_file()


def run_checked_folders(directory, on_part_complete=None, **kwargs):
    """Retain Roboclick's ordered modes and report each folder's outcome."""
    import oomlout_roboclick as robo
    root = Path(directory)
    from kicad_agents.run_error_report import CheckpointFailure, PartBuildFailures, append_run_summary, cad_review
    failures, aliases, completed, reviews, skipped = [], [], [], [], []
    if kwargs.get('recursive_threaded'):
        print('Checked execution uses the serial runner to preserve failure reporting.')
    for folder in sorted(root.iterdir(), key=lambda p: p.name):
        if not folder.is_dir():
            continue
        if not (folder / 'working.yaml').is_file() and not (folder / 'working.oomp').is_file():
            if _verified_redirect(folder):
                aliases.append(folder.name)
            else:
                failures.append({'id': folder.name, 'mode': '', 'reason': 'Missing working definition or verified redirect'})
            continue
        job = {}
        action = {}
        try:
            job_kwargs = copy.deepcopy(kwargs)
            job_kwargs.pop('directory', None)
            job_kwargs['folder'] = str(folder)
            jobs = robo._build_folder_mode_jobs(**job_kwargs)
            if not jobs:
                raise RuntimeError('No runnable modes in working definition')
            expected_stop = False
            for job in jobs:
                original_run_action = robo.run_action
                def capture_action(**action_kwargs):
                    nonlocal action
                    action = action_kwargs.get('action') or {}
                    if defer_render_action(action):
                        return ""
                    return original_run_action(**action_kwargs)
                robo.run_action = capture_action
                try:
                    result = robo.run_single(**job)
                finally:
                    robo.run_action = original_run_action
                base = job['workings'].get(job['mode'], {})
                if result in ('exit', 'exit_no_tab'):
                    if action.get('command') in ('exit', 'exit_no_tab'):
                        skipped.append({'id': folder.name, 'mode': job['mode'], 'reason': 'Explicit stop action'})
                        expected_stop = True
                        break
                    raise RuntimeError(f"{job['mode']} returned {result}; see run log for action diagnostic")
                if base.get('file_test') and base.get('file_test_mode', 'exists') == 'exists' and not robo._file_tests_complete(base, job['directory_absolute']):
                    raise RuntimeError(f"{job['mode']} missing required file_test output")
            if not expected_stop:
                review = cad_review(folder)
                if review:
                    reviews.append(review)
                else:
                    completed.append(folder.name)
        except Exception as error:
            traceback.print_exc()
            failures.append({'id': folder.name, 'mode': job.get('mode', ''),
                             'script': action.get('file_python', ''), 'action': action.get('command', ''),
                             'reason': str(error)})
            continue
        if on_part_complete and not expected_stop:
            try:
                on_part_complete(folder.name)
            except Exception as error:
                summary = append_run_summary('working_action', completed, failures, aliases, reviews, skipped)
                raise CheckpointFailure(folder.name, summary, error) from error
    summary = append_run_summary('working_action', completed, failures, aliases, reviews, skipped)
    if failures:
        raise PartBuildFailures(summary['totals']['failed'], summary)
    return summary
#process
#  locations set in working_parts.odsis 
#  export to working_parts.csvhe best letrence_ doside of the board
#  run this script

def main(on_part_complete=None, **kwargs):
    import oomlout_roboclick
    import working_oomp

    #delete options
    run_delete = False
    run_delete = True
    filter_part_name = ""

    #run delete
    if run_delete:
        kwargs2 = copy.deepcopy(kwargs)
        filter_part_name = filter_part_name
        filters_to_run = []
        if True:
            pass
            #filters_to_run.append("all")
            #filters_to_run.append("regenerate_ai")
            filters_to_run.append("regenerate_corel")

        filters_within_directory = {}
        if True:        
            filters_within_directory["regenerate_ai"] = ["initial_generated.png", "initial_generated_trace.png"]
            filters_within_directory["regenerate_corel"] = ["label.png"]
        
        kwargs2["filters_to_run"] = filters_to_run
        kwargs2["filters_within_directory"] = filters_within_directory
        kwargs2["filter_part_name"] = filter_part_name
        import working_delete
        working_delete.main(**kwargs2)

    #run oomp creation
    if True:
        working_oomp.main(**kwargs)

    # Run the repository actions in deterministic directory order by default.
    # Callers can still opt into Roboclick's threaded runner explicitly.
    if True:
        run_kwargs = copy.deepcopy(kwargs)
        run_kwargs["directory"] = "parts"
        run_kwargs["mode"] = "all"
        run_kwargs.setdefault("recursive_threaded", False)
        run_kwargs.setdefault("threaded_subprocess_actions", False)
        directory = run_kwargs.pop('directory')
        return run_checked_folders(directory, on_part_complete=on_part_complete, **run_kwargs)

    

if __name__ == '__main__':
    # parse arguments
    argparser = argparse.ArgumentParser(description='project description')
    #--file_input -fi
    argparser.add_argument('--file_input', '-fi', type=str, default='', help='file_input')    
    args = argparser.parse_args()
    kwargs = {}
    # update kwargs with args
    kwargs.update(vars(args))

    
    
    
    
    main(**kwargs)
