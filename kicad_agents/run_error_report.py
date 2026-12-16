import traceback
import json
import os
from datetime import datetime, timezone
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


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
    print(line, flush=True)
    path = run_error_log_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a', encoding='utf-8') as handle:
        handle.write('\n' + line + '\n')
    return summary


def cad_review(folder):
    path = Path(folder) / 'data/kicad/manifest.json'
    if not path.is_file():
        return None
    payload = json.loads(path.read_text(encoding='utf-8'))
    if payload.get('status') == 'needs_review':
        return {'id': Path(folder).name, 'reason': '; '.join(payload.get('issues', [])) or 'CAD review required'}
    return None
