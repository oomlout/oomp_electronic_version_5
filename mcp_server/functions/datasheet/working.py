from mcp_server.evidence import resource

URI = "oomp://datasheets/{identifier}"
MIME = "application/pdf"


def working(identifier: str) -> bytes:
    """Read the local PDF from this part or its recorded shared datasheet owner."""
    return resource(identifier, "datasheet")
