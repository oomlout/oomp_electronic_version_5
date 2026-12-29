import asyncio
import hashlib
import subprocess

from kicad_agents import kicad_sexpr as sx
from mcp_server.cad import manifest_assets
from mcp_server.catalog import Identifier, catalog


def source_digest(masters, kind, reference):
    if not isinstance(reference, str) or reference.count(":") != 1 or any(
            c in reference for c in ("/", "\\", "..", "\0")):
        raise ValueError
    if kind == "symbol":
        library = reference.split(":")[0]
        path = masters.library_root / "symbols" / f"{library}.kicad_sym"
        if path.stat().st_size > 32 * 1024 * 1024 or path.resolve() != path:
            raise ValueError
        # Same expanded symbol, quoting and serialization as kicad_library_agent.
        content = sx.dumps(masters.symbol(reference)).encode()
    else:
        path = masters.footprint_path(reference)
        if not path or not path.is_file():
            raise KeyError
        if path.stat().st_size > 4194304 or path.resolve() != path:
            raise ValueError
        content = path.read_bytes()
    return hashlib.sha256(content).hexdigest()


async def working(identifier: Identifier) -> dict:
    """Check source revisions against local KiCad masters. Footprint references identify OOMP placements."""
    return await asyncio.to_thread(lookup, identifier)


def lookup(identifier):
    db = catalog()
    result = manifest_assets(db, identifier)
    if result["status"] != "found":
        return result
    try:
        from kicad_agents.kicad_library_agent import Masters
        masters = Masters()
        version = subprocess.run([str(masters.root / "bin/kicad-cli.exe"), "version"],
                                 capture_output=True, text=True, timeout=8, check=True,
                                 creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)).stdout.strip()
    except (ImportError, OSError, ValueError, subprocess.SubprocessError):
        return {"status": "unavailable", "id": result["id"], "hint": "Check OOMP_KICAD_ROOT and kicad-cli.exe"}
    rows = []
    refs = db.references(db.records[result["id"]])
    for kind in ("symbol", "machine_solder", "hand_solder"):
        ref = result["references"].get(kind)
        if not ref and refs.get(kind):
            sources = [a["source"] for a in result["assets"] if a["kind"] == kind]
            ref = sources[0] if len(sources) == 1 else None
        if not ref:
            continue
        row = {"kind": kind, "reference": refs.get(kind, "")}
        entries = [a for a in result["assets"] if a["kind"] == kind and a["source"] == ref]
        expected = entries[0]["source_sha256"] if len(entries) == 1 else None
        try:
            digest = source_digest(masters, kind, ref)
            row.update(sha256=digest, status="unverified" if not expected else
                       "matched" if expected == digest else "changed")
        except (FileNotFoundError, KeyError):
            row["status"] = "missing"
        except (OSError, ValueError, IndexError, TypeError, RecursionError):
            row["status"] = "unreadable"
        rows.append(row)
    ok = rows and all(row["status"] == "matched" for row in rows) and result["manifest_status"] == "complete"
    return {"status": "matched" if ok else "needs_review", "id": result["id"],
            "version": version, "master_revision": result.get("master_revision"), "items": rows}
