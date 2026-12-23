from mcp_server.cad import assets
from mcp_server.catalog import Identifier, catalog


def working(identifier: Identifier) -> dict:
    """Check KiCad references against the current local manifest. Inspect issues before using assets."""
    return assets(catalog(), identifier)
