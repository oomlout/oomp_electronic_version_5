"""Read the original projects and record checks for the second intake only."""
from pathlib import Path
import csv
from collections import Counter
from hashlib import sha256
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "next_300"))
from check_sources import read_guide, review

FILE = HERE / 'oomp_301_600_full.json'
FIRST = HERE.parent / 'next_300' / 'oomp_next_300_full.json'


def records():
    if sha256(FILE.read_bytes()).hexdigest() != '42d4aa8f312b85ffb2a1862a211b5ecf6e4c2f1badef5c452ead05814a9b1b4c':
        raise ValueError("Check guide revision")
    guide = read_guide(FILE)
    if sha256(FIRST.read_bytes()).hexdigest() != guide["prior_batch"]["sha256"]:
        raise ValueError("Wrong prior intake")
    previous = {(board, ref) for board, b in read_guide(FIRST)["evidence"].items() for ref in b["references"]}
    result = list(review(FILE, first=301))
    actual = {(r["board"], r["reference"]) for r in result}
    expected = {(board, ref) for board, b in guide["evidence"].items() for ref in b["references"]}
    if actual != expected or actual & previous:
        raise ValueError("Missing or overlapping references")
    counts = Counter(r["rank"] for r in result)
    if set(counts) != set(range(301, 601)) or any(counts[c["rank"]] != c["placements"] for c in guide["components"]):
        raise ValueError("Rank placement count mismatch")
    return result


if __name__ == "__main__":
    items = records()
    output = HERE / "references.csv"
    # Keep the earlier evidence intact if a partial checkout loses matches.
    # Never present earlier hash checks as results of a new audit.
    if output.exists():
        with output.open(encoding="utf8", newline="") as stream:
            previous = {(r["board"], r["reference"]): r for r in csv.DictReader(stream)}
        lost = [(r["board"], r["reference"], col)
                for r in items for col in ("board_hash", "schematic_hash", "converted_hash")
                if previous[r["board"], r["reference"]][col] == "match" and r[col] != "match"]
        if lost:
            output = HERE / "references_current.csv"
            print(f"Warning: {len(lost)} previous hash matches unavailable. Kept prior audit. See {output.name}")
    with output.open("w", encoding="utf8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=items[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(items)
    for column in ("board_hash", "schematic_hash", "converted_hash", "eagle_identity", "assembly", "net_conflicts"):
        print(column, Counter(r[column] for r in items))
