"""Read-only checks from ranked requests to local evidence and catalogue publication."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
import re

import yaml

from kicad_agents.ranked_intake import ROOT, STATUS, ranked_batches
from shared_datasheets import reviewed_sheet


def variants(row):
    """Split only parallel fields. Board references can share a single review note."""
    fields = ["catalogue_id", "definition"]
    if row["status"] == "scene prepared":
        fields += ["order", "page", "sha256", "symbol", "footprint", "datasheet"]
    columns = [row[k].split(" | ") for k in fields]
    keys = columns[0]
    if len(set(keys)) != len(keys) or any(len(col) != len(keys) for col in columns):
        raise ValueError(f"Rank {row['rank']}: repeated ID or misaligned variants")
    for values in zip(*columns):
        item = dict(zip(fields, values))
        key = item["catalogue_id"]
        if not re.fullmatch(r"[a-z0-9_]+", key) or item["definition"] not in (
                f"config/zcode_part_details/{key}/working.yaml", f"parts_source/{key}/working.yaml"):
            raise ValueError(f"Rank {row['rank']}: check definition for {key!r}")
        if "order" in item and not item["order"].strip():
            raise ValueError(f"Rank {row['rank']}: missing order for {key}")
        yield item


def evidence_issues(root, folder, rank, item, suffix=None):
    """Verify the actual input hashed by the ledger, including legacy and listing-only rows."""
    definition = root / item["definition"]
    if not definition.is_file():
        yield "missing_definition"
        return
    if "order" not in item:
        return
    proof = folder / "evidence" / f"{rank:03}{suffix or ''}"
    # The original next_300 archive used document titles for some headings.
    # Only the later orders.json format specifies exact per-variant receipts.
    if suffix is not None or not item["page"]:
        receipt = proof / ("datasheet.json" if item["page"] else "listing.json")
        if not receipt.is_file():
            yield "missing_receipt"
        else:
            try:
                meta = json.loads(receipt.read_bytes())
                if (not isinstance(meta, dict) or meta.get("heading") != item["order"]
                        or meta.get("sha256") != item["sha256"] or not meta.get("listing")
                        or item["page"] and not 1 <= int(item["page"]) <= int(meta.get("pages", 0))):
                    yield "receipt_review"
            except (ValueError, TypeError):
                yield "receipt_review"
    if not item["page"]:
        source = definition
    elif item["definition"].startswith("parts_source/"):
        local = definition.with_name("datasheet.pdf")
        source = local if item["datasheet"] == local.relative_to(root).as_posix() else proof / "datasheet.pdf"
    else:
        # This is the source filename in zcode_part_details, before publication.
        source = definition.with_name("datsheet.pdf")
    if not source.is_file():
        yield "missing_source"
    else:
        with source.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != item["sha256"]:
                yield "source_hash_changed"


def publication_indexes(root):
    links = set()
    for page in (root / "navigation").rglob("README.md"):
        links.update(re.findall(r"/parts/([a-z0-9_]+)(?=[/)#])", page.read_text(encoding="utf8")))
    path = root / "kicad_libraries/manifest.json"
    manifest = json.loads(path.read_bytes()) if path.is_file() else {"parts": [], "entries": []}
    return (links, {p["oomp_id"] for p in manifest["parts"]},
            {(e["oomp_id"], e["kind"]) for e in manifest["entries"]})


def publication_issues(root, key, expected, indexes):
    links, packaged, entries = indexes
    part = root / "parts" / key
    if not (part / "working.yaml").is_file():
        yield "not_built"
        return
    for filename in ("README.md", "web.yaml", "label_drawer_3x2.svg", "label_drawer_1_5x1.svg"):
        if not (part / filename).is_file():
            yield "missing_" + filename
    data = part / "data"
    if "pdf" in expected and not (data / "datasheet.pdf").is_file():
        record = yaml.safe_load((part / "working.yaml").read_bytes()) or {}
        if not reviewed_sheet(key, record, root).get("path"):
            yield "pdf_not_published"
    if "order" in expected and not (data / "drawings/a4.pdf").is_file():
        yield "a4_review"
    if key not in links:
        yield "navigation_missing"
    if key not in packaged:
        yield "package_missing"
    for kind, file in (("symbol", f"{key}.kicad_sym"),
                       ("machine_solder", f"machine_solder/{key}.kicad_mod")):
        if kind in expected:
            if not (data / "kicad" / file).is_file():
                yield kind + "_not_built"
            elif key in packaged and (key, kind) not in entries:
                yield kind + "_not_packaged"


def audit(root, batch=None, evidence=False, publication=False, drawings=False):
    batches = ranked_batches(root, batch)
    counts = Counter()
    ranks = defaultdict(list)
    expected = defaultdict(set)
    orders = defaultdict(set)
    groups = defaultdict(set)
    for folder, jobs in batches.items():
        path = folder / "orders.json"
        registry = json.loads(path.read_bytes()) if evidence and path.exists() else {}
        for rank, (_, row, sites) in jobs.items():
            counts[row["status"]] += 1
            counts["placements"] += len(sites)
            if row["status"] in ("pending", "research"):
                continue
            suffixes = list(registry.get(str(rank), {}))
            for index, item in enumerate(variants(row)):
                key = item["catalogue_id"]
                if drawings and "order" in item and "order" not in expected[key]:
                    from kicad_agents.component_draft import drawing_gaps
                    from kicad_agents.evidence_registry import read_meta
                    path = root / item["definition"]
                    if not path.is_file():
                        groups["missing_definition"].add(key)
                    else:
                        gaps = drawing_gaps(read_meta(path))
                        for gap in gaps:
                            groups["drawing_input_review"].add(key)
                            category = ("envelope" if gap.startswith(("dimensions_mm", "profile")) else
                                        "selection" if gap.startswith("kicad.") else
                                        "mounting" if "pitch" in gap or "drill" in gap else "pins")
                            groups["drawing_" + category].add(key)
                ranks[key].append(rank)
                if row["status"] == STATUS:
                    groups["board_reference"].add(key)
                else:
                    orders[item["order"].casefold()].add(key)
                    expected[key].add("order")
                    if item["page"]:
                        expected[key].add("pdf")
                    else:
                        groups["listing_only"].add(key)
                    if item["symbol"]:
                        expected[key].add("symbol")
                    if item["footprint"]:
                        expected[key].add("machine_solder")
                if evidence:
                    suffix = suffixes[index] if suffixes else None
                    if suffix is not None and not re.fullmatch("[a-z]?", suffix):
                        raise ValueError(f"Rank {rank}: invalid evidence suffix")
                    for issue in evidence_issues(root, folder, rank, item, suffix):
                        groups[issue].add(key)
    for ids in orders.values():
        if len(ids) > 1:
            groups["same_order_multiple_ids"].update(ids)
    if publication:
        indexes = publication_indexes(root)
        for key in ranks:
            for issue in publication_issues(root, key, expected[key], indexes):
                groups[issue].add(key)
    groups["reused_id"].update(k for k, rr in ranks.items() if len(rr) > 1)
    return dict(batches=[f.name for f in batches], ranks=sum(map(len, batches.values())),
                outcomes=dict(counts), distinct_ids=len(ranks), evidence_checked=evidence,
                publication_checked=publication, drawing_inputs_checked=drawings,
                groups={name: len(ids) for name, ids in sorted(groups.items())}), groups, ranks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", help="Inspect a single queue, skipping cross-batch comparisons")
    parser.add_argument("--evidence", action="store_true", help="Check local files and recorded SHA-256")
    parser.add_argument("--publication", action="store_true", help="Compare part outputs, navigation and KiCad")
    parser.add_argument("--drawings", action="store_true", help="Review drawing inputs on exact orders without generation")
    parser.add_argument("--show", help="Include IDs and ranks for one group from the summary")
    parser.add_argument("--limit", type=int, default=10, help="Maximum IDs to print with --show")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    try:
        result, groups, ranks = audit(ROOT, args.batch, args.evidence, args.publication, args.drawings)
    except (OSError, KeyError, ValueError, yaml.YAMLError) as exc:
        parser.error(str(exc))
    if args.show:
        if args.show not in groups:
            parser.error("Choose a reported group with the same check flags: " + ", ".join(sorted(groups)))
        keys = sorted(groups[args.show], key=lambda k: (min(ranks[k]), k))
        result["examples"] = {k: sorted(ranks[k]) for k in keys[:args.limit]}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
