"""Read one additive catalogue definition per folder. Only data fields are accepted."""
import math
import re
from pathlib import Path

import yaml

from component_taxonomy import validate_ic_taxonomy
from oomp_populate_helper import build_oomp_id


ROOT = Path(__file__).resolve().parent
SOURCE = Path("config/zcode_part_details")
TAXONOMY = {f"taxonomy_{level}" for level in range(1, 16)}
TEXT_FIELDS = {
    "name_readable_override", "part_number_manufacturer", "part_number_lcsc",
    "part_number_jlcpcb", "part_number_digikey", "part_number_mouser",
    "part_number_farnell", "part_number_sparkfun", "part_number_generic",
    "datasheet_url", "product_url", "datasheet_note", "procurement_notes",
}


def read_definition(path):
    with path.open(encoding="utf-8-sig") as stream:
        part = yaml.safe_load(stream)
    if not isinstance(part, dict):
        raise ValueError("working.yaml must be a mapping")
    allowed = TAXONOMY | TEXT_FIELDS | {"dimensions_mm", "pins", "kicad", "drawing_handoff"}
    for field, value in part.items():
        if field not in allowed:
            raise ValueError(f"unsupported part field {field!r}")
        if field in TAXONOMY and not (isinstance(value, str) and re.fullmatch(r"[a-z0-9_]+", value)):
            raise ValueError(f"{field} needs a quoted, lowercase taxonomy token")
        if field in TEXT_FIELDS and not isinstance(value, str):
            raise ValueError(f"{field} must be text")
    part.setdefault("taxonomy_1", "electronic")
    if part["taxonomy_1"] != "electronic" or not part.get("taxonomy_2"):
        raise ValueError("supply an electronics family in taxonomy_2")
    validate_ic_taxonomy(part)
    if build_oomp_id(part) != path.parent.name:
        raise ValueError("folder must match the canonical ID derived from taxonomy")
    dimensions = part.get("dimensions_mm", {})
    if not isinstance(dimensions, dict) or any(
        not isinstance(key, str) or type(value) not in (int, float) or not math.isfinite(value) or value <= 0
        for key, value in dimensions.items()
    ):
        raise ValueError("dimensions_mm must map measurement names to positive millimetres")
    handoff = part.get("drawing_handoff")
    if not isinstance(handoff, dict) or not handoff or not all(
        isinstance(k, str) and isinstance(v, str) and v.strip() for k, v in handoff.items()
    ):
        raise ValueError("drawing_handoff must contain named, non-empty evidence notes")
    pins = part.get("pins", {})
    if not isinstance(pins, dict):
        raise ValueError("pins must be a mapping")
    for key, pin in pins.items():
        if not isinstance(pin, dict) or not pin.get("name") or not str(pin.get("number", "")) or key != f"pin_{pin['number']}":
            raise ValueError(f"invalid numbered pin {key!r}")
    selections = part.get("kicad", {})
    if not isinstance(selections, dict) or any(
        k not in {"symbol", "machine_solder", "hand_solder"}
        or not isinstance(v, str) or (v and not re.fullmatch(r"[^:/\\]+:[^:/\\]+", v))
        for k, v in selections.items()
    ):
        raise ValueError("use KiCad library IDs for symbol, machine_solder or hand_solder")
    # Only explicitly verified masters may be selected for a YAML part.
    part["kicad"] = dict.fromkeys(("symbol", "machine_solder", "hand_solder"), "")
    part["kicad"].update(selections, allow_project_fallback=False)
    pdf = path.with_name("datsheet.pdf")
    if pdf.is_file():
        with pdf.open("rb") as stream:
            if stream.read(5) != b"%PDF-":
                raise ValueError("datsheet.pdf is not a PDF")
    part["zcode_part_source"] = (SOURCE / path.parent.name / path.name).as_posix()
    return part


def load_definitions(legacy_options, exact_id=None, root=None):
    root = ROOT if root is None else Path(root)
    source = root / SOURCE
    if exact_id is not None:
        if not re.fullmatch(r"[a-z0-9_]+", exact_id):
            raise ValueError("invalid exact part ID")
        path = source / exact_id / "working.yaml"
        paths = [path] if path.is_file() else []
    else:
        paths = sorted(source.glob("*/working.yaml"))
    if not paths:
        return []
    legacy_ids = {build_oomp_id(dict(option)) for option in legacy_options}
    definitions = []
    for path in paths:
        try:
            part = read_definition(path)
            part_id = path.parent.name
            if part_id in legacy_ids:
                raise ValueError("already defined in the catalogue population")
            for tree in ("parts", "parts_source"):
                directory = root / tree / part_id
                if directory.exists():
                    output = directory / "working.yaml"
                    existing = yaml.safe_load(output.read_bytes()) if output.is_file() else None
                    if not isinstance(existing, dict) or existing.get("zcode_part_source") != part["zcode_part_source"]:
                        raise ValueError(f"existing {tree}/{part_id} belongs to another source")
            definitions.append(part)
        except (ValueError, yaml.YAMLError) as error:
            raise ValueError(f"{path}: {error}") from error
    return definitions
