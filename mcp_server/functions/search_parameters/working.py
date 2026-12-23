from decimal import Decimal

from mcp.server.mcpserver.exceptions import ToolError

from mcp_server.catalog import Limit, Offset, Query, catalog, normalize, page, summary
from mcp_server.engineering import UNITS, bounds, package_key


def working(category: Query = "", package: Query = "", resistance: Query = "",
            capacitance: Query = "", voltage: Query = "", tolerance: Query = "",
            limit: Limit = 10, offset: Offset = 0) -> dict:
    """Filter by exact package and inclusive ranges, e.g. 4k7..10k, 100nF, 16V.. or ..5%. Unknown values never match."""
    filters = {"resistance": resistance, "capacitance": capacitance,
               "voltage": voltage, "tolerance": tolerance}
    try:
        ranges = {k: bounds(v, k) for k, v in filters.items() if v}
    except ValueError as exc:
        raise ToolError(str(exc)) from exc
    matches = []
    for record in catalog().records.values():
        if category and normalize(category) != normalize(record.get("category", "")):
            continue
        values = record["parameters"]
        if package and (not values.get("package") or package_key(package) != package_key(values["package"])):
            continue
        if all(values.get(k) is not None and lo <= Decimal(str(values[k])) <= hi
               for k, (lo, hi) in ranges.items()):
            matches.append({**summary(record), "parameters": values})
    return {"units": UNITS, **page(matches, offset, limit)}
