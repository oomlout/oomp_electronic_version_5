"""Load a process snapshot of generated parts, independent of the working directory."""

import json
import logging
import os
import re
from collections import defaultdict
from threading import Lock
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Annotated

import yaml
from pydantic import Field

from .engineering import parameters

HERE = Path(__file__).resolve().parent
DEFAULT_PARTS = HERE.parent / "parts"
FOOTPRINT_LIBRARIES = {"machine_solder": "OOMP_MachineSolder", "hand_solder": "OOMP_HandSolder"}
CACHE_VERSION = 4
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
Limit = Annotated[int, Field(ge=1, le=50)]
Offset = Annotated[int, Field(ge=0)]
Identifier = Annotated[str, Field(min_length=1, max_length=512, pattern=r"\S")]
Query = Annotated[str, Field(max_length=512)]


def normalize(value):
    return " ".join(str(value).casefold().split())


def tokens(value):
    return re.findall(r"[^\W_]+", normalize(value))


def project(path):
    """Keep a small allowlist. In particular, omit generator and intake history."""
    raw = yaml.load(path.read_bytes(), Loader=LOADER)
    if not isinstance(raw, dict) or raw.get("id") != path.parent.name:
        raise ValueError("Missing or mismatched component id")
    record = {key: raw[key] for key in (
        "id", "category", "manufacturer", "manufacturers", "distributors",
        "part_number_manufacturer", "part_number_lcsc", "part_number_jlcpcb",
        "part_numbers_lcsc", "part_numbers_manufacturer", "datasheet_url",
        "dimensions_mm", "ic_dimensions_mm", "link_github", "pins", "kicad",
        "lcsc_search", "oomp_datasheet_common_with",
    ) if raw.get(key)}
    record.update(
        name=raw.get("name_readable") or raw.get("name") or raw["id"],
        short_code=raw.get("md5_6_alpha_upper") or raw.get("md5_6_alpha"),
        words=raw.get("bip_39_3_word_space"),
        taxonomy=[raw[f"taxonomy_{i}"] for i in range(1, 10) if raw.get(f"taxonomy_{i}")],
    )
    record["parameters"] = parameters(raw, record["taxonomy"])
    legacy = raw.get("md5_6_alpha_legacy")
    if legacy and normalize(legacy) != normalize(record["short_code"]):
        record["legacy_short_code"] = str(legacy).upper()
    if not isinstance(record.get("kicad", {}), dict):
        raise ValueError("Invalid kicad mapping")
    # Ensure the cold and cached representations have the same JSON types.
    return json.loads(json.dumps(record, default=str, allow_nan=False))


def aliases(record):
    for key in ("id", "short_code", "legacy_short_code", "words", "part_number_manufacturer",
                "part_number_lcsc", "part_number_jlcpcb"):
        if record.get(key):
            yield normalize(record[key])
    if record["words"]:
        yield normalize(record["words"]).replace(" ", "_")
    for key in ("manufacturers", "distributors", "part_numbers_lcsc", "part_numbers_manufacturer"):
        entries = record.get(key)
        if isinstance(entries, list):
            for entry in entries:
                code = entry.get("part_number") if isinstance(entry, dict) else entry
                if code:
                    yield normalize(code)


def summary(record):
    return {k: record[k] for k in ("id", "name", "category", "short_code", "words",
                                   "part_number_manufacturer", "part_number_lcsc") if k in record}


def page(items, offset, limit):
    end = offset + limit
    return {"total": len(items), "offset": offset, "next_offset": end if end < len(items) else None,
            "items": items[offset:end]}


def load_cache(path, root):
    try:
        cache = json.loads(path.read_bytes())
        if cache["version"] == CACHE_VERSION and cache["root"] == str(root):
            if isinstance(cache["records"], dict):
                return cache["records"]
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return {}


def save_cache(path, root, entries):
    temp = None
    try:
        path.parent.mkdir(exist_ok=True)
        with NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as out:
            temp = Path(out.name)
            json.dump({"version": CACHE_VERSION, "root": str(root), "records": entries}, out)
        temp.replace(path)
    except OSError as exc:
        logging.warning("Cannot save optional catalogue cache: %s", exc)
        if temp:
            temp.unlink(missing_ok=True)


def packaged_footprints(root):
    """Only offer placement references that exist in the generated OOMP libraries."""
    by_id = defaultdict(dict)
    for kind, library in FOOTPRINT_LIBRARIES.items():
        directory = root.parent / "kicad_libraries" / f"{library}.pretty"
        for path in directory.glob("*.kicad_mod"):
            if path.is_file() and not path.is_symlink():
                by_id[path.stem][kind] = f"{library}:{path.stem}"
    return by_id


class Catalog:
    def __init__(self, root, cache=None, previous=None):
        self.revision = 1
        self.root = root.resolve(strict=True)
        self.records = {}
        self.errors = []
        self.exact = defaultdict(list)
        self.text = {}
        if previous is None:
            previous = load_cache(cache, self.root) if cache else {}
        footprints = packaged_footprints(self.root)
        current = {}
        for folder in sorted(self.root.iterdir()):
            path = folder / "working.yaml"
            try:
                if not path.is_file() or not path.resolve().is_relative_to(self.root):
                    continue
                stat = path.stat()
                signature = [stat.st_mtime_ns, stat.st_size]
                old = previous.get(folder.name)
                if (isinstance(old, dict) and old.get("signature") == signature
                        and isinstance(old.get("record"), dict)
                        and old["record"].get("id") == folder.name
                        and {"name", "short_code", "words", "taxonomy"} <= old["record"].keys()
                        and isinstance(old["record"].get("parameters"), dict)
                        and isinstance(old["record"].get("kicad", {}), dict)):
                    record = old["record"]
                else:
                    record = project(path)
                current[folder.name] = {"signature": signature, "record": record,
                                        "footprints": footprints.get(folder.name, {})}
            except (OSError, yaml.YAMLError, ValueError, TypeError, RecursionError) as exc:
                self.errors.append(folder.name)
                logging.warning("Skipped %s (%s)", folder.name, type(exc).__name__)
                continue
            self.records[folder.name] = record
            keys = set(aliases(record))
            for key in keys:
                self.exact[key].append(folder.name)
            self.text[folder.name] = " ".join(tokens(" ".join(keys) + " " + " ".join(
                str(record.get(k, "")) for k in ("name", "category", "manufacturer",
                                                "manufacturers", "kicad", "lcsc_search"))))
        self.entries = current
        if cache and current != previous:
            save_cache(cache, self.root, current)

    def resolve(self, identifier):
        """Return a single unambiguous record or an explicit resolution outcome."""
        ids = self.exact.get(normalize(identifier), [])
        if len(ids) == 1:
            return self.records[ids[0]], None
        return None, {"status": "ambiguous" if ids else "not_found",
                      "total": len(ids), "candidates": ids[:20]}

    def references(self, record):
        """Keep source footprints private for provenance checks and reverse searches."""
        refs = record.get("kicad", {}).copy()
        available = self.entries[record["id"]]["footprints"]
        for kind in FOOTPRINT_LIBRARIES:
            refs[kind] = available.get(kind, "")
        return refs

    def component(self, identifier):
        """Shared component projection for tools and URI reads."""
        record, error = self.resolve(identifier)
        if error:
            return error
        component = {k: v for k, v in record.items() if k not in {"pins", "lcsc_search"}}
        component["kicad"] = self.references(record)
        component["source"] = f"parts/{record['id']}/working.yaml"
        return {"status": "found", "component": component}

    def search_cad(self, query, kinds, offset, limit):
        items = []
        term = normalize(query)
        for record in self.records.values():
            refs = self.references(record)
            for kind in kinds:
                reference = refs.get(kind)
                source = record.get("kicad", {}).get(kind, "")
                if (isinstance(reference, str) and reference
                        and (term in normalize(reference) or term in normalize(source))):
                    items.append({"id": record["id"], "kind": kind, "reference": reference})
        return page(items, offset, limit)


class LiveCatalog:
    """Replace the complete snapshot after scanning. Existing readers keep the old one."""

    def __init__(self):
        self.snapshot = None
        self.lock = Lock()

    def __call__(self):
        if self.snapshot is None:
            with self.lock:
                if self.snapshot is None:
                    root = Path(os.environ.get("OOMP_PARTS_DIR", DEFAULT_PARTS)).resolve()
                    cache = HERE / ".cache" / "catalog.json" if root == DEFAULT_PARTS else None
                    self.snapshot = Catalog(root, cache)
        return self.snapshot

    def cache_clear(self):
        with self.lock:
            self.snapshot = None

    def refresh(self):
        self()
        with self.lock:
            old = self.snapshot
            cache = HERE / ".cache" / "catalog.json" if old.root == DEFAULT_PARTS else None
            new = Catalog(old.root, cache, old.entries)
            added = new.records.keys() - old.records.keys()
            removed = old.records.keys() - new.records.keys()
            updated = {key for key in new.records.keys() & old.records.keys()
                       if new.entries[key] != old.entries[key]}
            if added or removed or updated or old.errors != new.errors:
                new.revision = old.revision + 1
                self.snapshot = new
            return {"components": len(new.records), "invalid": len(new.errors), "revision": self.snapshot.revision,
                    "added": len(added), "removed": len(removed), "updated": len(updated)}


catalog = LiveCatalog()
