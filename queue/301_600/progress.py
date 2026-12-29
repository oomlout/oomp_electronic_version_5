"""Write a reviewable intake ledger from the guide, exact definitions and pinned recipes."""
import csv
import hashlib
import io
from tempfile import NamedTemporaryFile
import json
from collections import Counter, defaultdict
from pathlib import Path

import yaml

from check_scenes import HERE, ROOT, PARTS, RECIPES, variants, REUSED, catalogue_record, marking_evidence
from kicad_agents.ranked_references import STATUS, mappings, reference_fields


def placement_notes(folder, ref, key, part):
    """Keep this rank's board review separate when reusing a catalogue order."""
    handoff = part.get("drawing_handoff", {})
    path = folder / "placement.json"
    if not path.exists():
        return handoff
    data = json.loads(path.read_bytes())
    fields = ("board_evidence", "assembly")
    if (not isinstance(data, dict) or set(data) != {"rank", "catalogue_id", *fields}
            or data["rank"] != ref or data["catalogue_id"] != key
            or any(not isinstance(data[k], str) or not data[k].strip() for k in fields)):
        raise ValueError(f"Invalid placement review at {ref} for {key}")
    return {**handoff, **{k: data[k] for k in fields}}


def records(registry=PARTS, recipes=None):
    guide = json.loads((HERE / f"oomp_{HERE.name}_full.json").read_bytes())
    notes = json.loads((HERE / "research.json").read_bytes())
    board_parts = mappings(HERE)
    if not board_parts.keys() <= notes.keys() or board_parts.keys() & set(map(str, registry)):
        raise ValueError("Board references require separate research notes and no exact order")
    orders = defaultdict(list)
    if recipes is None:
        recipes = json.loads(RECIPES.read_bytes())
    for key, recipe in recipes.items():
        orders[recipe.get("represented_mpn")].append(key)
    with (HERE / "references.csv").open(encoding="utf8") as f:
        counts = Counter(int(row["rank"]) for row in csv.DictReader(f))
    first, last = map(int, HERE.name.split("_"))
    if len(guide["components"]) != last-first+1 or set(counts) != set(range(first, last+1)):
        raise ValueError("Missing ranks")
    for i, row in enumerate(guide["components"], first):
        if row["rank"] != i or counts[i] != row["placements"]:
            raise ValueError(f"Rank or reference count mismatch at {i}")
        note = notes.get(str(i), "")
        result = dict(rank=i, component=row["component"], placements=counts[i],
                      status="research" if note else "pending", order="", catalogue_id="",
                      symbol="", footprint="", model="", policy="", marking="", page="",
                      marking_notes="", board_review=note or row["verify"], assembly="", definition="",
                      datasheet="", sha256="", scene_xyz_mm="")
        if str(i) in board_parts:
            result.update(reference_fields(ROOT, row, board_parts[str(i)]))
        if i in registry:
            parts = []
            for ref, (order, mark, page) in variants(i, registry):
                part_row = result.copy()
                key, = orders[order]
                recipe = recipes[key]
                model = recipe["model"]
                size = list(model["expected_bounds_mm"])
                if "radial_stretch" in model:
                    size[2] += model["radial_stretch"]["extra_height"]
                scale = model.get("display_scale_xyz", [1, 1, 1])
                part_row["scene_xyz_mm"] = " x ".join(
                    f"{n * factor:.3f}" for n, factor in zip(size, scale, strict=True))
                folder = ROOT / catalogue_record(ref, key).parent
                p = yaml.safe_load((folder / "working.yaml").read_bytes())
                handoff = placement_notes(HERE / "evidence" / ref, ref, key, p)
                ev = marking_evidence(ref, recipe, p)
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
                              board_review=note or handoff["board_evidence"],
                              assembly=handoff.get("assembly", note),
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


def entry(ref, order, kind, local, meta):
    path = local.resolve().relative_to(ROOT)
    digest = hashlib.sha256(local.read_bytes()).hexdigest()
    url = meta.get("source_url") or meta.get("url")
    if not url or digest != meta["sha256"]:
        raise ValueError(f"Check the original URL and checksum for {path}")
    return dict(reference=ref, order=order, evidence=kind, local_file=path.as_posix(),
                original_url=url, sha256=digest)


def research_sources(rows):
    """Keep unresolved leads and rejected variants out of the approved source index."""
    for row in rows:
        folder = HERE / "evidence" / str(row["rank"])
        for local in sorted(folder.glob("*")):
            if local.suffix.lower() not in {".pdf", ".png", ".jpg", ".gif", ".webp"}:
                continue
            excluded = local.stem.startswith("rejected_")
            if row["status"] not in ("research", STATUS) and not excluded:
                continue
            meta = json.loads(local.with_suffix(".json").read_bytes())
            if meta.get("file", local.name) != local.name:
                raise ValueError(f"Wrong research capture for {local}")
            kind = "rejected" if excluded else "unresolved"
            yield entry(row["rank"], "", f"{kind} {local.stem.removeprefix('rejected_')}", local, meta)


def local_sources(rows, registry=PARTS):
    """Index verified local documents separately from catalogue and board approvals."""
    for row in rows:
        rank = row["rank"]
        if rank not in registry:
            continue
        for (ref, (order, _, page)), definition in zip(
                variants(rank, registry), row["definition"].split(" | "), strict=True):
            folder = HERE / "evidence" / ref
            if page is not None:
                local = (folder / "datasheet.pdf" if ref in REUSED else
                         ROOT / Path(definition).parent / "datsheet.pdf")
                meta = json.loads((folder / "datasheet.json").read_bytes())
                yield entry(ref, order, "primary PDF", local, meta)
            else:
                meta = json.loads((folder / "listing.json").read_bytes())
                pages = meta.get("screenshots", {}).get("pages", {})
                if not pages and "capture" not in meta:
                    product = json.loads((folder / "product.json").read_bytes())
                    if product["url"] != meta["listing"]:
                        raise ValueError(f"Wrong local listing capture for {ref}")
                if "capture" in meta:
                    capture = meta["capture"]
                    yield entry(ref, order, "listing", folder / capture["file"], capture)
                for number, capture in pages.items():
                    yield entry(ref, order, f"page {number}", folder / capture["file"], capture)
            for local in sorted(folder.glob("*.pdf")):
                if local.name == "datasheet.pdf" or local.name.startswith("rejected_"):
                    continue
                meta = json.loads(local.with_suffix(".json").read_bytes())
                yield entry(ref, order, local.stem, local, meta)
            for name in ("photo", "product", "reference", "source_photo", "pinout", "kit", "firmware", "drive"):
                info = folder / (name + ".json")
                if info.exists():
                    capture = json.loads(info.read_bytes())
                    yield entry(ref, order, name, folder / capture["file"], capture)


def indexes(registry=PARTS, recipes=None, selected_only=False):
    rows = [row for row in records(registry, recipes) if not selected_only or row["rank"] in registry]
    sources = list(local_sources(rows, registry))
    research = list(research_sources(rows))
    indexed = {item["local_file"] for item in sources + research}
    for rank in registry:
        for ref, _ in variants(rank, registry):
            for path in (HERE / "evidence" / ref).glob("*"):
                if path.suffix.lower() in {".pdf", ".jpg", ".jpeg", ".webp", ".png", ".gif"}:
                    if path.relative_to(ROOT).as_posix() not in indexed:
                        raise ValueError(f"Unindexed evidence for {ref}. Review the capture and metadata at {path}")
    result = {}
    for filename, items in (("local_sources.csv", sources), ("research_sources.csv", research),
                            ("progress.csv", rows)):
        stream = io.StringIO(newline="")
        fields = rows[0] if filename == "progress.csv" else (
            "reference", "order", "evidence", "local_file", "original_url", "sha256")
        writer = csv.DictWriter(stream, fieldnames=fields,
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(items)
        result[HERE / filename] = stream.getvalue().encode("utf8")
    return result, Counter(row["status"] for row in rows)


def replace_file(path, data):
    """Replace each index atomically. A retry can rebuild all three from orders.json."""
    if path.exists() and path.read_bytes() == data:
        return
    with NamedTemporaryFile(dir=path.parent, delete=False, suffix=".tmp") as stream:
        temp = Path(stream.name)
    try:
        temp.write_bytes(data)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


if __name__ == "__main__":
    outputs, counts = indexes()
    for path, data in outputs.items():
        replace_file(path, data)
    print(counts)
