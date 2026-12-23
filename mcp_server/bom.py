"""Input schema and resolution shared by JSON and CSV BOM tools."""

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from .catalog import Identifier, Query, catalog, summary


class Line(BaseModel):
    model_config = ConfigDict(extra="forbid")
    identifier: Identifier
    reference: Query = ""
    quantity: int = Field(default=1, ge=1, le=1_000_000, strict=True)


Lines = Annotated[list[Line], Field(min_length=1, max_length=100)]


def resolve(lines):
    db = catalog()
    rows = []
    groups = {"found": [], "ambiguous": [], "not_found": []}
    for index, line in enumerate(lines, 1):
        record, error = db.resolve(line.identifier)
        outcome = error or {"status": "found", **summary(record)}
        rows.append({"line": index, **line.model_dump(), **outcome})
        groups[outcome["status"]].append(index)
    return {"lines": rows, "line_numbers": groups,
            "counts": {key: len(group) for key, group in groups.items()}}
