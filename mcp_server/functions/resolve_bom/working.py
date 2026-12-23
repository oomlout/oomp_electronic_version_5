from mcp_server.bom import Lines, resolve


def working(lines: Lines) -> dict:
    """Resolve up to 100 BOM lines by identifier (MPN, LCSC or OOMP). Preserve reference and quantity."""
    return resolve(lines)
