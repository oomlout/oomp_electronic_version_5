import hashlib
import re
from typing import Literal

from kicad_agents import kicad_sexpr as sx
from mcp_server.cad import manifest_assets, public_assets
from mcp_server.catalog import Identifier, catalog


def numbers(node):
    if sx.tag(node) == "pin":
        number = sx.value(node, "number")
        if not number:
            raise ValueError("Unnumbered pin")
        yield number
    for child in node:
        if isinstance(child, list):
            yield from numbers(child)


def inspect_asset(db, result, kind):
    entries = [a for a in result["assets"] if a["kind"] == kind]
    if len(entries) != 1 or not entries[0]["exists"]:
        return {"error": "Expected one local export"}, set()
    item = entries[0]
    check = {"source_matches": bool(item["source"]) and item["source"] == result["references"].get(kind),
             "source_hash_recorded": bool(re.fullmatch("[a-f0-9]{64}", str(item["source_sha256"])))}
    try:
        path = db.root / item["path"].removeprefix("parts/")
        with path.open("rb") as f:
            content = f.read(4194305)
        if len(content) > 4194304:
            raise ValueError
        check["sha256_matches"] = hashlib.sha256(content).hexdigest() == item["sha256"]
        root = sx.parse(content.decode("utf-8"))
        check["file_version"] = sx.value(root, "version")
        if kind == "symbol" and sx.tag(root) == "kicad_symbol_lib":
            symbols = sx.children(root, "symbol")
            if len(symbols) != 1:
                raise ValueError
            pins = set(numbers(symbols[0]))
        elif kind != "symbol" and sx.tag(root) == "footprint":
            pins = {str(pad[1]) for pad in sx.children(root, "pad") if pad[1]}
        else:
            raise ValueError
        check["unique_numbers"] = len(pins)
        if not pins:
            check["error"] = "No numbered pins" if kind == "symbol" else "No numbered pads"
        return check, pins
    except (IndexError, OSError, ValueError, RecursionError):
        return {**check, "error": "Unreadable, oversized or invalid KiCad export"}, set()


def working(identifier: Identifier, variant: Literal["machine_solder", "hand_solder"] = "machine_solder") -> dict:
    """Check exported KiCad hashes, sources, symbol pin numbers and numbered pads. Always review electrical behavior manually."""
    db = catalog()
    result = manifest_assets(db, identifier)
    if result["status"] != "found":
        return result
    symbol, pins = inspect_asset(db, result, "symbol")
    footprint, pads = inspect_asset(db, result, variant)
    raw = db.records[result["id"]].get("pins", {})
    entries = raw.items() if isinstance(raw, dict) else enumerate(raw, 1) if isinstance(raw, list) else []
    recorded = {str((p if isinstance(p, dict) else {}).get("number", str(k).removeprefix("pin_")))
                for k, p in entries}
    checks = {"symbol": symbol, variant: footprint}
    ok = (result["manifest_status"] == "complete" and result["format_version"] == 1
          and pins and pins == pads and (not recorded or recorded == pins)
          and len({a["kind"] for a in result["assets"]}) == len(result["assets"])
          and "Unrecognized asset entry omitted" not in result["issues"]
          and all("error" not in c and all(c.values()) for c in checks.values()))
    return {**public_assets(db, result), "status": "matched" if ok else "needs_review", "checks": checks,
            "pins_without_pads": sorted(pins - pads), "pads_without_pins": sorted(pads - pins),
            "catalog_only": sorted(recorded - pins) if recorded else None,
            "symbol_only": sorted(pins - recorded) if recorded else None,
            "manual_review": "Check pin functions, orientation, land pattern and ratings against the datasheet."}
