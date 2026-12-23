from mcp_server.catalog import Limit, Offset, Query, catalog
from typing import Literal


def working(query: Query = "", variant: Literal["all", "machine_solder", "hand_solder"] = "all",
            limit: Limit = 10, offset: Offset = 0) -> dict:
    """Find OOMP footprint references by KiCad Library:Item substring and solder variant."""
    kinds = ("machine_solder", "hand_solder") if variant == "all" else (variant,)
    return catalog().search_cad(query, kinds, offset, limit)
