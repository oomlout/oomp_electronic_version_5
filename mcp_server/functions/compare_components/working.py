from typing import Annotated

from pydantic import Field

from mcp_server.catalog import Identifier, catalog, summary
from mcp_server.engineering import UNITS


def working(identifiers: Annotated[list[Identifier], Field(min_length=2, max_length=8)]) -> dict:
    """Compare 2–8 identifiers in input order. Rows align with columns. Null means unknown."""
    db = catalog()
    columns = []
    fields = [*UNITS, "package", "dimensions_mm", "kicad", "datasheet_url"]
    rows = {key: [] for key in fields}
    for identifier in identifiers:
        record, error = db.resolve(identifier)
        columns.append({"identifier": identifier, **(error or {"status": "found", **summary(record)})})
        details = {**record, **record["parameters"], "kicad": db.references(record)} if record else {}
        for key in fields:
            rows[key].append(details.get(key))
    return {"units": UNITS, "columns": columns, "rows": rows}
