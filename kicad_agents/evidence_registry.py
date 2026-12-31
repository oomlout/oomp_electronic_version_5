"""Search existing local PDF evidence by order, catalogue ID, URL or checksum."""
import argparse
from collections import defaultdict
from hashlib import file_digest
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

import yaml

from kicad_agents.cad_research import normalize

ROOT = Path(__file__).resolve().parents[1]
INDEX = Path("tmp/ranked_work/evidence.json")
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def checksum(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def read_meta(path):
    if path.suffix == ".json":
        return json.loads(path.read_bytes())
    return yaml.load(path.read_bytes(), Loader=LOADER) or {}


def refresh(root):
    """Group identical bytes, keeping each source and its own receipt separate."""
    docs = defaultdict(list)
    receipts = defaultdict(list)
    receipt_terms = {}
    catalogue, issues = {}, []
    cache = root / INDEX
    cache.parent.mkdir(parents=True, exist_ok=True)
    old = json.loads(cache.read_bytes()) if cache.exists() else {}
    stamps = {}

    def metadata(path):
        try:
            record = read_meta(path)
            if isinstance(record, dict):
                return record
            raise ValueError("Expected mapping")
        except (OSError, ValueError, yaml.YAMLError) as exc:
            issues.append(f"{path}: {exc}")
            return {}

    def pdf(path, key=""):
        rel = path.relative_to(root).as_posix()
        stat = path.stat()
        stamp = [stat.st_size, stat.st_mtime_ns]
        prior = old.get("files", {}).get(rel, [])
        digest = prior[2] if prior[:2] == stamp else checksum(path)
        stamps[rel] = [*stamp, digest]
        docs[digest].append(dict(path=rel, id=key))

    def receipt(path):
        row = metadata(path)
        if row.get("sha256"):
            rel = path.relative_to(root).as_posix()
            receipts[row["sha256"]].append(rel)
            receipt_terms[rel] = " ".join(normalize(str(row.get(k, ""))) for k in
                                          ("heading", "source_url", "original_filename", "listing"))

    for base in ("config/zcode_part_details", "parts_source", "parts"):
        for folder in (root / base).glob("electronic_*"):
            key = folder.name
            if base == "parts":
                folder = folder / "data"
            if key not in catalogue and (folder / "working.yaml").is_file():
                row = metadata(folder / "working.yaml")
                catalogue[key] = {field: str(row.get(field) or "") for field in
                                  ("manufacturer", "part_number_manufacturer", "part_number_lcsc",
                                   "part_number_jlcpcb", "datasheet_url")}
            for path in folder.glob("*.pdf"):
                if path.name.lower() not in ("a4.pdf", "label.pdf") and not path.stem.lower().startswith("rejected"):
                    pdf(path, key)
            for name in ("research/capture.yaml", "datasheet_source.yaml", "datasheet.json"):
                if (folder / name).is_file():
                    receipt(folder / name)
    for base, pattern in (("queue", "*/evidence/*"), ("tmp", "*/*")):
        for folder in (root / base).glob(pattern):
            if not folder.is_dir() or (base == "tmp" and not folder.name.isdigit()):
                continue
            for path in folder.glob("*.pdf"):
                if not path.stem.lower().startswith("rejected"):
                    pdf(path)
                    if path.stem not in ("datasheet", "datsheet") and path.with_suffix(".json").is_file():
                        receipt(path.with_suffix(".json"))
            for name in ("datasheet.json", "capture.json"):
                if (folder / name).is_file():
                    receipt(folder / name)
    groups = {}
    for digest, copies in docs.items():
        links = receipts.get(digest, [])
        words = [digest]
        for item in copies:
            words.extend([item["path"], *catalogue.get(item["id"], {}).values()])
        groups[digest] = dict(copies=copies, receipts=links, search=" ".join(
            [*map(normalize, words), *(receipt_terms[link] for link in links)]))
    with NamedTemporaryFile(dir=cache.parent, delete=False) as stream:
        temp = Path(stream.name)
        stream.write(json.dumps(dict(groups=groups, files=stamps, catalogue=catalogue,
                                     receipt_terms=receipt_terms)).encode())
    try:
        temp.replace(cache)
    finally:
        temp.unlink(missing_ok=True)
    return dict(catalogue_ids=len(catalogue), files=len(stamps), distinct_pdfs=len(groups),
                with_receipts=sum(bool(g["receipts"]) for g in groups.values()), issues=issues)


def find(root, terms, limit=8, per_group=5):
    """Verify current bytes and receipts on lookup, even when the index is stale."""
    index = json.loads((root / INDEX).read_bytes())
    groups = index["groups"]
    tokens = {normalize(s) for s in terms if normalize(s)}
    def matches(value):
        return any(t in value for t in tokens)

    def copy_priority(item):
        record = index["catalogue"].get(item["id"], {})
        exact = any(normalize(s) in tokens for s in record.values())
        return (not exact, not matches(normalize(item["path"])), item["path"].startswith(("parts/", "tmp/")))

    def receipt_priority(name):
        return (not matches(index.get("receipt_terms", {}).get(name, "")),
                name.endswith("datasheet_source.yaml"), name.startswith("tmp/"))

    results = []
    for digest, group in groups.items():
        if not matches(group["search"]):
            continue
        copies = []
        for item in sorted(group["copies"], key=copy_priority):
            path = root / item["path"]
            if not path.stem.lower().startswith("rejected") and path.is_file() and checksum(path) == digest:
                copies.append(item)
                if len(copies) == per_group:
                    break
        if not copies:
            continue
        sources = []
        for name in sorted(group["receipts"], key=receipt_priority):
            path = root / name
            if path.stem.lower().startswith("rejected") or not path.is_file():
                continue
            meta = read_meta(path)
            if meta.get("sha256") != digest:
                continue
            usable = (path.name == "capture.yaml" or
                      (path.suffix == ".json" and type(meta.get("pages")) is int and meta["pages"] > 0))
            usable = usable and all(isinstance(meta.get(k), str) and meta[k].strip() for k in
                                    ("source_url", "captured_utc", "original_filename", "acquisition_method"))
            sources.append(dict(receipt=name, url=meta.get("source_url"), heading=meta.get("heading"),
                                reuse_candidate=usable))
            if len(sources) == per_group:
                break
        results.append(dict(sha256=digest, copies=copies, sources=sources,
                            indexed_files=len(group["copies"]), indexed_receipts=len(group["receipts"])))
        if len(results) >= limit:
            break
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("refresh")
    command = commands.add_parser("find")
    command.add_argument("terms", nargs="+")
    command.add_argument("--all", action="store_true", help="Show every copy and receipt for every match")
    args = parser.parse_args()
    if args.action == "refresh" or not (ROOT / INDEX).exists():
        report = refresh(ROOT)
    print(json.dumps(report if args.action == "refresh" else
                     find(ROOT, args.terms, None, None) if args.all else find(ROOT, args.terms), indent=2))
