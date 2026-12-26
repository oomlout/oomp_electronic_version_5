"""Rank incomplete parts outside the queue by confirmed use on project boards."""
from __future__ import annotations

import argparse
from collections import defaultdict
import csv
from datetime import date
import json
from pathlib import Path
import re
import yaml

from action_audit_parts import GENERIC_LED, ROOT, RULES, STRAIGHT_HEADER, catalogue_folders
from kicad_agents.placement_review import FUSE, review_placement


FIELDS = ("rank", "id", "projects", "placements", "score", "status", "gaps", "first_action",
          "family", "pdf_location", "notes", "mpn", "lcsc")


def placements(project, reviews=None, project_id=""):
    """Follow the project repo's project_usage_action.build_usage_index rules."""
    if not isinstance(project.get("components"), list):
        raise ValueError("Missing project component list")
    found = defaultdict(set)
    for group in ("components", "mounting_hole_items"):
        for item in project.get(group, []):
            match = item.get("oomp") or {}
            key = match.get("oomp_id")
            if not key or match.get("status") != "matched" or match.get("accepted") is False:
                continue
            pcb = item.get("pcb") or {}
            if pcb.get("exclude_from_bom") or str(pcb.get("value")).strip().upper() == "DNF":
                continue
            if group == "components" and pcb.get("is_mounting_hole"):
                continue
            ref = item.get("reference")
            if ref:
                source = pcb.get("source_file") or ""
                review = review_placement(key, item)
                if review:
                    disposition, requirement, reason = review
                    if reviews is not None:
                        reviews[(project_id, source, str(ref), key)] = dict(
                            project=project_id, source=source, reference=ref, id=key,
                            value=pcb.get("value"), disposition=disposition,
                            requirement=requirement, reason=reason)
                    if disposition != "family":
                        continue
                found[key].add((source, str(ref)))
    return found


def board_usage(projects, reviews=None):
    usage = defaultdict(dict)
    unavailable = []
    count = 0
    for folder in sorted((projects / "parts").glob("oomp_project_*")):
        if not (folder / "working.yaml").is_file():
            continue
        file = folder / "data/generated_data/project.json"
        if not file.is_file():
            unavailable.append(folder.name)
            continue
        try:
            found = placements(json.loads(file.read_bytes()), reviews, folder.name)
        except ValueError as error:
            raise ValueError(f"{file} - {error}") from error
        count += 1
        for key, refs in found.items():
            usage[key][folder.name] = len(refs)
    if not count or not usage:
        raise ValueError(f"No usable projects under {projects / 'parts'}")
    return usage, count, unavailable


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def queue_ids(queue):
    # Even a completed CAD row is still listed in the user's queue.
    ids = {row["id"] for path in queue.glob("*.csv") for row in read_csv(path)}
    ranked = (queue / "recommended_parts_ranked.md").read_text(encoding="utf-8")
    # Range headings introduce a table. Only the remaining table rows are open.
    ranks = set(re.findall(r"^(?:### |\| )(\d+)(?:\. | \|)", ranked, re.M))
    ledger = (queue / "terra_intake_progress.md").read_text(encoding="utf-8")
    assignments = dict(re.findall(r"^\| (\d+) \| [^|]*\| ([^|]+?) \|", ledger, re.M))
    unmapped = []
    for rank in sorted(ranks, key=int):
        key = assignments.get(rank, "").strip(" `")
        if re.fullmatch(r"(?:electronic|mechanical)_[a-z0-9_]+", key):
            ids.add(key)
        else:
            unmapped.append(rank)
    for path in (queue / "requests").glob("*.json"):
        request = json.loads(path.read_bytes())
        if request.get("status") in {"queued", "in_progress", "blocked"}:
            ids.update(re.findall(r"\b(?:electronic|mechanical)_[a-z0-9_]+", json.dumps(request)))
    return ids, unmapped


def first_action(row):
    gaps = row["gaps"].split(", ")
    mpn = row.get("mpn")
    if row.get("pdf_location") == "mismatched":
        return "Replace incompatible PDF and verify the exact order code"
    if row["id"] == FUSE:
        return "Check 500 mA derating, find a 250 mA option and confirm four unknown loads. See part_fuse_1206.md"
    if gaps == ["pdf"] and mpn:
        if row.get("batch") == "resistor FOJAN FRC":
            return f"Archive FJ-JS-3001 once and check the series tables for {mpn}"
        return f"Archive the sheet covering {mpn} and verify its ordering table"
    if "record" in gaps:
        return RULES["record"].fix
    if gaps == ["link"]:
        if row["pdf_location"] == "shared" and row.get("notes"):
            return row["notes"]
        sheet = "shared PDF" if row["pdf_location"] == "shared" else "PDF"
        return f"Verify variant and link the {sheet}"
    if "pins" in gaps:
        if GENERIC_LED.fullmatch(row["id"]):
            return "Verify polarity and record anode and cathode pins"
        if STRAIGHT_HEADER.fullmatch(row["id"]):
            return "Check pin 1 orientation and record numbered contacts"
    if "pdf" in gaps and "link" in gaps:
        if mpn:
            return f"Find a datasheet covering {mpn} and verify the order code"
        return "Identify the variant and source its datasheet"
    if mpn and gaps == ["supplier"]:
        return f"Verify a supplier listing for {mpn}"
    key = next((k for k in gaps if RULES[k].priority), gaps[0])
    return RULES[key].fix


def rank_parts(rows, usage, queued):
    candidates = []
    for row in rows:
        key = row["id"]
        if key in queued or row["status"] == "Complete":
            continue
        boards = usage.get(key, {})
        item = {k: row[k] for k in FIELDS if k in row}
        item.update(projects=len(boards), placements=sum(boards.values()), first_action=first_action(row))
        candidates.append(item)
    severity = {"Invalid": 0, "Review": 1, "Gaps": 2}
    candidates.sort(key=lambda r: (-r["projects"], -r["placements"], severity[r["status"]],
                                   int(r["score"]), r["id"]))
    for rank, row in enumerate(candidates, 1):
        row["rank"] = rank if row["projects"] else ""
    return candidates


def reach(rows, usage):
    projects = set()
    total = 0
    for row in rows:
        projects.update(usage.get(row["id"], {}))
        total += row["placements"]
    return len(projects), total


def batch_label(row, part):
    """Group research leads only. A group is never evidence of compatibility."""
    family = row["family"]
    maker = part.get("manufacturer") or "unassigned"
    mpn = part.get("part_number_manufacturer") or ""
    if maker.startswith("UNI-ROYAL"):
        maker = "UNI-ROYAL"
    series = next((s for s in ("FRC", "RC", "CL", "CC", "BLM") if mpn.startswith(s)), "")
    if family == "connector":
        series = part.get("taxonomy_3", "")
    elif family == "led":
        series = part.get("taxonomy_3", "")
    return " ".join(filter(None, (family, maker, series)))


def add_research_details(candidates, source):
    """Keep order codes beside the research tasks they identify."""
    for task in candidates:
        path = source / task["id"] / "working.yaml"
        try:
            part = yaml.load(path.read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        except (OSError, yaml.YAMLError):
            part = None
        if not isinstance(part, dict):
            part = {}
        task.update(mpn=part.get("part_number_manufacturer") or "",
                    lcsc=part.get("part_number_lcsc") or "",
                    batch=batch_label(task, part))
        task["first_action"] = first_action(task)


def inventory(rows, candidates, usage, queued):
    """Sort every ID, keeping actual improvement priority separate from inventory position."""
    work = {r["id"]: r for r in candidates}
    result = []
    for row in rows:
        key = row["id"]
        boards = usage.get(key, {})
        task = work.get(key, {})
        section = ("queued" if key in queued else "complete" if not task else
                   "used with gaps" if boards else "no recorded use")
        result.append(dict(section=section, rank=task.get("rank", ""), id=key,
                           projects=len(boards), placements=sum(boards.values()), score=row["score"],
                           family=row["family"], batch=task.get("batch", ""), gaps=row["gaps"],
                           mpn=task.get("mpn", ""), lcsc=task.get("lcsc", ""),
                           first_action=task.get("first_action", "")))
    order = {"used with gaps": 0, "no recorded use": 1, "complete": 2, "queued": 3}
    result.sort(key=lambda r: (order[r["section"]], r["rank"], -r["projects"], -r["placements"],
                               int(r["score"]), r["id"]))
    return [dict(position=n, **r) for n, r in enumerate(result, 1)]


def batch_summary(items, usage):
    groups = defaultdict(list)
    for item in items:
        if item["batch"]:
            groups[item["batch"], item["gaps"]].append(item)
    result = []
    for (batch, gaps), members in groups.items():
        count, placements = reach(members, usage)
        result.append(dict(batch=batch, gaps=gaps, projects=count, placements=placements,
                           used_parts=sum(bool(r["projects"]) for r in members), parts=len(members),
                           first_rank=members[0]["rank"], first_id=members[0]["id"]))
    return sorted(result, key=lambda b: (-b["projects"], -b["placements"], -b["parts"], b["first_id"]))


def write_table(path, records, fields):
    with path.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def label(key):
    header = STRAIGHT_HEADER.fullmatch(key)
    if header:
        return f"{header[1]}-pin 2.54 mm through-hole header"
    passive = re.fullmatch(r"electronic_(resistor|capacitor)_(\d+)_(\d+(?:_\d+)?)_(.+)", key)
    units = {"ohm": "Ω", "micro_farad": "µF", "nano_farad": "nF", "pico_farad": "pF"}
    if passive and passive[4] in units:
        value, unit = passive[3].replace("_", "."), units[passive[4]]
        if unit == "Ω" and value.endswith("000") and "." not in value:
            value, unit = value[:-3], "kΩ"
        return f"{value} {unit} {passive[2]} {passive[1]}"
    return key.removeprefix("electronic_").replace("_", " ").replace("led ", "LED ")


def report(rows, candidates, usage, queued, unmapped, scanned, unavailable, groups=()):
    ranked = [r for r in candidates if r["rank"]]
    top = ranked[:10]
    projects, total = reach(top, usage)
    all_projects, all_total = reach(ranked, usage)
    excluded = sum(r["id"] in queued for r in rows)
    complete = len(rows) - excluded - len(candidates)
    lines = [
        "# Part improvement priorities", "",
        f"**{len(ranked):,} parts** outside the queue have gaps and confirmed use in "
        f"**{all_projects:,} projects** ({all_total:,} placements). "
        f"The first {len(top)} cover **{projects:,} distinct projects** and {total:,} placements.", "",
        "[Full work list](part_priorities.csv) · [All scores](part_completeness.csv) · "
        "[Scoring guide](../docs/part_completeness.md) · [Sorted inventory](part_inventory.csv) · "
        "[Research groups](part_batches.csv) · [Follow-up review](part_priority_evidence.md) · "
        "[A–G results](part_approval_progress.md) · [Previous review](part_progress.md) · "
        "[Review of the original 167](part_review.md)", "",
        "## Where to start", "",
        "More distinct projects come first. Ties favour more placements, then status "
        "(Invalid, Review, Gaps), then lower completeness and finally alphabetical ID.", "",
        "| Rank | Part | Projects | Placements | Score / 100 | First action |",
        "| ---: | --- | ---: | ---: | ---: | --- |",
    ]
    for r in ranked[:25]:
        key = r["id"]
        lines.append(f"| {r['rank']} | [{label(key)}](../parts/{key}/) | {r['projects']:,} "
                     f"| {r['placements']:,} | {r['score']} | {r['first_action']} |")
    lines.extend([
        "", "## Work that can be grouped", "",
        "Each row counts a project once. Projects can appear in multiple rows. "
        "Verify each variant before applying a common fix.", "",
        "| Work | Parts | Projects | Placements | Start at rank |",
        "| --- | ---: | ---: | ---: | ---: |",
    ])
    batches = {
        "Archive linked sheets": [r for r in ranked if r["gaps"] == "pdf"
                                   and r["pdf_location"] == "missing"],
        "Check variant coverage or find exact sheets": [r for r in ranked if r["gaps"] == "link"
                                                        and r["pdf_location"] == "shared"],
        "Record straight header contacts": [r for r in ranked if r["gaps"] == "pins"
                                             and STRAIGHT_HEADER.fullmatch(r["id"])],
        "Record generic LED polarity": [r for r in ranked if r["gaps"] == "pins"
                                         and GENERIC_LED.fullmatch(r["id"])],
        "Research missing datasheets": [r for r in ranked if "pdf" in r["gaps"].split(", ")
                                          and "link" in r["gaps"].split(", ")],
    }
    for name, batch in sorted(batches.items(), key=lambda pair: reach(pair[1], usage), reverse=True):
        if batch:
            count, qty = reach(batch, usage)
            lines.append(f"| {name} | {len(batch)} | {count:,} | {qty:,} | {batch[0]['rank']} |")
    lines.extend(["", "## Shared research opportunities", "",
                  "Groups combine related parts with the same missing checks. Each project counts once "
                  "per group. Check every ordering code before applying a common fix.", "",
                  "| Group | Missing | Used / eligible | Projects | Placements | First rank |",
                  "| --- | --- | ---: | ---: | ---: | ---: |"])
    for b in [g for g in groups if g["parts"] > 1][:12]:
        lines.append(f"| {b['batch']} | {b['gaps']} | {b['used_parts']} / {b['parts']} | "
                     f"{b['projects']} | {b['placements']} | {b['first_rank']} |")
    lines.extend([
        "", "## Scope", "",
        f"- On {date.today().isoformat()} the [catalogue audit](part_completeness.md) covered "
        f"{len(rows):,} parts. Excluded {excluded:,} listed in the [queue](../queue/) "
        f"and {complete:,} complete parts outside it.",
        "- Queue exclusions use every CAD CSV ID including closed rows, assigned IDs on the remaining "
        "intake list and explicit IDs in open requests. "
        f"{len(unmapped)} intake ranks have no assigned ID and cannot be excluded by ID.",
        f"- Read {scanned:,} project extracts from the project repository. "
        f"{len(unavailable):,} projects lacked extracts. Counted accepted matches, omitting DNF "
        "and BOM exclusions. Manufacturing volumes are unknown.",
        "- [Placement review](part_match_review.csv) lists conflicting and unverified matches "
        "excluded from these totals. Fuse family matches count towards usage only. "
        "Select hold current, trip current and voltage separately for each board.",
        f"- The CSV ends with {len(candidates)-len(ranked):,} incomplete parts with blank rank. "
        "They have no confirmed use in the available data. Filter by gaps or family for research.",
    ])
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--projects", type=Path, default=ROOT.parent / "oomp_electronic_project_version_5",
                        help="path to the project repository containing board extracts")
    args = parser.parse_args(argv)
    dest = ROOT / "report"
    rows = read_csv(dest / "part_completeness.csv")
    keys = {r["id"] for r in rows}
    if len(rows) != len(keys) or keys != {p.name for p in catalogue_folders(ROOT / "parts")}:
        parser.error("Refresh report/part_completeness.csv with action_audit_parts.py --all")
    queued, unmapped = queue_ids(ROOT / "queue")
    reviews = {}
    usage, scanned, unavailable = board_usage(args.projects, reviews)
    unknown = usage.keys() - keys
    if unknown:
        parser.error(f"Unknown catalogue IDs in project data: {', '.join(sorted(unknown))}")
    candidates = rank_parts(rows, usage, queued)
    add_research_details(candidates, ROOT / "parts_source")
    items = inventory(rows, candidates, usage, queued)
    groups = batch_summary(items, usage)
    summary = report(rows, candidates, usage, queued, unmapped, scanned, unavailable, groups)
    write_table(dest / "part_match_review.csv", reviews.values(),
                ("project", "source", "reference", "id", "value", "disposition", "requirement", "reason"))
    write_table(dest / "part_inventory.csv", items, list(items[0]))
    write_table(dest / "part_batches.csv", groups, ("batch", "gaps", "projects", "placements",
                                                    "used_parts", "parts", "first_rank", "first_id"))
    write_table(dest / "part_priorities.csv", candidates, (*FIELDS, "batch"))
    (dest / "part_priorities.md").write_text(summary, encoding="utf-8")
    print(summary.splitlines()[2])


if __name__ == "__main__":
    main()
