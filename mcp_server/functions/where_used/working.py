import json
import os
from functools import lru_cache
from pathlib import Path

from mcp_server.catalog import DEFAULT_PARTS, Identifier, Limit, Offset, catalog, page

DEFAULT_INDEX = DEFAULT_PARTS.parents[1] / "oomp_electronic_project_version_5/usage/index.json"


@lru_cache(maxsize=1)
def usage(path, modified, size):
    if size > 64 * 1024 * 1024:
        raise ValueError
    data = json.loads(path.read_bytes())
    if not isinstance(data, dict) or data.get("schema_version") != 1 or not isinstance(data.get("usage"), dict):
        raise ValueError
    return data["usage"]


def working(identifier: Identifier, limit: Limit = 10, offset: Offset = 0) -> dict:
    """Find recorded project and board links, quantities and reference designators in the optional local usage index."""
    db = catalog()
    record, error = db.resolve(identifier)
    if error:
        return error
    key = record["id"]
    configured = os.getenv("OOMP_USAGE_INDEX", str(DEFAULT_INDEX) if db.root == DEFAULT_PARTS else "")
    try:
        if not configured:
            raise FileNotFoundError
        path = Path(configured)
        stat = path.stat()
        rows = usage(path, stat.st_mtime_ns, stat.st_size).get(key, [])
        if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
            raise ValueError
    except FileNotFoundError:
        return {"status": "unavailable", "id": key}
    except (OSError, ValueError, RecursionError):
        return {"status": "invalid_index", "id": key}
    fields = ("project_id", "name", "board_explorer_url", "github_url", "board_url",
              "oomp_url", "quantity", "references")
    result = page(rows, offset, limit)
    result["items"] = [{k: row[k] for k in fields if k in row} for row in result["items"]]
    return {"status": "found", "id": key, **result}
