"""Read the ranked inventory only. Project matches without rendering a single view."""
import argparse
import collections
import csv
import json
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from helper.dimension import classic, profiles, reviewed

WORK = ROOT / "tmp/ranked_work"
REPORT = WORK / "review"


def record(x):
    # The compact inventory stops at taxonomy_8. A few connectors include
    # an additional construction token. Read only those original records.
    if x["t"][0] == "connector" and x["t"][-1]:
        path = ROOT/"parts_source"/x["id"]/"working.yaml"
        part = yaml.load(path.read_bytes(), Loader=getattr(yaml,"CSafeLoader",yaml.SafeLoader))
        part.setdefault("id", x["id"])
        return part
    return dict(x["extra"], id=x["id"], manufacturer=x["maker"], part_number_manufacturer=x["order"],
                dimensions_mm=x["d"], zcode_part_source=x["intake"], pins=range(x["pins"]),
                **{f"taxonomy_{i}":value for i,value in enumerate(x["t"], 2)})


def risk(x):
    body = (x["extra"].get("package_drawing") or {}).get("body")
    c = x["extra"].get("connector_dimensions_mm") or {}
    notes = []
    if body:
        notes.append(f"Separate body {body}. Check projection and source")
    if c.get("positions") and c.get("pitch"):
        span = round((c["positions"]-1)*c["pitch"], 5)
        notes.append(f"Contact span {span} mm" + (" exceeds 10 mm" if span>10 else ""))
    return ". ".join(notes) or "No independently approved body"


def missing(x):
    d = x["d"]
    if x["order"] == "PJ-332A-6A":
        return "Verify supplier suffix against PJ-332A sheet 1 and front projection"
    if "outline_height" in d and "maximum_thickness" in d:
        return "Check outline, glass and flex against manufacturer and revision"
    if any(k.startswith("estimated_") for k in d):
        return "Estimates excluded. Obtain mechanical outline"
    if "width" in d:
        return "Need matching length and projection"
    return "No verified pair of body dimensions. Board data cannot replace an outline"


def evaluate(r,x):
    part = record(x)
    group = profiles.family(part)
    if int(r["priority"]) != group:
        raise ValueError(f"Inventory route mismatch {x['id']} / {group} vs {r['priority']}")
    suspect = x["d"] == {"length":10,"width":5}
    absent = not (x["old"] or x["a4"])
    proposal, ref, reason = "unchanged", "", ""
    if part.get("diagram_geometry_unverified"):
        proposal, reason = "hold", "Explicit geometry hold"
    else:
        try:
            p = profiles.resolve(part)
            review = None if x["intake"] else reviewed.reviewed_dimensions(part)
            if review:
                p = profiles.resolve(dict(part,dimensions_mm=review["dimensions_mm"]))
            if p and (x["intake"] or review):
                proposal = "improve" if x["a4"] else "new A4"
                ref,reason = p.reference,p.note
            elif profiles.is_default(part):
                proposal,reason = "evidence",risk(x)
            elif absent:
                proposal,reason = "evidence",missing(x)
            elif not p:
                reason = "Keep current treatment pending an approved exact rule"
            else:
                reason = "Existing explicit review takes priority"
        except ValueError as exc:
            proposal,reason = "conflict",str(exc)
    return dict(rank=group, family=r["work_group"], id=x["id"], order=x["order"], before=r["current"],
                flag="10x5" if suspect else "neither" if absent else "", decision=proposal, source=ref,
                detail=reason, input_fields=", ".join(sorted(x["d"])),
                predicted_mechanical_files="dimensions.svg/png and a4.svg/png/pdf, thumbnails, manifest and contact sheet"
                if ref else "")


def classic_report(data):
    """Classify the classic-only snapshot without touching the main review proofs."""
    output = WORK / "classic_review" / "routes.csv"
    output.parent.mkdir(exist_ok=True)
    counts = collections.Counter()
    with (WORK/"drawing_rollout_parts.csv").open(encoding="utf-8-sig") as fh, \
            output.open("w", encoding="utf-8-sig", newline="") as stream:
        out = csv.writer(stream)
        out.writerow(("id", "family", "order", "dimension_route", "reason"))
        for row in csv.DictReader(fh):
            if row["current"] != "classic only":
                continue
            item = data[row["part_id"]]
            route, reason = classic.select(record(item))
            counts[route] += 1
            out.writerow((item["id"], row["work_group"], item["order"], route, reason))
    print(output, dict(counts))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--classic", action="store_true", help="Only project the classic-only snapshot")
    args = parser.parse_args()
    data = {x["id"]:x for x in json.loads((WORK/"package_audit.json").read_bytes())}
    if args.classic:
        return classic_report(data)
    with (WORK/"drawing_rollout_parts.csv").open(encoding="utf-8-sig") as fh:
        entries = [evaluate(r,data[r["part_id"]]) for r in csv.DictReader(fh)]
    if len(entries) != len(data) or len({e["id"] for e in entries}) != len(entries):
        raise ValueError("Stale or duplicate inventory IDs")
    REPORT.mkdir(exist_ok=True)
    for name, flag in (("projection",None),("suspect","10x5"),("missing","neither")):
        rows = [e for e in entries if not flag or e["flag"] == flag]
        with (REPORT/(name+".csv")).open("w",encoding="utf-8-sig",newline="") as fh:
            out = csv.DictWriter(fh,list(entries[0]))
            out.writeheader()
            out.writerows(rows)
        print(name,len(rows),dict(collections.Counter(e["decision"] for e in rows)))
    print("Matched per family",dict(collections.Counter(e["rank"] for e in entries if e["source"])))


if __name__ == "__main__":
    main()
