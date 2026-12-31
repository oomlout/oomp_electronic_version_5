"""Compact, offline work briefs for project candidate queues. Never changes a decision."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
import re

from kicad_agents.cad_research import normalize
from kicad_agents.ranked_references import STATUS, mappings, check_assignment

ROOT = Path(__file__).resolve().parents[1]


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def batch_folder(root, name):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
        raise ValueError("Use a queue directory name")
    folder = root / "queue" / name
    if not folder.is_dir():
        raise ValueError(f"Missing queue {folder}")
    return folder


def ranked_batches(root, batch=None):
    """Read registered queues and reject accidental reimports, including across batches."""
    if batch:
        folders = [batch_folder(root, batch)]
    else:
        folders = sorted({p.parent for p in (root / "queue").glob("*/oomp*full.json")})
    if not folders:
        raise ValueError("No ranked guides found in queue/")
    ranks, sites, batches = {}, {}, {}
    for folder in folders:
        if len(list(folder.glob("oomp*full.json"))) != 1:
            raise ValueError(f"{folder.name}: expected one ranked guide")
        for name in ("progress.csv", "references.csv"):
            if not (folder / name).is_file():
                raise ValueError(f"{folder.name}: missing {name}. Finish registering the batch first.")
        jobs = load_jobs(folder)
        for rank, (_, row, placements) in jobs.items():
            if rank in ranks:
                raise ValueError(f"Rank {rank} occurs in {ranks[rank]} and {folder.name}")
            ranks[rank] = folder.name
            if row["status"] not in ("pending", "research", STATUS, "scene prepared"):
                raise ValueError(f"{folder.name} rank {rank}: unknown status {row['status']!r}")
            for audit, _ in placements:
                site = audit["board"], audit["reference"]
                if site in sites:
                    raise ValueError(f"Duplicate placement {site} at ranks {sites[site]} and {rank}")
                sites[site] = rank
        if not jobs:
            raise ValueError(f"{folder.name}: empty guide")
        batches[folder] = jobs
    return dict(sorted(batches.items(), key=lambda item: min(item[1])))


def check_guide(folder, path):
    manifest = folder / "ranked_batch.json"
    if manifest.exists():
        meta = json.loads(manifest.read_bytes())
        if (meta.get("version") != 1 or meta.get("batch") != folder.name
                or meta.get("sha256") != hashlib.sha256(path.read_bytes()).hexdigest()):
            raise ValueError(f"Check the original upload and manifest for {folder.name}")


def progress_row(row, note=""):
    return dict(rank=row["rank"], component=row["component"], placements=row["placements"],
                status="research" if note else "pending", order="", catalogue_id="",
                symbol="", footprint="", model="", policy="", marking="", page="",
                marking_notes="", board_review=note or row["verify"], assembly="", definition="",
                datasheet="", sha256="", scene_xyz_mm="")


def load_jobs(folder):
    """Join on every board and reference. Equal placement counts can hide swapped rows."""
    guide_path, = folder.glob("oomp*full.json")
    check_guide(folder, guide_path)
    guide = json.loads(guide_path.read_bytes())
    ledger = read_csv(folder / "progress.csv")
    audit = read_csv(folder / "references.csv")
    lookup = {(int(x["rank"]), x["board"], x["reference"]): x for x in audit}
    if len(lookup) != len(audit):
        raise ValueError("Duplicate placement in references.csv")
    jobs = {}
    for component, progress in zip(guide["components"], ledger, strict=True):
        rank = component["rank"]
        if (rank in jobs or rank != int(progress["rank"]) or component["component"] != progress["component"]
                or int(progress["placements"]) != component["placements"]):
            raise ValueError(f"Check progress.csv against the input for {rank}")
        sites = []
        for board, refs in component["where_used"].items():
            for ref in refs:
                key = rank, board, ref
                entry = guide["evidence"][board]["references"][ref]
                if key not in lookup or entry["rank"] != rank:
                    raise ValueError(f"Check placement {key}")
                sites.append((lookup.pop(key), entry))
        if len(sites) != component["placements"]:
            raise ValueError(f"Placement count mismatch for {rank}")
        jobs[rank] = component, progress, sites
    if lookup:
        raise ValueError("Unmatched placement in references.csv")
    orders = folder / "orders.json"
    if orders.exists():
        recorded = json.loads(orders.read_bytes())
        actual = {str(n): p["order"].split(" | ") for n, (_, p, _) in jobs.items()
                  if p["status"] == "scene prepared"}
        expected = {k: [v[0] for v in variants.values()] for k, variants in recorded.items()}
        if actual != expected:
            raise ValueError("orders.json differs from progress.csv. Rebuild progress.py before resuming.")
        notes = json.loads((folder / "research.json").read_bytes())
        board_parts = mappings(folder)
        if {str(n): p["catalogue_id"].split(" | ") for n, (_, p, _) in jobs.items()
                if p["status"] == STATUS} != {k: list(v) for k, v in board_parts.items()}:
            raise ValueError("board_parts.json differs from progress.csv")
        for n, (component, p, _) in jobs.items():
            if p["status"] == STATUS:
                check_assignment(component, board_parts[str(n)])
                if p["order"] or p["footprint"]:
                    raise ValueError(f"Unexpected promotion of board reference {n}")
            if p["status"] != "scene prepared" and (str(n) in notes) != (p["status"] in ("research", STATUS)):
                raise ValueError(f"Rebuild progress.py before resuming rank {n}")
    return jobs


# Match explicit review instructions, avoiding pin names and logic-level
# instructions such as "WP and HOLD" and "Hold PDN low".
ASSEMBLY_HOLD = re.compile(
    r"\b(?:hold assembly|review hold|rf hold)\b|"
    r"(?:^|[.!?\|]\s+)hold(?:[.:]|\s+(?:for|pending|until|substitution|original|board|centre|"
    r"historical|orientation|all|source|\d+(?:\.\d+)?\s*mm|SWCH-\d+)\b)", re.I)


def summary(jobs):
    counts = Counter()
    models = Counter()
    for _, row, sites in jobs.values():
        counts[row["status"]] += 1
        counts["placements"] += len(sites)
        counts["multiple layouts"] += len({a["layout"] for a, _ in sites}) > 1
        for status in ("review", "unchecked"):
            counts["identity " + status] += sum(a["eagle_identity"] == status for a, _ in sites)
        if row["status"] == STATUS:
            counts["reference placements"] += len(sites)
            counts["explicit assembly holds"] += 1
        if row["order"]:
            counts.update(row["policy"].split(" | "))
            counts["explicit assembly holds"] += bool(ASSEMBLY_HOLD.search(row["assembly"]))
            counts["orders without footprint"] += row["footprint"].split(" | ").count("")
            models.update(x for x in row["model"].split(" | ") if x.lower().endswith(".step"))
    return dict(counts, step_entries=models.total(), step_paths=len(models),
                next_pending=next((n for n, (_, p, _) in jobs.items() if p["status"] == "pending"), None))


def pad_rows(entry):
    names = defaultdict(list)
    for number, name in entry["pin_names"]:
        names[str(number)].append(name)
    return [[number, names.get(str(number), []), net, kind, size["x"], size["y"],
             pos["x"], pos["y"], pos.get("rotation"), drill]
            for number, kind, net, size, pos, drill, layers in entry["pads"]]


def brief(job, folder, pads=False):
    component, row, sites = job
    rank = component["rank"]
    groups = defaultdict(list)
    warnings = []
    for audit, entry in sites:
        groups[audit["layout"]].append((audit, entry))
        issues = [f"{key}={audit[key]}" for key, expected in
                  (("board_hash", "match"), ("schematic_hash", "match"),
                   ("eagle_identity", "consistent"), ("net_conflicts", "0"), ("assembly", "unspecified"))
                  if audit[key] != expected]
        if issues:
            warnings.append([audit["board"], audit["reference"], *issues])
    result = dict(rank=rank, component=row["component"], status=row["status"],
                  flags=component["review_flags"], values=component["values"], fields=component["source_fields"],
                  check=row["board_review"], layouts=[], warnings=warnings)
    if row["order"]:
        result.update(order=row["order"], policy=row["policy"], marking=row["marking"],
                      evidence_page=row["page"], assembly=row["assembly"], definition=row["definition"])
    if row["status"] == STATUS:
        result.update(board_parts=mappings(folder)[str(rank)], assembly=row["assembly"],
                      definition=row["definition"], model=row["model"])
    captures = [p.name for p in (folder / "evidence").glob(f"{rank:03}*") if p.is_dir()]
    stage = folder.parents[1] / "tmp" / folder.name / f"{rank:03}"
    if captures or stage.exists():
        result["evidence_folders"] = sorted(captures)
        result["staged_files"] = sorted(p.name for p in stage.glob("*") if p.is_file())
        if row["status"] == "pending":
            warnings.append("Check existing local work before downloading or creating files")
    if len(groups) > 1:
        warnings.append("Compare each layout separately before proposing board matches")
    for layout, members in groups.items():
        audit, entry = members[0]
        numbers = Counter(p[0] for p in entry["pads"] if p[0])
        result["layouts"].append(dict(layout=layout, count=len(members),
            example=[audit["board"], audit["reference"]], footprint=entry["pcb_library_id"],
            physical_pads=len(entry["pads"]), numbered_ids=len(numbers),
            repeated_ids={k: v for k, v in numbers.items() if v > 1}))
    if pads:
        result["columns"] = "pad, symbol names, net, type, width, height, x, y, rotation, drill (mm, degrees)"
        result["sites"] = [[a["board"], a["reference"], e["eagle"], pad_rows(e)] for a, e in sites]
    return result


def leads(root, terms, step=None):
    """Match exact identifiers separately from punctuation-insensitive search leads."""
    recipes = json.loads((root / "source_file/display_render/recipes.json").read_bytes())
    tokens = {normalize(s) for s in terms if len(normalize(s)) >= 4}
    exact = {s.casefold() for s in terms}
    def matches(name):
        value = normalize(name)
        return any(t in value for t in tokens)
    paths = []
    for parent in ("config/zcode_part_details", "parts_source"):
        for path in (root / parent).iterdir():
            if path.is_dir() and matches(path.name):
                paths.append(path.relative_to(root).as_posix())
    for p in (Path.home() / "Downloads").glob("*.pdf"):
        if matches(p.stem):
            paths.append(str(p))
    captures = []
    ledgers = (root / "queue").glob("*/progress.csv") if tokens else ()
    for ledger in ledgers:
        for row in read_csv(ledger):
            if not row.get("order") or not matches(row["order"]):
                continue
            for capture in (ledger.parent / "evidence").glob(f"{int(row['rank']):03}*/datasheet.json"):
                meta = json.loads(capture.read_bytes())
                if matches(meta["heading"]):
                    captures.append([meta["heading"], capture.relative_to(root).as_posix()])
    result = dict(exact_recipe_orders=[], related_orders=[], local_leads=sorted(paths)[:10],
                  local_lead_count=len(paths), capture_records=captures[:10])
    from kicad_agents.evidence_registry import INDEX, find
    if tokens and (root / INDEX).exists():
        result["pdf_groups"] = find(root, terms, limit=3)
    templates = []
    for key, recipe in recipes.items():
        order = recipe.get("represented_mpn") or ""
        if order.casefold() in exact:
            result["exact_recipe_orders"].append([order, key])
        elif matches(order) and len(result["related_orders"]) < 8:
            result["related_orders"].append([order, key])
        model = recipe.get("model", {})
        if step and Path(model.get("relative_path", "")).name.casefold() == step.casefold():
            templates.append([key, model.get("sha256"), model.get("expected_bounds_mm"),
                              model.get("display_scale_xyz"), model.get("required_adapter")])
    if step:
        result.update(step_examples=templates[:5], step_count=len(templates))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rank", type=int, nargs="?", help="Defaults to first pending rank")
    parser.add_argument("--batch", help="Limit to one queue. Otherwise follow all ranked guides in rank order.")
    parser.add_argument("--summary", action="store_true")
    parser.add_argument("--pads", action="store_true", help="Show every physical pad and net at every site")
    parser.add_argument("--match", action="append", help="Order or family search, repeatable")
    parser.add_argument("--step", help="Exact KiCad STEP filename to look up reviewed examples")
    args = parser.parse_args()
    try:
        batches = ranked_batches(ROOT, args.batch)
    except (KeyError, ValueError, OSError) as exc:
        parser.error(str(exc))
    folders = {n: folder for folder, batch in batches.items() for n in batch}
    jobs = {n: batches[folders[n]][n] for n in sorted(folders)}
    totals = summary(jobs)
    rank = totals["next_pending"] if args.rank is None else args.rank
    if args.summary or rank is None:
        result = totals
        if not args.batch:
            result["batches"] = {f.name: summary(batch) for f, batch in batches.items()}
    else:
        if rank not in jobs:
            parser.error(f"Rank {rank} was not found in the selected queues")
        folder = folders[rank]
        result = brief(jobs[rank], folder, args.pads)
        result["batch"] = folder.name
    if args.match or args.step:
        result["leads_only"] = leads(ROOT, args.match or [], args.step)
    print(json.dumps(result, ensure_ascii=False, indent=None if args.pads else 2))


if __name__ == "__main__":
    main()
