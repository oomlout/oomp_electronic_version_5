import json
from pathlib import Path


def manifest_assets(db, identifier):
    """Internal source data for integrity and installed-library checks."""
    record, error = db.resolve(identifier)
    if error:
        return error
    key = record["id"]
    base = db.root / key / "data" / "kicad"
    manifest = base / "manifest.json"
    result = {"status": "found", "id": key, "references": record.get("kicad", {}),
              "manifest_status": "missing", "issues": [], "assets": []}
    try:
        if manifest.resolve() != manifest or manifest.stat().st_size > 512 * 1024:
            raise ValueError
        data = json.loads(manifest.read_bytes())
        if (not isinstance(data, dict) or data.get("oomp_id") != key
                or not isinstance(data.get("assets"), list)
                or not isinstance(data.get("issues", []), list)):
            raise ValueError
    except FileNotFoundError:
        return result
    except (ValueError, OSError, RuntimeError, RecursionError):
        result["manifest_status"] = "invalid"
        return result

    result["manifest_status"] = data.get("status", "unknown")
    result["format_version"] = data.get("format_version")
    result["master_revision"] = Path(str(data.get("master_installation") or "")).name
    result["issues"] = data.get("issues", [])
    for item in data["assets"]:
        kind = item.get("kind") if isinstance(item, dict) else None
        name = item.get("file") if isinstance(item, dict) else None
        # Only current, conventional exports. Never follow client or manifest paths.
        expected = {"symbol": f"{key}.kicad_sym",
                    "machine_solder": f"machine_solder/{key}.kicad_mod",
                    "hand_solder": f"hand_solder/{key}.kicad_mod"}
        if not isinstance(kind, str) or kind not in expected or name != expected[kind]:
            result["issues"].append("Unrecognized asset entry omitted")
            continue
        file = base / Path(name)
        try:
            present = file.is_file() and file.resolve() == file
        except (OSError, RuntimeError):
            present = False
        result["assets"].append({"kind": kind, "source": item.get("source"), "exists": present,
                                 "source_sha256": item.get("source_sha256"), "sha256": item.get("sha256"),
                                 "path": "parts/" + file.relative_to(db.root).as_posix() if present else None})
    return result


def public_assets(db, result):
    """Expose placement references separately from private source library identifiers."""
    if result["status"] != "found":
        return result
    refs = db.references(db.records[result["id"]])
    entries = []
    for item in result["assets"]:
        entry = item.copy()
        if entry["kind"] != "symbol":
            entry.pop("source")
        entries.append(entry)
    return {**result, "references": refs, "assets": entries}
