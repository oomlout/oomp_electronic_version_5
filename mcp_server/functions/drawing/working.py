from mcp.server.mcpserver.exceptions import ResourceError

from mcp_server.evidence import DRAWINGS, resource

URI = "oomp://drawings/{identifier}/{kind}"
MIME = "image/png"


def working(identifier: str, kind: str) -> bytes:
    """Read a local dimensions, assembly, symbol or footprint PNG listed by list_evidence."""
    if kind not in DRAWINGS:
        raise ResourceError("Unknown drawing")
    return resource(identifier, kind)
