from mcp_server.catalog import catalog

URI = "oomp://catalog/summary"
MIME = "application/json"


def working() -> dict:
    """Read catalogue counts and revision. Subscribe for changes after a refresh."""
    db = catalog()
    return {"components": len(db.records), "invalid": len(db.errors), "revision": db.revision}
