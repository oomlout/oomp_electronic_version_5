"""Verify every order in the intake against the population sources without generating outputs."""
import csv
from collections import Counter
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from working_oomp_populate import build_oomp_id, legacy_options, load_definitions


def check():
    # Populate the original options in memory once, then read only the requested definitions.
    legacy = Counter(build_oomp_id(dict(option)) for option in legacy_options())
    with (HERE / "progress.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    if [int(row["rank"]) for row in rows] != list(range(1, 301)):
        raise ValueError("Rebuild the ledger in rank order")
    seen = set()
    families = Counter()
    for row in rows:
        fields = (row[k].split(" | ") for k in ("catalogue_id", "definition", "order"))
        for key, definition, order in zip(*fields, strict=True):
            if not key or key in seen:
                raise ValueError(f"Missing or duplicate order at rank {row['rank']}")
            configured = load_definitions([], exact_id=key, root=ROOT)
            if len(configured) + legacy[key] != 1:
                raise ValueError(f"Expected one population source for {key}")
            if configured:
                part, = configured
                if part["part_number_manufacturer"] != order:
                    raise ValueError(f"Check the order code for {key}")
            else:
                # The HRO USB-C record is stored in the original parts_source layout.
                import yaml
                part = yaml.safe_load((ROOT / definition).read_bytes())
            if (build_oomp_id(dict(part)) != key or Path(definition).parent.name != key
                    or not part.get("taxonomy_14") or not part.get("taxonomy_15")):
                raise ValueError(f"Check taxonomy and manufacturer fields for {key}")
            seen.add(key)
            families[part["taxonomy_2"]] += 1
    print(f"{len(rows)} ranks, {len(seen)} unique catalogue IDs, {sum(legacy[k] for k in seen)} legacy")
    print(dict(families.most_common()))


if __name__ == "__main__":
    check()
