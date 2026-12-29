from mcp_server.cad import manifest_assets, public_assets
from mcp_server.catalog import Identifier, catalog


def working(identifier: Identifier) -> dict:
    """Return OOMP footprint references, the symbol and local exports. Inspect issues before use."""
    db = catalog()
    return public_assets(db, manifest_assets(db, identifier))
