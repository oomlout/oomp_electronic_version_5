import csv
import io

from mcp_server.bom import Lines, resolve


def safe_cell(value):
    # Avoid treating input or supplier text as a spreadsheet formula.
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + value
    return value


def working(lines: Lines) -> dict:
    """Return spreadsheet-safe CSV for all BOM lines in order, including unresolved and ambiguous rows."""
    result = resolve(lines)
    output = io.StringIO(newline="")
    writer = csv.writer(output)
    fields = ("line", "reference", "quantity", "identifier", "status", "id", "name",
              "part_number_manufacturer", "part_number_lcsc", "total", "candidates")
    writer.writerow(fields)
    for row in result["lines"]:
        row["candidates"] = " | ".join(row.get("candidates", []))
        writer.writerow([safe_cell(row.get(field, "")) for field in fields])
    return {"counts": result["counts"], "csv": output.getvalue()}
