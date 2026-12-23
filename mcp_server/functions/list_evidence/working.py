from mcp_server.catalog import Identifier, catalog
from mcp_server.evidence import DRAWINGS, MAX_BYTES, inspect_file


def working(identifier: Identifier) -> dict:
    """List approved local PNG drawings and PDF datasheet URIs with size and availability. External URLs are metadata only."""
    db = catalog()
    record, error = db.resolve(identifier)
    if error:
        return error
    files = {kind: inspect_file(db, record, kind) for kind in (*DRAWINGS, "datasheet")}
    return {"status": "found", "id": record["id"], "max_bytes": MAX_BYTES,
            "datasheet_url": record.get("datasheet_url"), "files": files}
