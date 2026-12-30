"""Read-only completeness checks for the generated OOMP component catalogue."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path
import random
import re
import statistics

import yaml

from component_taxonomy import package_token, validate_ic_taxonomy
from shared_datasheets import reviewed_sheet
from working_action import _verified_redirect


ROOT = Path(__file__).resolve().parent
GENERIC_LED = re.compile(
    r"electronic_led_(?:0201|0402|0603|0805|1206|(?:3|5|10)_mm)"
    r"(?:_red|_green|_blue|_yellow|_white)?(?:_clear|_tint)?"
)
STRAIGHT_HEADER = re.compile(r"electronic_connector_header_2_54_mm_pitch_through_hole_([1-9]\d*)_pin")
PIN_FAMILIES = {
    "ic", "transistor", "sensor", "led", "diode", "resistor_array", "photodiode",
    "phototransistor", "photointerrupter", "switch", "relay", "display", "module",
    "transformer", "ir_receiver", "potentiometer", "connector", "battery",
}


@dataclass(frozen=True)
class Rule:
    area: str
    points: int
    fix: str
    priority: bool = False


RULES = {
    "record": Rule("Identity", 8, "Check working.yaml, folder ID and ordered taxonomy", True),
    "name": Rule("Identity", 4, "Add a readable name"),
    "codes": Rule("Identity", 3, "Regenerate the short code and three words"),
    "dimensions": Rule("Engineering", 8, "Record positive length and width in mm", True),
    "spec": Rule("Engineering", 9, "Add structured family specifications"),
    "pins": Rule("Engineering", 8, "Check numbered pins, names and types", True),
    "pdf": Rule("Evidence", 8, "Check or add the local or shared datasheet PDF"),
    "link": Rule("Evidence", 5, "Link a local or online datasheet from the README"),
    "reference": Rule("Evidence", 7, "Cite a drawing, datasheet or pages"),
    "mpn": Rule("Sourcing", 5, "Check the maker and printed order code", True),
    "supplier": Rule("Sourcing", 5, "Add a supported supplier listing or product URL"),
    "symbol": Rule("KiCad", 8, "Check the symbol file and manifest hash", True),
    "footprint": Rule("KiCad", 8, "Check the machine footprint and manifest hash", True),
    "manifest": Rule("KiCad", 4, "Resolve the KiCad manifest review", True),
    "readme": Rule("Catalogue", 2, "Publish a README containing the part ID", True),
    "web": Rule("Catalogue", 3, "Regenerate web.yaml with the correct ID", True),
    "drawing": Rule("Catalogue", 3, "Supply a dimensioned SVG or assembly drawing"),
    "label": Rule("Catalogue", 2, "Regenerate a drawer label SVG"),
}


@dataclass
class Result:
    part_id: str
    family: str
    cad: str
    pdf: str
    checks: dict[str, bool]
    notes: list[str]

    @property
    def gaps(self):
        return [k for k in self.checks if not self.checks[k]]

    def points(self, area=None):
        keys = [k for k in self.checks if area is None or RULES[k].area == area]
        return (sum(RULES[k].points for k in keys if self.checks[k]),
                sum(RULES[k].points for k in keys))

    @property
    def score(self):
        earned, possible = self.points()
        return round(100 * earned / possible)

    @property
    def status(self):
        if not self.checks["record"]:
            return "Invalid"
        if any(RULES[k].priority for k in self.gaps) or (
                "pdf" in self.gaps and "link" in self.gaps):
            return "Review"
        return "Gaps" if self.gaps else "Complete"


def mapping(value):
    return value if isinstance(value, dict) else {}


def present(value):
    return isinstance(value, (str, int, float)) and not isinstance(value, bool) and (
        str(value).strip().lower() not in {"", "-", "?", "n/a", "none", "null", "tbd", "unknown", "unverified"}
    )


def read_mapping(path):
    try:
        raw = path.read_bytes()
        data = (json.loads(raw) if path.suffix == ".json" else
                yaml.load(raw, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)))
    except FileNotFoundError:
        return {}, f"Missing {path.name}"
    except (OSError, ValueError, yaml.YAMLError, RecursionError) as error:
        return {}, f"{path.name} - {str(error).splitlines()[0]}"
    if not isinstance(data, dict) or not data:
        return {}, f"{path.name} requires a non-empty mapping"
    return data, ""


def starts_with(path, marker):
    try:
        with path.open("rb") as stream:
            header = stream.read(1024)
            return header.startswith(marker) if marker == b"%PDF-" else marker in header
    except OSError:
        return False


def pdf_location(folder, part):
    root, key = folder.parents[1], folder.name
    if starts_with(folder / "data/datasheet.pdf", b"%PDF-"):
        return "published"
    if starts_with(root / "parts_source" / key / "datasheet.pdf", b"%PDF-"):
        return "source"
    if part.get("published_datasheet_owner") and "path" in reviewed_sheet(key, part, root):
        return "shared"
    owner = part.get("oomp_datasheet_common_with")
    if isinstance(owner, str) and owner != key and re.fullmatch(r"electronic_[a-z0-9_]+", owner):
        source = root / "parts_source" / owner
        if starts_with(source / "datasheet.pdf", b"%PDF-"):
            record, error = read_mapping(source / "working.yaml")
            if not error and not record.get("oomp_datasheet_common_with"):
                return "shared"
    intake = root / "config/zcode_part_details" / key
    if any(starts_with(path, b"%PDF-") for path in (
            root / "source_file/datasheets" / (key + ".pdf"),
            intake / "datsheet.pdf", intake / "datasheet.pdf")):
        return "source"
    return "missing"


def has_url(value):
    return isinstance(value, str) and bool(re.fullmatch(r"https?://[^/\s]+/[^\s]+", value))


def has_supplier(part):
    if has_url(part.get("product_url")) or has_url(part.get("manufacturer_product_url")):
        return True
    rows = part.get("distributors")
    return isinstance(rows, list) and any(
        isinstance(row, dict) and present(row.get("part_number")) and has_url(row.get("url"))
        and row.get("research_status") != "rejected" for row in rows
    )


def pins_ok(part):
    pins = part.get("pins")
    header = STRAIGHT_HEADER.fullmatch(str(part.get("id")))
    if not isinstance(pins, dict) or not pins or (not header and len(pins) < 2):
        return False
    seen = set()
    for pin in pins.values():
        if not all(present(mapping(pin).get(field)) for field in ("number", "name", "type")):
            return False
        number = str(pin["number"]).strip().upper()
        if number in seen:
            return False
        seen.add(number)
    if header:
        return str(len(seen)) == header[1] and seen == {str(i) for i in range(1, len(seen) + 1)}
    if part.get("taxonomy_2") == "ic":
        match = re.match(r"(?:dip|soic|sop|tssop|ssop|msop|vssop|[lwvt]?qf[np]|sot_23)_(\d+)(?:_|$)",
                         package_token(part))
        if match and (len(match[1]) > 3 or not all(str(i) in seen for i in range(1, int(match[1]) + 1))):
            return False
    return True


def spec_ok(part, family, key):
    if family == "mounting_hole":
        size = mapping(part.get("hole_size_mm"))
        return (all(present(part.get(k)) for k in ("hole_plating", "hole_style"))
                and all(present(size.get(k)) for k in ("x", "y")))
    if family == "connector":
        if any(present(v) for v in mapping(part.get("connector_details")).values()):
            return True
        if "_pitch_" in key and re.search(r"_\d+_pin(?:_|$)", key):
            return True
    electrical = mapping(part.get("electrical"))
    ratings = mapping(mapping(part.get("jlcpcb_selection")).get("ratings"))
    fields = " ".join(str(k).lower() for data in (electrical, ratings)
                      for k, v in data.items() if present(v))
    if family in {"resistor", "resistor_array"}:
        return ("_ohm" in key or "resistance" in fields) and bool(re.search("tolerance|power|current", fields))
    if family == "capacitor":
        return ("_farad" in key or "capacitance" in fields) and ("voltage" in fields or "_volt" in key)
    return any(present(v) for v in electrical.values()) or bool(re.search(
        "voltage|current|frequency|temperature|power|inductance|impedance|supply|resistance", fields))


def asset_ok(directory, assets, kind):
    if not isinstance(assets, list):
        return False
    rows = [a for a in assets if mapping(a).get("kind") == kind]
    if len(rows) != 1:
        return False
    row = rows[0]
    filename = str(row.get("file", ""))
    suffix = ".kicad_sym" if kind == "symbol" else ".kicad_mod"
    if not re.fullmatch(r"[a-zA-Z0-9_./-]+", filename) or not filename.endswith(suffix):
        return False
    try:
        path = (directory / filename).resolve()
        if not path.is_relative_to(directory.resolve()):
            return False
        data = path.read_bytes()
    except (OSError, RuntimeError):
        return False
    return bool(data) and hashlib.sha256(data).hexdigest() == row.get("sha256")


def audit(folder):
    key, data = folder.name, folder / "data"
    part, error = read_mapping(folder / "working.yaml")
    if error:
        return Result(key, "unreadable", "unknown", "unknown", {"record": False}, [error])
    notes = []
    family = str(part.get("taxonomy_2") or "unknown")
    tokens = [part.get(f"taxonomy_{i}") for i in range(1, 16)]
    valid = (part.get("id") == key == "_".join(str(v) for v in tokens if v)
             and all(present(v) for v in tokens[:3]) and bool(package_token(part)))
    try:
        validate_ic_taxonomy(part)
    except (ValueError, TypeError) as exc:
        valid = False
        notes.append(str(exc))
    if not valid:
        notes.append("Folder, working ID or taxonomy inconsistent")
    words = part.get("bip_39_3_word_array")
    dims = mapping(part.get("dimensions_mm"))
    checks = {
        "record": valid,
        "name": present(part.get("name_readable")),
        # "unknown" is a valid BIP39 word.
        "codes": present(part.get("md5_6_alpha")) and isinstance(words, list)
                 and len(words) == 3 and all(isinstance(w, str) and w.strip() for w in words),
        "dimensions": all(type(x) in (int, float) and 0 < x < math.inf
                          for x in (dims.get("length"), dims.get("width"))),
    }
    try:
        readme = (folder / "README.md").read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError):
        readme = ""
    web, error = read_mapping(folder / "web.yaml")
    if error:
        notes.append(error)
    cad_dir = data / "kicad"
    manifest, error = read_mapping(cad_dir / "manifest.json")
    if error:
        notes.append(error)
    status = str(manifest.get("status", "missing"))
    correct_id = manifest.get("oomp_id") == key
    assets = manifest.get("assets")
    selection = mapping(part.get("kicad"))
    exempt = (correct_id and status == "not_applicable" and not assets
              and selection.get("applicability") == status and present(manifest.get("reason")))
    hole = family == "mounting_hole"
    indicator = bool(GENERIC_LED.fullmatch(key))
    if family not in {"heatsink", "prototyping", "wire"} and not indicator:
        checks["spec"] = spec_ok(part, family, key)
    polarized = mapping(part.get("electrical")).get("polarized") is True
    if not exempt and (family in PIN_FAMILIES or polarized):
        checks["pins"] = pins_ok(part)
    pdf = "n/a"
    if not hole and not indicator:
        pdf = pdf_location(folder, part)
        if part.get("datasheet_warning") and pdf == "published":
            pdf = "mismatched"
            notes.append(part["datasheet_warning"])
        checks["pdf"] = pdf not in ("missing", "mismatched")
        owner = part.get("oomp_datasheet_common_with")
        if owner and not checks["pdf"]:
            notes.append(f"Check shared PDF owner {owner}. A direct owner with its own PDF is required.")
        reference = mapping(part.get("dimension_reference"))
        urls = (part.get("datasheet_url"), reference.get("datasheet_url"),
                mapping(part.get("kicad_symbol_metadata")).get("Datasheet"))
        sheet = reviewed_sheet(key, part, folder.parents[1]) if pdf in ("shared", "source") else {}
        checks["link"] = ((pdf == "published" and "(data/datasheet.pdf)" in readme)
                          or ("path" in sheet and f"]({sheet['path']})" in readme)
                          or any(has_url(url) and url in readme for url in urls))
        pages = mapping(part.get("jlcpcb_selection")).get("datasheet_pages")
        checks["reference"] = (present(reference.get("document")) or present(reference.get("drawing"))
                               or (has_url(reference.get("datasheet_url")) and present(reference.get("pdf_page")))
                               or present(part.get("datasheet_note"))
                               or (isinstance(pages, (dict, list)) and bool(pages)))
        if present(part.get("taxonomy_14")) or family == "ic":
            checks["mpn"] = present(part.get("manufacturer")) and present(part.get("part_number_manufacturer"))
        checks["supplier"] = has_supplier(part)
    if not exempt:
        checks["symbol"] = correct_id and asset_ok(cad_dir, assets, "symbol")
        checks["footprint"] = correct_id and asset_ok(cad_dir, assets, "machine_solder")
        checks["manifest"] = correct_id and status == "complete"
    checks.update(
        readme=key in readme,
        web=web.get("id") == key,
        drawing=any(starts_with(data / path, b"<svg") for path in (
            "working_svg_dimensioned.svg", "working_svg_assembly.svg",
            "drawings/dimensions.svg", "drawings/placement.svg")),
    )
    if not hole:
        checks["label"] = any(starts_with(folder / f"label_drawer_{s}.svg", b"<svg") for s in ("1_5x1", "3x2"))
    if checks.get("spec") is False:
        notes.append({
            "resistor": "Look for resistance plus tolerance, power or current for a documented variant.",
            "resistor_array": "Check resistance and tolerance, power or current for the array.",
            "capacitor": "Check capacitance and rated voltage.",
            "connector": "Record connector details or pitch and contact count.",
            "mounting_hole": "Check size, shape and plating.",
        }.get(family, "Check electrical or JLCPCB ratings for a named operating parameter."))
    if checks.get("link") is False and checks["pdf"]:
        notes.append(sheet.get("hold", "A PDF exists. Check its applicability before linking it from the part page."))
    if indicator and not checks.get("pins"):
        notes.append("Check the generic LED convention (1 K, 2 A) before documenting polarity.")
    return Result(key, family, status, pdf, checks, notes)


def detail(result):
    earned, possible = result.points()
    lines = [
        f"## {result.score}/100 | {result.status} | {result.part_id}",
        "",
        f"{earned}/{possible} applicable points. PDF {result.pdf}. KiCad {result.cad}.",
        "",
        "| Area | Points | Missing checks |",
        "| --- | ---: | --- |",
    ]
    for area in dict.fromkeys(rule.area for rule in RULES.values()):
        got, total = result.points(area)
        if total:
            gaps = ", ".join(k for k in result.gaps if RULES[k].area == area)
            lines.append(f"| {area} | {got}/{total} | {gaps or '-'} |")
    lines.append("")
    for gap in sorted(result.gaps, key=lambda k: (not RULES[k].priority, -RULES[k].points)):
        lines.append(f"- {RULES[gap].fix} ({RULES[gap].points} points)")
    lines.extend(f"- {note}" for note in result.notes)
    if not result.gaps:
        lines.append("All applicable checks passed.")
    elif result.status == "Invalid":
        lines.append("Resolve the record problem before relying on the score.")
    return "\n".join(lines)


def summary(rows, scope):
    scores = [r.score for r in rows]
    counts = Counter(r.status for r in rows)
    link_only = sum(r.gaps == ["link"] for r in rows)
    no_sheet = sum("pdf" in r.gaps and "link" in r.gaps for r in rows)
    cad = Counter(r.cad for r in rows)
    lines = [
        "# Part completeness",
        "",
        f"**{statistics.mean(scores):.1f}/100 average** across {len(rows):,} parts. "
        f"Median {statistics.median(scores):g}. {scope}",
        "",
        f"**{counts['Complete']:,}** complete | **{counts['Gaps']:,}** with gaps | "
        f"**{counts['Review']:,}** for review | **{counts['Invalid']:,}** invalid",
        "",
        "Completeness measures recorded details and files. Verify engineering and purchasing decisions separately.",
        "",
        f"- **{link_only:,}** lack only a README datasheet link. Check the existing PDF before publishing.",
        f"- **{no_sheet:,}** lack both a recognised local PDF and a public datasheet link on the part page.",
        f"- KiCad manifests report **{cad['complete']:,}** complete, **{cad['partial_approved']:,}** partially approved, "
        f"**{cad['needs_review']:,}** needing review and **{cad['not_applicable']:,}** exempt.",
        "",
        "## Most common gaps",
        "",
        "| Check | Missing / applicable | Largest affected family |",
        "| --- | ---: | --- |",
    ]
    gaps = Counter(k for r in rows for k in r.gaps)
    for k, count in gaps.most_common():
        applicable = sum(k in r.checks for r in rows)
        family, n = Counter(r.family for r in rows if k in r.gaps).most_common(1)[0]
        lines.append(f"| {RULES[k].fix} | {count:,} / {applicable:,} | {family} ({n:,}) |")
    if not gaps:
        lines.append("| All applicable checks passed | 0 | - |")
    lines.extend([
        "", "## Families", "",
        "| Family | Parts | Mean / 100 | Complete | Review or invalid | Most frequent gap |",
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ])
    families = defaultdict(list)
    for row in rows:
        families[row.family].append(row)
    for name, group in sorted(families.items(), key=lambda item: -len(item[1])):
        mean = statistics.mean(r.score for r in group)
        complete = sum(r.status == "Complete" for r in group)
        review = sum(r.status in ("Review", "Invalid") for r in group)
        common = Counter(k for r in group for k in r.gaps).most_common(1)
        top = f"{common[0][0]} ({common[0][1]})" if common else "-"
        lines.append(f"| {name} | {len(group)} | {mean:.1f} | {complete} | {review} | {top} |")
    lines.extend(["", "## Parts" if len(rows) <= 40 else "## Ten lowest scores", "",
                  "| Score | Status | Part ID | Gaps |", "| ---: | --- | --- | --- |"])
    for r in sorted(rows, key=lambda x: (x.score, x.part_id))[:40 if len(rows) <= 40 else 10]:
        lines.append(f"| {r.score} | {r.status} | `{r.part_id}` | {', '.join(r.gaps) or '-'} |")
    return "\n".join(lines)


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.writer(stream)
        writer.writerow(["id", "family", "score", "status", "gaps", "cad_status",
                         "pdf_location", "earned", "possible", *RULES, "notes"])
        for row in sorted(rows, key=lambda r: (r.score, r.part_id)):
            marks = ["n/a" if k not in row.checks else "pass" if row.checks[k] else "gap"
                     for k in RULES]
            writer.writerow([row.part_id, row.family, row.score, row.status, ", ".join(row.gaps),
                             row.cad, row.pdf, *row.points(), *marks, " ".join(row.notes)])


def catalogue_folders(parts):
    return sorted(p for p in parts.iterdir() if p.is_dir()
                  and ((p / "working.yaml").is_file() or not _verified_redirect(p)))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", help="exact part IDs for detailed reports")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--all", action="store_true", help="scan the catalogue")
    mode.add_argument("--sample", type=int, metavar="N", help="draw N parts without replacement")
    parser.add_argument("--seed", type=int, default=42, help="repeatable sample seed (default 42)")
    parser.add_argument("--family", help="restrict to this exact taxonomy_2 family")
    parser.add_argument("--csv", type=Path, help="write a filterable row for every selected part")
    parser.add_argument("--markdown", type=Path, help="save the console report as Markdown")
    args = parser.parse_args(argv)
    parts = ROOT / "parts"
    if args.ids:
        if args.all or args.sample is not None or args.family:
            parser.error("choose exact IDs or a catalogue selection")
        folders = []
        for key in dict.fromkeys(args.ids):
            if not re.fullmatch(r"[a-z0-9_]+", key) or not (parts / key).is_dir():
                parser.error(f"unknown part ID {key!r}")
            folder = parts / key
            if not (folder / "working.yaml").is_file() and _verified_redirect(folder):
                parser.error(f"{key} moved. See {folder / 'README.md'}")
            folders.append(folder)
    else:
        if not (args.all or args.sample is not None or args.family):
            parser.error("supply an ID, --family NAME, --sample N or --all")
        folders = catalogue_folders(parts)
        if args.family:
            folders = [p for p in folders if p.name.split("_", 1)[-1].startswith(args.family + "_")]
    rng = random.Random(args.seed)
    if args.sample is not None and not 1 <= args.sample <= len(folders):
        parser.error(f"sample size must be between 1 and {len(folders)}")
    if args.sample and not args.family:
        folders = rng.sample(folders, args.sample)
    with ThreadPoolExecutor(max_workers=8) as workers:
        rows = list(workers.map(audit, folders))
    if args.family:
        rows = [row for row in rows if row.family == args.family]
        if args.sample:
            if args.sample > len(rows):
                parser.error(f"only {len(rows)} parts in that family")
            rows = rng.sample(rows, args.sample)
    if not rows:
        parser.error("no matching parts")
    if args.ids or len(rows) == 1:
        report = "\n\n".join(detail(row) for row in rows)
    else:
        scope = f"Random sample with seed {args.seed}." if args.sample else "Full selection."
        report = summary(rows, scope)
    if args.csv:
        write_csv(args.csv, rows)
    if args.markdown:
        args.markdown.write_text(report + "\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
