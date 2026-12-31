"""Import a local browser file into a ranked intake. No network or catalogue generation."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile

from kicad_agents.browser_research_agent import _check_url, open_drawing
from kicad_agents.ranked_intake import ROOT, batch_folder


def create_files(files):
    """Validate every existing file first. Publish complete files without replacement."""
    for path, data in files.items():
        if path.is_symlink() or (path.exists() and path.read_bytes() != data):
            raise FileExistsError(f"Different content at {path}. Review the existing evidence.")
    for path, data in files.items():
        if path.exists():
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        temp = NamedTemporaryFile(dir=path.parent, suffix=".tmp", delete=False)
        try:
            with temp:
                temp.write(data)
            os.link(temp.name, path)
        finally:
            Path(temp.name).unlink(missing_ok=True)
    for path, data in files.items():
        if path.read_bytes() != data:
            raise ValueError(f"Evidence changed during import at {path}")


def encoded(meta):
    return (json.dumps(meta, ensure_ascii=False, indent=2) + "\n").encode()


def timestamp(path):
    return datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat()


def pdf_info(path):
    data = path.read_bytes()
    with open_drawing(path) as doc:
        pages = doc.page_count
    if path.read_bytes() != data:
        raise ValueError("The PDF changed during inspection")
    return data, sha256(data).hexdigest(), pages


# Reviewed local files from the legacy 4UCON member catalogue. HTTP cannot
# authenticate a download. Pin both recorded URLs and the inspected bytes.
# This exception is for offline provenance only, never for network requests.
_FOUR_UCON_PDFS = {
    "18510": "9f9718b9e5b1246ad2aee58c091f985edbf9a2e5bd5d078bad82e1068052d541",
    "19269": "95bfa1b6cc48974d930924323caa0cddd3c14d024f75022bc7b14709fd417956",
    "12969": "c278b4132429c61ad322e423156a5a010e8bc3f8c5c22232ccf06b6f9fa89fef",
    "10956": "23ca05fa836ef0eb4ac29869c912ac62157e7819d2a4593d3f77ccad0520867a",
    "19646": "36195702e97d18ceeda7dd55a6837b1dd22443f47a6e08dce92ac71525a1f11b",
}


def _check_pdf_sources(order, listing, url, digest):
    base = "http://www.4uconnector.com/online/"
    if (order in _FOUR_UCON_PDFS and digest == _FOUR_UCON_PDFS[order]
            and listing == base + "SearchPro.asp?FormName=ProSearch&FormAction=search&s_GroupNo=&sample=0&s_keyword=" + order
            and url == base + f"object/4udrawing/{order}.pdf"):
        return
    _check_url(listing)
    _check_url(url)


def stage_pdf(stage, path, order, listing, url=None, reuse=None, root=ROOT):
    if not order.strip() or bool(url) == bool(reuse):
        raise ValueError("Supply an order and either a browser PDF URL or a prior capture record")
    data, digest, pages = pdf_info(path)
    if reuse:
        if reuse.name == "capture.yaml":
            # The earlier project queue stored the digest but omitted page counts.
            # Derive the count only after matching its local browser receipt.
            import yaml
            prior = yaml.safe_load(reuse.read_bytes())
            if not isinstance(prior, dict) or prior.get("sha256") != digest:
                raise ValueError("Reused drawing differs from the original capture")
            prior.setdefault("pages", pages)
            for field in ("captured_utc", "original_filename", "source_url", "acquisition_method"):
                if not isinstance(prior.get(field), str) or not prior[field].strip():
                    raise ValueError(f"Missing {field} in original capture")
        else:
            prior = json.loads(reuse.read_bytes())
        if (prior["sha256"], prior["pages"]) != (digest, pages):
            raise ValueError("Reused drawing differs from the original capture")
        meta = {k: prior[k] for k in ("source_url", "acquisition_method", "captured_utc", "original_filename")}
        meta["reused_from"] = reuse.resolve().relative_to(root.resolve()).as_posix()
    else:
        meta = dict(source_url=url, acquisition_method="Codex in-app Browser",
                    captured_utc=timestamp(path), original_filename=path.name)
    _check_pdf_sources(order, listing, meta["source_url"], digest)
    meta.update(listing=listing, heading=order, sha256=digest, pages=pages)
    create_files({stage / "datsheet.pdf": data, stage / "capture.json": encoded(meta)})
    return meta


def attach_pdf(stage, evidence, definition):
    """The definition owns its identity. A family document cannot change it."""
    from zcode_part_details import read_definition
    part = read_definition(definition)
    raw = (stage / "capture.json").read_bytes()
    meta = json.loads(raw)
    data, digest, pages = pdf_info(stage / "datsheet.pdf")
    _check_pdf_sources(meta["heading"], meta["listing"], meta["source_url"], digest)
    if (meta["sha256"], meta["pages"], meta["heading"], meta["source_url"], meta["listing"]) != (
            digest, pages, part["part_number_manufacturer"], part["datasheet_url"], part["product_url"]):
        raise ValueError("Review the staged PDF, order code and both source URLs against the definition")
    create_files({definition.with_name("datsheet.pdf"): data, evidence / "datasheet.json": raw})
    return meta


def photo(evidence, path, role, url, screenshot=False):
    from PIL import Image
    from io import BytesIO
    _check_url(url)
    if role not in {"photo", "reference", "source_photo", "pinout", "product"}:
        raise ValueError("Unknown image role")
    data = path.read_bytes()
    with Image.open(BytesIO(data)) as image:
        ext = {"PNG": ".png", "JPEG": ".jpg", "WEBP": ".webp", "GIF": ".gif"}.get(image.format)
        if not ext:
            raise ValueError("Unsupported image type")
        width, height = image.size
        image.verify()
    with Image.open(BytesIO(data)) as image:
        image.load()
        if screenshot:
            # An image-only browser tab may produce a blank full-page JPEG
            # despite a visible drawing in the viewport. Ignore compression noise.
            from PIL import ImageStat
            if max(ImageStat.Stat(image.convert("RGB")).stddev) < 1.0:
                raise ValueError("Nearly blank screenshot. Inspect and recapture the visible viewport.")
    dest = evidence / (role + ext)
    if any(p != dest and p.suffix != ".json" for p in evidence.glob(role + ".*")):
        raise FileExistsError(f"Review existing {role} capture first")
    meta = dict(file=dest.name, url=url, original_filename=path.name,
                method="Codex in-app Browser " + ("screenshot" if screenshot else "original image"),
                width_px=width, height_px=height, captured_utc=timestamp(path), sha256=sha256(data).hexdigest())
    create_files({dest: data, dest.with_suffix(".json"): encoded(meta)})
    return meta


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", default="301_600")
    parser.add_argument("reference", help="Rank and optional reviewed variant suffix, e.g. 302b")
    sub = parser.add_subparsers(dest="action", required=True)
    pdf = sub.add_parser("pdf", help="Stage a browser PDF or checked local family drawing under tmp")
    pdf.add_argument("file", type=Path)
    pdf.add_argument("--order", required=True)
    pdf.add_argument("--listing", required=True)
    origin = pdf.add_mutually_exclusive_group(required=True)
    origin.add_argument("--url", help="Actual PDF URL from the in-app browser")
    origin.add_argument("--reuse", type=Path, help="Previous datasheet.json or research/capture.yaml matching the local file")
    sub.add_parser("attach", help="Attach the reviewed PDF to an existing new definition").add_argument("id")
    image = sub.add_parser("photo", help="Import a browser image into the evidence folder")
    image.add_argument("file", type=Path)
    image.add_argument("--url", required=True)
    image.add_argument("--role", default="photo")
    image.add_argument("--screenshot", action="store_true")
    args = parser.parse_args()
    folder = batch_folder(ROOT, args.batch)
    match = re.fullmatch(r"([0-9]{3,})([a-z]?)", args.reference)
    guide, = folder.glob("oomp*full.json")
    if not match or match[1] not in {f"{c['rank']:03}" for c in json.loads(guide.read_bytes())["components"]}:
        parser.error("Reference outside the selected queue")
    stage = ROOT / "tmp" / args.batch / args.reference
    evidence = folder / "evidence" / args.reference
    if args.action == "pdf":
        result = stage_pdf(stage, args.file, args.order, args.listing, args.url, args.reuse)
    elif args.action == "photo":
        result = photo(evidence, args.file, args.role, args.url, args.screenshot)
    else:
        if not re.fullmatch(r"electronic_[a-z0-9_]+", args.id):
            parser.error("Supply a canonical OOMP ID")
        result = attach_pdf(stage, evidence, ROOT / "config/zcode_part_details" / args.id / "working.yaml")
    print(stage if args.action == "pdf" else evidence)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
