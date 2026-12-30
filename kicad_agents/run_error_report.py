import traceback
import json
import os
from datetime import datetime, timezone
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


class CheckpointFailure(RuntimeError):
    """The component succeeded but publishing its batch stopped the build."""

    def __init__(self, part_id, summary, cause):
        self.summary = summary
        super().__init__(f"Git sync failed after {part_id}. Check the log before restarting. {cause}")


class PartBuildFailures(RuntimeError):
    """Folder processing finished and the individual failures were reported."""

    def __init__(self, count, summary=None):
        self.summary = summary
        super().__init__(f"{count} part folder{'s' if count != 1 else ''} failed")


def run_error_log_path():
    return REPOSITORY_ROOT / "report" / "errors_during_run.txt"


def log_run_error(stage, error, command=None):
    path = run_error_log_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        f"[{datetime.now(timezone.utc).isoformat()}] {stage}",
        f"Error type: {type(error).__name__}",
        f"Error message: {error}",
    ]
    if command is not None:
        lines.append(f"Command: {' '.join(str(value) for value in command)}")
    lines.extend([
        "Traceback:",
        traceback.format_exc(),
        "",
    ])
    with path.open("a", encoding="utf-8") as output_file:
        output_file.write("\n".join(lines))


def _write_summary_json(summary):
    path = Path(summary['log']).with_suffix('.summary.json')
    temporary = path.with_suffix('.json.tmp')
    temporary.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    temporary.replace(path)
    return path


def finish_make_all(part_summary, completed, failed_stage=None, error=None):
    """Keep the part retry list and add the outcome of the full build."""
    summary = dict(part_summary or {})
    summary.setdefault('log', os.environ.get('_OOMP_MAKE_ALL_LOG_PATH', ''))
    build = {'status': 'failed' if failed_stage else 'complete', 'completed': completed}
    if failed_stage:
        build.update(failed_stage=failed_stage, error=str(error))
    summary['build'] = build
    print(f"\nMake All {build['status']}" + (f" at {failed_stage}" if failed_stage else ""))
    if 'totals' in summary:
        totals = summary['totals']
        print(f"  Parts completed: {totals['completed']:,}  CAD review: {totals['reviews']:,}  "
              f"Skipped: {totals['skipped']:,}  Failed: {totals['failed']:,}")
    if 'kicad_package' in completed:
        library = completed['kicad_package']
        print(f"  KiCad: {library['assets']:,} assets across {library['parts']:,} parts, "
              f"{library['needs_review']:,} requiring review")
    if 'navigation' in completed:
        print("  Navigation: navigation/README.md")
    if 'helper_documentation' in completed:
        print(f"  Helper documentation: {completed['helper_documentation']['files_changed']:,} files updated")
    if failed_stage:
        print(f"  Error: {error}")
    if summary['log']:
        print(f"  Build report: {_write_summary_json(summary)}", flush=True)
    return summary


def append_run_summary(stage, completed, failures, aliases=(), reviews=(), skipped=(), warnings=()):
    """Append this invocation's outcomes without reading historical errors."""
    failures = list({entry['id']: entry for entry in failures}.values())
    summary = {
        'stage': stage, 'run': os.environ.get('_OOMP_MAKE_ALL_LOG_PATH') or datetime.now(timezone.utc).isoformat(),
        'log': os.environ.get('_OOMP_MAKE_ALL_LOG_PATH', ''),
        'totals': {'completed': len(completed), 'failed': len(failures), 'aliases': len(aliases),
                   'reviews': len(reviews), 'skipped': len(skipped), 'warnings': len(warnings)},
        'failed': failures, 'retry_ids': sorted(entry['id'] for entry in failures),
        'verified_aliases': list(aliases), 'reviews': list(reviews),
        'skipped': list(skipped), 'warnings': list(warnings),
    }
    line = 'Run summary: ' + json.dumps(summary, ensure_ascii=False)
    path = run_error_log_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a', encoding='utf-8') as handle:
        handle.write('\n' + line + '\n')
    report_path = path
    if summary['log']:
        report_path = _write_summary_json(summary)
    totals = summary['totals']
    print(f"\nPart build summary ({stage})")
    for label, key in [('Completed', 'completed'), ('Completed with CAD review', 'reviews'),
                       ('Verified redirects', 'aliases'), ('Skipped', 'skipped'),
                       ('Warnings', 'warnings'), ('Failed', 'failed')]:
        print(f"  {label:<26} {totals[key]:>6,}")
    for entry in failures[:10]:
        action = entry.get('script') or entry.get('action') or entry.get('mode')
        reason = ' '.join(entry['reason'].split())[:180]
        print(f"  {entry['id']}  {action or ''}  {reason}")
    if len(failures) > 10:
        print(f"  See the full report for {len(failures) - 10} more failures.")
    if len(failures) == 1:
        print(f"  Retry with python action_make_all.py --part {failures[0]['id']} --defer-kicad-package")
    print(f"  Full report  {report_path}", flush=True)
    return summary


def cad_review(folder):
    path = Path(folder) / 'data/kicad/manifest.json'
    if not path.is_file():
        return None
    payload = json.loads(path.read_text(encoding='utf-8'))
    if payload.get('status') == 'needs_review':
        return {'id': Path(folder).name, 'reason': '; '.join(payload.get('issues', [])) or 'CAD review required'}
    return None
