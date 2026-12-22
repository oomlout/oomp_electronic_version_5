"""Apply exact, reviewed legacy selections. The work queue is not a build input."""

import csv
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=1)
def reviewed_masters():
    path = Path(__file__).with_name("config") / "kicad_reviewed_masters.csv"
    result = {}
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            key = row["id"]
            if not key or key in result or not row["symbol"] or not row["machine_solder"]:
                raise ValueError(f"Missing or duplicate reviewed KiCad selection for {key}")
            result[key] = row
    return result


def apply_reviewed_masters(extras):
    selections = reviewed_masters()
    for key in extras.keys() & selections.keys():
        part = extras[key]
        row = selections[key]
        cad = part.setdefault("kicad", {})
        for field in ("symbol", "machine_solder", "hand_solder"):
            if cad.get(field) and cad[field] != row[field]:
                raise ValueError(f"{key}: conflicting {field} master")
            cad[field] = row[field]
        cad["allow_project_fallback"] = False
        if row["datasheet"]:
            part.setdefault("kicad_symbol_metadata", {}).update(
                Datasheet=row["datasheet"], Description=row["description"]
            )
