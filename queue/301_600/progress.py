"""Write a reviewable intake ledger from the guide, exact definitions and pinned recipes."""
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

import yaml

from check_scenes import HERE, ROOT, PARTS, RECIPES, variants, REUSED, catalogue_record


def records():
    guide = json.loads((HERE / "oomp_301_600_full.json").read_bytes())
    notes = json.loads((HERE / "research.json").read_bytes())
    orders = defaultdict(list)
    recipes = json.loads(RECIPES.read_bytes())
    for key, recipe in recipes.items():
        orders[recipe.get("represented_mpn")].append(key)
    with (HERE / "references.csv").open(encoding="utf8") as f:
        counts = Counter(int(row["rank"]) for row in csv.DictReader(f))
    if len(guide["components"]) != 300 or set(counts) != set(range(301, 601)):
        raise ValueError("Missing ranks")
    for i, row in enumerate(guide["components"], 301):
        if row["rank"] != i or counts[i] != row["placements"]:
            raise ValueError(f"Rank or reference count mismatch at {i}")
        note = notes.get(str(i), "")
        result = dict(rank=i, component=row["component"], placements=counts[i],
                      status="research" if note else "pending", order="", catalogue_id="",
                      symbol="", footprint="", model="", policy="", marking="", page="",
                      marking_notes="", board_review=note or row["verify"], assembly="", definition="",
                      datasheet="", sha256="", scene_xyz_mm="")
        if i in PARTS:
            parts = []
            for ref, (order, mark, page) in variants(i):
                part_row = result.copy()
                key, = orders[order]
                recipe = recipes[key]
                model = recipe["model"]
                size = model["expected_bounds_mm"]
                scale = model.get("display_scale_xyz", [1, 1, 1])
                part_row["scene_xyz_mm"] = " x ".join(
                    f"{n * factor:.3f}" for n, factor in zip(size, scale, strict=True))
                folder = ROOT / catalogue_record(ref, key).parent
                p = yaml.safe_load((folder / "working.yaml").read_bytes())
                ev = recipe["marking"]["evidence"]
                source = folder / ("working.yaml" if page is None else "datsheet.pdf")
                if ref in REUSED:
                    source = HERE / "evidence" / ref / "datasheet.pdf"
                    expected = json.loads(source.with_suffix(".json").read_bytes())["sha256"]
                else:
                    expected = ev["sha256"]
                sha = hashlib.sha256(source.read_bytes()).hexdigest()
                if (sha != expected or p["part_number_manufacturer"] != order
                        or page != ev["page"] or mark != recipe["marking"]["text"]):
                    raise ValueError(f"Evidence mismatch at {i}")
                part_row.update(status="scene prepared", order=order, catalogue_id=key,
                              symbol=p["kicad"]["symbol"], footprint=p["kicad"]["machine_solder"],
                              model=recipe["model"]["relative_path"], policy=recipe["marking"]["policy"],
                              marking=mark.replace("\n", " / "), page=page,
                              marking_notes=ev["rule"],
                              board_review=note or p["drawing_handoff"]["board_evidence"],
                              assembly=p.get("drawing_handoff", {}).get("assembly", note),
                              definition=(folder / "working.yaml").relative_to(ROOT).as_posix(),
                              datasheet=p.get("datasheet_url", ""), sha256=sha)
                parts.append(part_row)
            result = parts[0]
            if len(parts) > 1:
                for field in ("order", "catalogue_id", "symbol", "footprint", "model", "policy",
                              "marking", "page", "marking_notes", "board_review", "assembly",
                              "definition", "datasheet", "sha256", "scene_xyz_mm"):
                    result[field] = " | ".join(str(part[field]) for part in parts)
        yield result


if __name__ == "__main__":
    rows = list(records())
    with (HERE / "progress.csv").open("w", encoding="utf8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(Counter(row["status"] for row in rows))
