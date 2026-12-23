from mcp_server.catalog import Identifier, catalog


def working(identifier: Identifier) -> dict:
    """Resolve one exact OOMP ID, short code, three words, MPN or distributor code. Never guess."""
    return catalog().component(identifier)
