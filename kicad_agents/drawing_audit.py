"""Inventory published component artwork without running any generators."""
import csv
from io import StringIO
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _record(path):
    try:
        record = json.loads(path.read_bytes())
        return record if isinstance(record, dict) else {}
    except (FileNotFoundError, ValueError):
        return {}


def inspect_part(directory, sourced):
    data = directory / "data"
    drawing = data / "drawings"
    cad = data / "kicad"
    manifest = _record(drawing / "manifest.json")
    built = (directory / "working.yaml").is_file()
    status = _record(cad / "manifest.json").get("status", "missing")
    issues = []
    if not built:
        issues.append("Component not built")
    elif sourced and manifest.get("id") != directory.name:
        issues.append("Missing or mismatched drawing manifest")
        manifest = {}
    if manifest:
        status = manifest.get("cad_status", status)
        issues.extend(f"{k}: {v}" for k, v in manifest.get("gaps", {}).items()
                      if status != "not_applicable" or k not in ("placement", "schematic", "pins"))
        for name in manifest.get("outputs", {}):
            if Path(name).name != name or not (drawing / name).is_file():
                issues.append(f"Missing drawing output {name}")

    def view(name, classic=None):
        if name == "dimensions" and manifest.get("dimension_route") == "withheld":
            return "missing"
        if (name in manifest.get("views", []) and
                all((drawing / f"{name}.{ext}").is_file() for ext in ("svg", "png"))):
            return "present"
        if classic and (data / f"working_svg_{classic}.svg").is_file():
            return "classic"
        return "missing"

    def render(name):
        for sub in ("display_render", "intake_render"):
            if (data / sub / f"{name}.png").is_file():
                return sub
        return "missing"

    def present(*paths):
        return "present" if any(p.is_file() for p in paths) else "missing"

    legacy_sheet = str(manifest.get("definition", "")).startswith("parts_source/")
    row = dict(id=directory.name, source="intake" if sourced and not legacy_sheet else "legacy", built=built,
               cad=status, identification=view("identification", "part_id"),
               pins=view("pins", "square_pins"), placement=view("placement", "assembly"),
               pad_map=view("pad_map", "assembly_pins"), dimensions=view("dimensions", "dimensioned"),
               a4="missing" if manifest.get("dimension_route") == "withheld" else present(drawing / "a4.pdf"),
               dimension_route=manifest.get("dimension_route", ""),
               schematic=present(cad / "kicad_symbol_unit_1.png", data / "working_svg_schematic.svg"),
               contact_sheet=present(drawing / "contact_sheet.png", data / "working_svg_contact_sheet.png"),
               studio=render("render"), mat=render("mat"),
               labels=present(directory / "label_drawer_3x2.svg", directory / "label_drawer_1_5x1.svg"),
               datasheet=present(data / "datasheet.pdf"), readme=present(directory / "README.md"),
               web=present(directory / "web.yaml"))
    if status == "not_applicable":
        for key in ("placement", "pad_map", "pins", "schematic"):
            if row[key] == "missing":
                row[key] = "n/a"
    row["issues"] = " | ".join(issues)
    return row


def audit(root=ROOT):
    root = Path(root)
    parts = root / "parts"
    intake = {p.parent.name for p in (root / "config/zcode_part_details").glob("*/working.yaml")}
    ids = intake | {p.parent.name for p in parts.glob("electronic_*/working.yaml")}
    rows = [inspect_part(parts / key, key in intake or
                         (parts / key / "data/drawings/manifest.json").is_file()) for key in sorted(ids)]
    summary = {"parts": len(rows), "unbuilt": sum(not r["built"] for r in rows),
               "drawing_review": sum(bool(r["issues"]) for r in rows),
               "missing": {key: sum(r[key] == "missing" for r in rows)
                           for key in (rows[0] if rows else {})
                           if key not in ("id", "source", "built", "issues", "dimension_route")}}
    folder = root / "report"
    folder.mkdir(exist_ok=True)
    stream = StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]) if rows else ["id"], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    (folder / "drawing_coverage.csv").write_bytes(stream.getvalue().encode("utf-8-sig"))
    (folder / "drawing_coverage.json").write_text(
        json.dumps(dict(summary=summary, parts=rows), indent=2) + "\n", encoding="utf8")
    return summary


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
