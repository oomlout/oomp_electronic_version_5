from mcp_server.catalog import catalog

URI = "oomp://components/{identifier}"
MIME = "application/json"


def working(identifier: str) -> dict:
    """Read a component by canonical OOMP ID or short code."""
    return catalog().component(identifier)
