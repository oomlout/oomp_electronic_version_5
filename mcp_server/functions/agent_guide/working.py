from mcp_server.catalog import HERE

URI = "oomp://docs/agent"
MIME = "text/markdown"


def working() -> str:
    """Read concise instructions for OOMP component and KiCad lookups."""
    return (HERE / "AI.md").read_text(encoding="utf-8")
