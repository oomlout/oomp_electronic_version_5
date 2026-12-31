"""Install one ranked full JSON upload without modifying earlier queues."""
import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

from kicad_agents.ranked_intake import ROOT, brief, load_jobs, progress_row, ranked_batches
from kicad_agents.ranked_work import writer_lock


def table(path, rows, fields=None):
    with path.open("x", encoding="utf8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields or rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def setup(root, upload, project=None, dry_run=False):
    data = upload.read_bytes()
    guide = json.loads(data)
    rows = guide["components"]
    first, last = guide["rank_range"]
    if (guide.get("schema_version") != 1 or type(first) is not int or type(last) is not int
            or first < 1 or not rows or len(rows) != last - first + 1
            or guide["summary"]["candidates"] != len(rows)
            or any(type(r["rank"]) is not int or not r["placements"] for r in rows)):
        raise ValueError("Expected a nonempty version 1 full guide with consecutive ranked placements")
    name = f"{first}_{last}"
    destination = root / "queue" / name
    manifest = dict(version=1, batch=name, sha256=sha256(data).hexdigest())
    checker = runpy.run_path(str(ROOT / "queue/next_300/check_sources.py"))
    (root / "tmp").mkdir(exist_ok=True)
    with TemporaryDirectory(dir=root / "tmp") as temp:
        folder = Path(temp) / name
        folder.mkdir()
        path = folder / f"oomp_{name}_full.json"
        path.write_bytes(data)
        audit = list(checker["review"](path, first, project or checker["PROJECT"]))
        if not audit:
            raise ValueError("Empty placement audit")
        table(folder / "references.csv", audit)
        table(folder / "progress.csv", [progress_row(row) for row in rows])
        for file in ("local_sources", "research_sources"):
            table(folder / (file + ".csv"), [], (
                "reference", "order", "evidence", "local_file", "original_url", "sha256"))
        for file in ("orders", "research", "board_parts"):
            (folder / (file + ".json")).write_bytes(b"{}\n")
        (folder / "ranked_batch.json").write_bytes((json.dumps(manifest, indent=2) + "\n").encode())
        (folder / "run.py").write_bytes((ROOT / "queue/601_1100/run.py").read_bytes())
        (folder / "README.md").write_text(
            f"# Ranks {first} to {last}\n\nFollow [ranked preparation](../../kicad_agents/RANKED_PREPARATION.md).\n\n"
            f"Start with `python -m kicad_agents.ranked_intake --batch {name} --summary` from the root.\n",
            encoding="utf8")
        jobs = load_jobs(folder)
        warnings = sum(bool(brief(job, folder, pads=True)["warnings"]) for job in jobs.values())
        with writer_lock(root):
            if destination.exists():
                raise FileExistsError(f"Queue already exists at {destination}")
            batches = ranked_batches(root) if any((root / "queue").glob("*/oomp*full.json")) else {}
            if batches:
                previous = next(reversed(batches))
                if first != max(batches[previous]) + 1:
                    raise ValueError("Expected the next consecutive rank after the current queues")
                prior = next(previous.glob("oomp*full.json"))
                if guide.get("prior_batch") and guide["prior_batch"]["sha256"] != sha256(prior.read_bytes()).hexdigest():
                    raise ValueError("Prior batch checksum mismatch")
                sites = {(a["board"], a["reference"]) for batch in batches.values()
                         for _, _, placements in batch.values() for a, _ in placements}
                for row in audit:
                    if (row["board"], row["reference"]) in sites:
                        raise ValueError(f"Duplicate placement {row['board']} {row['reference']}")
            if not dry_run:
                destination.parent.mkdir(exist_ok=True)
                folder.rename(destination)
    return dict(**manifest, installed=not dry_run, pending=len(rows), placements=len(audit),
                ranks_with_warnings=warnings)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("upload", type=Path)
    parser.add_argument("--project", type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(setup(ROOT, **vars(args)), indent=2))
    except (OSError, ValueError, RuntimeError, KeyError, TypeError, IndexError) as exc:
        parser.error(str(exc))
