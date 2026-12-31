"""Compare the uploaded references with the sibling checkout, read only."""
from pathlib import Path
import csv
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from functools import lru_cache

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2] / "oomp_electronic_project_version_5"


@lru_cache(None)
def read_guide(path):
    return json.loads(path.read_bytes())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else ""


def geometry(pads):
    """Canonical local centres under translation and quarter turns. Keep pin IDs and drill."""
    variants = []
    for turn in range(4):
        points = []
        for pin, kind, net, size, pos, drill, layers in pads:
            x, y = pos["x"], pos["y"]
            for _ in range(turn):
                x, y = -y, x
            points.append((str(pin), kind, x, y, size["x"], size["y"], str(drill), sorted(layers)))
        if points:
            x0, y0 = min((p[2], p[3]) for p in points)
            variants.append(sorted((k, t, round(x-x0, 4), round(y-y0, 4), *rest)
                                   for k, t, x, y, *rest in points))
    if not variants:
        return ""
    return hashlib.sha256(json.dumps(min(variants)).encode()).hexdigest()[:16]


@lru_cache(None)
def load_board(name, guide_path=HERE / "oomp_next_300_full.json", project=PROJECT):
    if not re.fullmatch(r"[a-z0-9_]+", name):
        raise ValueError(name)
    board = read_guide(guide_path)["evidence"][name]
    data = project / "parts" / name
    normalized = data / "oomp_normalized"
    eagle = board["format"] == "eagle"
    base = normalized / "original" if normalized.exists() else data / "data/original"
    hashes = []
    paths = []
    for ext in (("brd", "sch") if eagle else ("kicad_pcb", "kicad_sch")):
        key = "working." + ext
        local = base / (key if normalized.exists() else ("source_eagle." if eagle else "kicad_file.") + ext)
        # In a source-only project checkout the generated parts tree may be
        # absent. The source copy is usable under the same guide hash check.
        if not local.is_file():
            local = project / "config" / "part_details" / name / "original" / key
        actual = digest(local)
        hashes.append("match" if actual and actual == board["original_sha256"].get(key) else "different" if actual else "missing")
        paths.append(local)
    pcb = normalized / "original_converted/working.kicad_pcb" if normalized.exists() else base / "kicad_file.kicad_pcb"
    if not pcb.is_file():
        original = project / "config" / "part_details" / name
        pcb = original / ("original_converted" if eagle else "original") / "working.kicad_pcb"
    converted = digest(pcb)
    pcb_status = "match" if converted and converted == board.get("pcb_sha256") else "different" if converted else "missing"
    elements, parts = {}, {}
    if eagle and hashes == ["match", "match"]:
        try:
            layout, schematic = map(ET.parse, paths)
        except ET.ParseError:
            return (*hashes, pcb_status, elements, parts)
        for elem in layout.iterfind(".//board/elements/element"):
            elements[elem.get("name")] = elem.attrib
        for part in schematic.iterfind(".//schematic/parts/part"):
            parts[part.get("name")] = (part.attrib, [v.attrib for v in part.findall("variant")])
    return (*hashes, pcb_status, elements, parts)


def review(guide_path=HERE / "oomp_next_300_full.json", first=1, project=PROJECT):
    guide = read_guide(guide_path)
    seen = set()
    for rank, row in enumerate(guide["components"], first):
        if rank != row["rank"]:
            raise ValueError("Rank order changed")
        for board, refs in row["where_used"].items():
            brd, sch, pcb, elements, parts = load_board(board, guide_path, project)
            for ref in refs:
                e = guide["evidence"][board]["references"][ref]
                if e["rank"] != rank or (board, ref) in seen:
                    raise ValueError((rank, board, ref))
                seen.add((board, ref))
                source = e.get("eagle") or {}
                key = source.get("original") or ref
                el = elements.get(key, {})
                part, variants = parts.get(key, ({}, []))
                status = "unchecked"
                if el and part:
                    status = "consistent" if (el.get("package") == source.get("package")
                        and part.get("deviceset") == source.get("device")
                        and part.get("device", "") == (source.get("variant") or "")) else "review"
                assembly = "unspecified"
                if any(i.get("populate") == "no" for i in (part, el)):
                    assembly = "excluded"
                elif variants:
                    assembly = "check variants"
                yield dict(rank=rank, board=board, reference=ref, board_hash=brd, schematic_hash=sch,
                           converted_hash=pcb, eagle_identity=status, assembly=assembly,
                           layout=geometry(e["pads"]), net_conflicts=e.get("net_conflicts"))
    if len(seen) != guide["summary"]["distinct_placements"]:
        raise ValueError(len(seen))


if __name__ == "__main__":
    records = list(review())
    with (HERE / "references.csv").open("w", encoding="utf8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=records[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)
    for name in ("board_hash", "schematic_hash", "converted_hash", "eagle_identity", "assembly", "net_conflicts"):
        print(name, Counter(r[name] for r in records))
