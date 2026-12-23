"""Only these fixed files from canonical part folders can be served."""

from mcp.server.mcpserver.exceptions import ResourceError

from .catalog import catalog

DRAWINGS = {
    "dimensions": "working_svg_dimensioned.png",
    "assembly": "working_svg_assembly_pins.png",
    "symbol": "kicad/kicad_symbol_unit_1.png",
    "footprint": "kicad/kicad_footprint_machine_solder.png",
}
MAX_BYTES = 4 * 1024 * 1024


def inspect_file(db, record, kind, read=False):
    pdf = kind == "datasheet"
    filename = "datasheet.pdf" if pdf else DRAWINGS[kind]
    magic = b"%PDF-" if pdf else b"\x89PNG\r\n\x1a\n"
    owners = [record["id"]]
    shared = record.get("oomp_datasheet_common_with")
    if pdf and isinstance(shared, str) and shared in db.records and shared not in owners:
        owners.append(shared)
    for owner in owners:
        path = db.root / owner / "data" / filename
        try:
            if path.resolve() != path or not path.is_file():
                continue
            size = path.stat().st_size
            if size > MAX_BYTES:
                return {"status": "too_large", "bytes": size}
            with path.open("rb") as stream:
                data = stream.read(MAX_BYTES + 1 if read else len(magic))
            if not data.startswith(magic) or len(data) > MAX_BYTES:
                return {"status": "invalid"}
            if read:
                return data
            uri = f"oomp://datasheets/{record['id']}" if pdf else f"oomp://drawings/{record['id']}/{kind}"
            return {"status": "available", "uri": uri, "owner": owner, "bytes": size}
        except (RuntimeError, OSError):
            return {"status": "unreadable"}
    return {"status": "missing"}


def resource(identifier, kind):
    db = catalog()
    record, error = db.resolve(identifier)
    if error:
        raise ResourceError(error["status"])
    result = inspect_file(db, record, kind, read=True)
    if isinstance(result, dict):
        raise ResourceError(result["status"])
    return result
