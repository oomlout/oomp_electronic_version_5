"""Run only the checked definitions in this batch, in rank order, one at a time."""
import argparse
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import tempfile

BATCH = Path(__file__).resolve().parent
ROOT = BATCH.parents[1]
QUEUE = BATCH / "queue.csv"


def read():
    original = QUEUE.read_bytes()
    with QUEUE.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if [int(row["rank"]) for row in rows] != list(range(1, 302)):
        raise ValueError("Missing or reordered candidate ranks")
    return original, rows


def record(rank, ids, status, note):
    original, rows = read()
    row = rows[rank - 1]
    if row["id"] != ids or row["status"] not in ("details_checked", "building", "retry"):
        raise ValueError(f"Rank {rank} changed during the build")
    row.update(status=status, resolution=note)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", dir=BATCH, delete=False) as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    staged = Path(out.name)
    if original != QUEUE.read_bytes():
        staged.unlink()
        raise RuntimeError("Queue changed during update. Check individual build logs.")
    staged.replace(QUEUE)


def build(rank, key, log):
    if not re.fullmatch("electronic_[a-z0-9_]+", key):
        raise ValueError("Expected one exact electronic ID")
    source = ROOT / "config/zcode_part_details" / key
    if not (source / "working.yaml").is_file():
        raise FileNotFoundError(source / "working.yaml")
    sheet = (source / "datsheet.pdf").read_bytes()
    if not sheet.startswith(b"%PDF-"):
        raise ValueError(f"Missing PDF for {key}")
    print(rank, key, flush=True)
    for args in [
        ["action_generate.py", "--filter", key, "--exact", "--check"],
        ["action_make_all.py", "--part", key, "--defer-kicad-package", "--defer-navigation"],
    ]:
        subprocess.run([sys.executable, "-B", "-X", "utf8", *args], cwd=ROOT,
                       stdout=log, stderr=subprocess.STDOUT, check=True)
    part = ROOT / "parts" / key
    for name in ("working.yaml", "README.md", "web.yaml", "data/intake_assets.yaml",
                 "label_drawer_1_5x1.svg", "label_drawer_3x2.svg"):
        if not (part / name).stat().st_size:
            raise ValueError("Empty " + name)
    if hashlib.sha256((part / "data/datasheet.pdf").read_bytes()).digest() != hashlib.sha256(sheet).digest():
        raise ValueError(f"Published PDF differs for {key}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, required=True, choices=None, help="Last reviewed rank to build")
    args = parser.parse_args()
    logs = ROOT / "tmp" / BATCH.name
    logs.mkdir(exist_ok=True, parents=True)
    failed = []
    if not 1 <= args.through <= 301:
        parser.error("Rank must be between 1 and 301")
    if any(row["status"] == "building" for row in read()[1]):
        parser.error("A serial build is active or interrupted. Inspect its log before resuming.")
    for rank in range(1, args.through + 1):
        row = read()[1][rank - 1]
        if row["status"] not in ("details_checked", "retry"):
            continue
        ids = row["id"]
        record(rank, ids, "building", "Exact check and individual build running.")
        try:
            with (logs / f"{rank:03d}.log").open("ab") as log:
                for key in ids.split(" | "):
                    build(rank, key, log)
        except (OSError, subprocess.CalledProcessError, ValueError) as error:
            print(error, file=sys.stderr, flush=True)
            record(rank, ids, "build_failed", f"Inspect tmp/{BATCH.name}/{rank:03d}.log and the part report. {error}")
            failed.append(rank)
            continue
        record(rank, ids, "built", "Individual build and PDF copy passed. Review assets, CAD and scale before shared publication.")
    if failed:
        raise SystemExit(f"Failed ranks {failed}")


if __name__ == "__main__":
    main()

