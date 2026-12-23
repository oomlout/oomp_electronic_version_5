from mcp_server.catalog import Limit, Offset, Query, catalog


def working(query: Query = "", limit: Limit = 10, offset: Offset = 0) -> dict:
    """Find declared KiCad symbol references by Library:Item substring in OOMP. Check assets separately."""
    return catalog().search_cad(query, ("symbol",), offset, limit)
