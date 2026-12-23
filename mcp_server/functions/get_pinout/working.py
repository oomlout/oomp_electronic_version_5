from mcp_server.catalog import Identifier, Query, catalog


def working(identifier: Identifier, pin: Query = "") -> dict:
    """Read recorded pins in numeric order, optionally filtering by exact pin number as a string."""
    record, error = catalog().resolve(identifier)
    if error:
        return error
    pins = record.get("pins", {})
    if isinstance(pins, dict):
        entries = pins.items()
    elif isinstance(pins, list):
        entries = enumerate(pins, 1)
    else:
        entries = []
    rows = []
    for key, data in entries:
        row = dict(data) if isinstance(data, dict) else {"name": data}
        number = str(row.get("number", str(key).removeprefix("pin_")))
        if not pin or pin.casefold() == number.casefold():
            rows.append({**row, "number": number})
    rows.sort(key=lambda row: (0, int(row["number"])) if row["number"].isdecimal()
              else (1, row["number"]))
    return {"status": "found", "id": record["id"], "pins": rows,
            "has_pin_data": bool(pins)}
