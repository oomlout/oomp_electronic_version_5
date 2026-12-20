"""Queue one component for OOMP review from any checkout, using only Python."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


INBOX = Path(__file__).resolve().parents[1] / "queue" / "requests"


def nonempty(value):
    if not value.strip():
        raise argparse.ArgumentTypeError("Give a value or omit this optional argument")
    return value.strip()


def public_url(value):
    url = urlsplit(value)
    if url.scheme not in ("https", "http") or not url.hostname or url.username is not None:
        raise argparse.ArgumentTypeError("Use a public HTTP(S) link without credentials")
    return value


def request_id(fields):
    """Keep exact ordering suffixes distinct. Project names do not affect identity."""
    if fields["kind"] == "generic":
        keys = ["description", "package", "requirements"]
    elif fields.get("manufacturer") and fields.get("mpn"):
        keys = ["manufacturer", "mpn"]
    elif fields.get("supplier") and fields.get("sku"):
        keys = ["supplier", "sku"]
    else:
        keys = ["product_url"]
    # Case matters for engineering units (mOhm vs MOhm) and URL paths.
    identity = {k: " ".join(fields[k].split()) for k in keys}
    if fields["kind"] == "exact" and "product_url" not in identity:
        identity = {k: value.casefold() for k, value in identity.items()}
    digest = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()[:12]
    name = identity.get("mpn") or identity.get("sku") or identity.get("description") or "product"
    label = re.sub("[^a-z0-9]+", "-", name.casefold())[:40]
    return f"part-{label.strip('-')}-{digest}"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Preview and check for duplicates without writing")
    parser.add_argument("--kind", choices=("exact", "generic"), required=True)
    parser.add_argument("--repo", required=True, type=nonempty, help="Requesting repository name or public URL")
    parser.add_argument("--source", required=True, type=nonempty, help="Relative BOM or design path and references, or user brief")
    parser.add_argument("--description", required=True, type=nonempty)
    parser.add_argument("--package", required=True, type=nonempty)
    parser.add_argument("--requirements", required=True, type=nonempty, help="Required variant, ratings and fit with units")
    for name in ("manufacturer", "mpn", "supplier", "sku", "related", "unknown", "notes"):
        parser.add_argument("--" + name, type=nonempty)
    parser.add_argument("--product-url", type=public_url)
    parser.add_argument("--datasheet-url", type=public_url)
    args = parser.parse_args(argv)
    if args.kind == "exact" and not ((args.manufacturer and args.mpn) or
                                     (args.supplier and args.sku) or args.product_url):
        parser.error("An exact request needs manufacturer + MPN, supplier + SKU or a product URL")
    fields = {key: value for key, value in vars(args).items() if key != "check" and value}
    key = request_id(fields)
    path = INBOX / (key + ".json")
    item = {"id": key, "status": "queued", "requested_utc": datetime.now(timezone.utc).isoformat(),
            **fields, "additional_sources": [], "resolution": ""}
    content = json.dumps(item, indent=2, ensure_ascii=False) + "\n"
    if args.check and not path.exists():
        print(f"Preview only: {path}")
        print(content)
        return
    try:
        if not args.check:
            INBOX.mkdir(parents=True, exist_ok=True)
            with path.open("x", encoding="utf-8") as handle:
                handle.write(content)
            if json.loads(path.read_text(encoding="utf-8")) != item:
                parser.error(f"Could not verify {path}")
            print(f"Queued: {path}")
            return
    except FileExistsError:
        pass
    existing = json.loads(path.read_text(encoding="utf-8"))
    print(f"Existing request ({existing['status']}): {path}")
    print("Compare the variant and add any new project references to additional_sources.")


if __name__ == "__main__":
    main()
