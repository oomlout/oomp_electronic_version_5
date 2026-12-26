"""Locate evidence for the three outstanding datasheets without publishing a match."""
import argparse
import hashlib
from pathlib import Path
import re
import unicodedata


def normalized(text):
    text = unicodedata.normalize("NFKC", text).upper().replace("Μ", "U")
    return re.sub(r"\s+", " ", text)


# Keep device-specific tokens together. A table may contain many other order codes.
DOCUMENTS = {
    "FOJAN FJ-JS-3001 V2.0": {
        "document": r"\bFJ\s*-\s*JS\s*-\s*3001\b",
        "version": r"\bV\s*2\.0\b",
        "series": r"\bFRC",
        **{case: rf"(?<!\d){case}(?!\d)" for case in ("0201", "0402", "0603", "0805", "1206")},
    },
    "Samsung CL05A475KP5NRNC": {
        "code": r"\bCL05A475KP5NRNC?\b",
        "case": r"\b0402\b|\b1005\b",
        "capacitance": r"(?<![.\d])4\.7\s*UF\b",
        "dielectric": r"\bX5R\b",
        "voltage": r"(?<![.\d])10\s*V(?:DC)?\b",
        "tolerance": r"(?:±|\+/-)\s*10\s*%",
    },
    "ST LIS3DHTR": {
        "order code": r"\bLIS3DHTR\b",
        "package": r"\bLGA[\s-]*16\b",
        "packing": r"\bTAPE\s*(?:AND|&|\+)\s*REEL\b",
    },
}


def inspect_pages(pages):
    """Yield possible sources and page numbers. Never infer a rating from co-occurrence."""
    pages = [normalized(text) for text in pages]
    for title, patterns in DOCUMENTS.items():
        hits = {name: [i for i, text in enumerate(pages, 1) if re.search(regex, text)]
                for name, regex in patterns.items()}
        if not hits[next(iter(patterns))]:
            continue
        yield title, hits


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+", help="PDF files to inspect with PyMuPDF")
    args = parser.parse_args(argv)
    import pymupdf

    failed = False
    for path in args.files:
        print(path)
        try:
            data = path.read_bytes()
            with pymupdf.open(stream=data, filetype="pdf") as document:
                if not document.is_pdf or document.needs_pass:
                    raise ValueError("Expected an unlocked PDF")
                results = list(inspect_pages(page.get_text() for page in document))
        except (OSError, ValueError, RuntimeError, pymupdf.FileDataError) as exc:
            print(f"  Unable to read PDF — {exc}")
            failed = True
            continue
        print("  SHA256", hashlib.sha256(data).hexdigest())
        if not results:
            print("  No target code found in extracted text. Check scanned pages manually.")
            failed = True
        for title, hits in results:
            print(" ", title)
            for name, numbers in hits.items():
                print("   ", name, ", ".join(map(str, numbers)) or "missing")
            if not all(hits.values()):
                failed = True
    print("Review the actual table rows and source before archiving. No files were changed.")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
