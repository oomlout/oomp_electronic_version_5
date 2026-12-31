"""Check the ranked intake against the original upload and local PDF evidence."""
import argparse
import csv
import hashlib
import re
from pathlib import Path
import sys
from collections import Counter

import pymupdf
import yaml

BATCH = Path(__file__).resolve().parent
ROOT = BATCH.parents[1]
sys.path.insert(0, str(ROOT))
import zcode_part_details as z

ORIGINAL = "428098feb1e421c4f6db47afd6fb387cf1df8f06ff548bd8d4e14e83e07639df"
INDEX = BATCH / "evidence.csv"
FIELDS = ("rank", "id", "file", "sha256", "source_url", "listing", "family_sheet_listing",
          "acquisition_method", "captured_utc", "copied_from")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_pdf(path, receipt):
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == receipt["sha256"], f"Hash mismatch for {path}")
    with pymupdf.open(stream=raw, filetype="pdf") as doc:
        require(doc.page_count and not doc.needs_pass, f"Cannot read {path}")
        doc.load_page(doc.page_count - 1)


def reviewed_urls(receipt, part):
    """Allow only verified public product selectors in saved URLs."""
    if part.get("manufacturer") == "4UCON" and part.get("part_number_manufacturer") == "18510":
        from kicad_agents.ranked_evidence import _check_pdf_sources
        if receipt["family_sheet_listing"] or receipt["source_url"] != "http://www.4uconnector.com/online/object/4udrawing/18510.pdf":
            return False
        _check_pdf_sources("18510", receipt["listing"], receipt["source_url"], receipt["sha256"])
        return True
    if any("?" in receipt[k] for k in ("listing", "family_sheet_listing")):
        return False
    url = receipt["source_url"]
    if "?" not in url:
        return True
    match = re.fullmatch(
        r"https://datasheet\.lcsc\.com/datasheet/pdf/[a-f0-9]{32}\.pdf\?productCode=(C[0-9]+)", url)
    return bool(match and match[1] == part.get("part_number_jlcpcb")
                and receipt["listing"] == f"https://www.lcsc.com/product-detail/{match[1]}.html")


def verify(write=False):
    raw = (BATCH / "oomp_electronic_component_candidates.yaml").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == ORIGINAL, "Candidate upload changed")
    candidates = yaml.safe_load(raw)["components"]
    with (BATCH / "queue.csv").open(encoding="utf8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    receipts = {}
    if not write:
        with INDEX.open(encoding="utf8", newline="") as stream:
            for rec in csv.DictReader(stream):
                receipts.setdefault(rec["id"], []).append(rec)
    evidence, owners, orders = [], set(), set()
    for n, (candidate, row) in enumerate(zip(candidates, rows, strict=True), 1):
        for field in ("rank", "component", "category", "evidence_type", "boards", "placements", "verify"):
            require(str(candidate[field]) == row[field], f"Rank {n} changed {field}")
        used = candidate["where_used"]
        require(n == candidate["rank"] and len(used) == candidate["boards"] and
                sum(map(len, used.values())) == candidate["placements"], f"Counts for rank {n}")
        if row["status"] == "matched":
            require(row["id"] in owners, f"Missing earlier owner for {n}")
            continue
        if row["status"] == "needs_evidence":
            require(not row["id"] and row["resolution"], f"Unexplained hold at {n}")
            continue
        require(row["status"] in ("built", "added", "building", "build_failed", "details_checked", "retry"),
                f"Unreviewed rank {n}")
        for key in row["id"].split(" | "):
            require(key.startswith("electronic_") and key not in owners, f"Duplicate or missing ID at {n}")
            owners.add(key)
            source = ROOT / "config/zcode_part_details" / key
            part = yaml.safe_load((source / "working.yaml").read_bytes())
            require(z.build_oomp_id(dict(part, taxonomy_1="electronic")) == key, f"ID mismatch at {n}")
            order = (part["manufacturer"].casefold(), part["part_number_manufacturer"].casefold())
            require(order not in orders, f"Repeated manufacturer order {order}")
            orders.add(order)
            if write:
                research = source / "research"
                records = []
                for path in [research / "capture.yaml", *sorted(research.glob("*.capture.yaml"))]:
                    cap = yaml.safe_load(path.read_bytes())
                    file = "datsheet.pdf" if path.name == "capture.yaml" else "research/" + path.name.removesuffix(".capture.yaml") + ".pdf"
                    rec = {field: cap.get(field, "") for field in FIELDS}
                    rec.update(rank=str(n), id=key, file=file)
                    records.append(rec)
            else:
                records = receipts.pop(key, [])
            require(records and records[0]["file"] == "datsheet.pdf" and
                    records[0]["listing"] == part["product_url"] and
                    records[0]["source_url"] == part["datasheet_url"], f"Sources differ at {n}")
            for rec in records:
                require(rec["rank"] == str(n) and rec["source_url"] and rec["acquisition_method"], key)
                require(reviewed_urls(rec, part),
                        f"Review URL query before saving {key}")
                path = source / rec["file"]
                if write or path.is_file() or rec["file"] == "datsheet.pdf":
                    check_pdf(path, rec)
                else:
                    print(f"Supplement available by URL only at rank {n}: {path.name}")
                evidence.append(rec)
            if row["status"] in ("built", "added"):
                check_pdf(ROOT / "parts" / key / "data/datasheet.pdf", records[0])
    require(not receipts, "Evidence contains unassigned parts")
    if write:
        with INDEX.with_suffix(".tmp").open("w", encoding="utf8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(evidence)
        INDEX.with_suffix(".tmp").replace(INDEX)
    print(f"{len(rows)} candidates, {len(owners)} distinct orders, {len(evidence)} PDF records")
    print(dict(Counter(row["status"] for row in rows)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Rebuild evidence.csv from local captures")
    verify(parser.parse_args().write)

