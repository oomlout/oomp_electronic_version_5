"""Read one additive catalogue definition per folder. Only data fields are accepted."""
import math
import os
import re
import tempfile
from pathlib import Path

import yaml

from component_taxonomy import validate_ic_taxonomy
from oomp_populate_helper import build_oomp_id


ROOT = Path(__file__).resolve().parent
SOURCE = Path("config/zcode_part_details")
KICAD_STEP_URL = re.compile(
    r"https://gitlab\.com/kicad/libraries/kicad-packages3D/-/raw/"
    r"(?:\d+\.\d+\.\d+|[0-9a-f]{40})/([A-Za-z0-9_.+-]+\.3dshapes/[A-Za-z0-9_.+-]+\.step)"
)
TAXONOMY = {f"taxonomy_{level}" for level in range(1, 16)}
TEXT_FIELDS = {
    "name_readable_override", "part_number_manufacturer", "part_number_lcsc",
    "part_number_jlcpcb", "part_number_digikey", "part_number_mouser",
    "part_number_farnell", "part_number_sparkfun", "part_number_generic",
    "datasheet_url", "product_url", "datasheet_note", "procurement_notes", "diagram_evidence", "manufacturer",
}


def read_definition(path):
    with path.open(encoding="utf-8-sig") as stream:
        part = yaml.safe_load(stream)
    if not isinstance(part, dict):
        raise ValueError("working.yaml must be a mapping")
    allowed = TAXONOMY | TEXT_FIELDS | {"dimensions_mm", "electrical", "pins", "kicad", "kicad_step", "drawing_handoff", "package_marking"}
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
    electrical = part.get("electrical", {})
    if not isinstance(electrical, dict) or any(
        not isinstance(key, str) or not re.fullmatch(r"[a-z][a-z0-9_]*", key)
        or type(value) not in (str, bool, int, float)
        or (isinstance(value, float) and not math.isfinite(value))
        for key, value in electrical.items()
    ):
        raise ValueError("electrical must map property names to scalar ratings or flags")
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
    if part.get('diagram_evidence'):
        array = (part['taxonomy_2'] == 'resistor_array' and part.get('taxonomy_3') == '4_x_0603_convex'
                 and set(pins) == {f'pin_{n}' for n in range(1, 9)})
        mlcc = (part['taxonomy_2'] == 'capacitor' and part.get('taxonomy_3') == '1210'
                and selections.get('machine_solder') == 'Capacitor_SMD:C_1210_3225Metric'
                and selections.get('symbol') in {'Device:C', 'Device:C_Small'}
                and electrical.get('polarized') is False and set(pins) == {'pin_1', 'pin_2'}
                and all(pin.get('type') == 'passive' for pin in pins.values()))
        if (not (array or mlcc) or not selections.get('symbol') or not selections.get('machine_solder')
                or not all(k in dimensions for k in ('length', 'width', 'height'))):
            raise ValueError('diagram_evidence requires a supported package with verified pins, dimensions, symbol and footprint')
    if "kicad_step" in part:
        step = part["kicad_step"]
        if (not isinstance(step, dict) or set(step) != {"url", "sha256"}
                or not KICAD_STEP_URL.fullmatch(str(step["url"]))
                or not re.fullmatch(r"[0-9a-f]{64}", str(step["sha256"]))
                or not selections.get("machine_solder")):
            raise ValueError("kicad_step requires a versioned official STEP URL, SHA-256 and machine_solder footprint")
    if "package_marking" in part:
        marking = part["package_marking"]
        common = {"text", "evidence_note", "template_part_id"}
        valid_fields = (common | {"datasheet_page"}, common | {"photo_url"})
        unmarked_mlcc = (isinstance(marking, dict) and marking.get("text") == ""
                         and part["taxonomy_2"] == "capacitor" and part.get("taxonomy_3") == "1210")
        if (not isinstance(marking, dict) or set(marking) - {"underline", "underline_character"} not in valid_fields
                or not isinstance(marking["text"], str)
                or (not unmarked_mlcc and not re.fullmatch(r"[A-Za-z0-9 .+-]{1,20}", marking["text"]))
                or ("datasheet_page" in marking and (type(marking["datasheet_page"]) is not int or marking["datasheet_page"] < 1))
                or ("photo_url" in marking and (not isinstance(marking["photo_url"], str)
                    or not re.fullmatch(r"https://[^\s]+", marking["photo_url"])))
                or not isinstance(marking["evidence_note"], str) or not marking["evidence_note"].strip()
                or not isinstance(marking["template_part_id"], str)
                or not re.fullmatch(r"electronic_[a-z0-9_]+", marking["template_part_id"])):
            raise ValueError("package_marking needs text, evidence_note, template_part_id and either a positive datasheet_page or HTTPS photo_url")
        if unmarked_mlcc and ("underline" in marking or "underline_character" in marking):
            raise ValueError("An unmarked illustration cannot have underlined characters")
        if "underline" in marking and type(marking["underline"]) is not bool:
            raise ValueError("package_marking underline must be a boolean")
        if "underline_character" in marking:
            index = marking["underline_character"]
            if type(index) is not int or not 0 <= index < len(marking["text"]) or marking.get("underline"):
                raise ValueError("underline_character needs one valid zero-based index without a full underline")
        if not selections.get("machine_solder"):
            raise ValueError("package_marking requires a verified footprint")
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


def add_definition(text, root=None):
    """Publish a complete new definition where the next population run discovers it."""
    from working_oomp_populate import legacy_options

    root = ROOT if root is None else Path(root)
    part = yaml.safe_load(text)
    if not isinstance(part, dict):
        raise ValueError("working.yaml must be a mapping")
    part.setdefault("taxonomy_1", "electronic")
    part_id = build_oomp_id(part)
    if not re.fullmatch(r"[a-z0-9_]+", part_id):
        raise ValueError("invalid taxonomy for a canonical part ID")
    source = root / SOURCE
    source.mkdir(parents=True, exist_ok=True)
    folder = source / part_id
    if any(path.exists() for path in (root / "parts" / part_id, root / "parts_source" / part_id)):
        raise FileExistsError(f"Catalogue folder already exists for {part_id}")
    if folder.exists():
        if folder.is_symlink() or not folder.is_dir() or any(
            child.is_symlink() or not ((child.name == "research" and child.is_dir())
                                       or (child.name == "datsheet.pdf" and child.is_file()))
            for child in folder.iterdir()
        ):
            raise FileExistsError(f"Catalogue folder already exists for {part_id}")
    if any(build_oomp_id(option) == part_id for option in legacy_options()):
        raise ValueError(f"{part_id} is already defined in the catalogue population")
    # Stage one level below the scanner's */working.yaml glob. A concurrent
    # build sees either no definition or the entire validated folder.
    with tempfile.TemporaryDirectory(dir=source) as staging:
        pending = Path(staging) / part_id
        pending.mkdir()
        definition = pending / "working.yaml"
        definition.write_text(text, encoding="utf-8")
        if (folder / 'datsheet.pdf').is_file():
            (pending / 'datsheet.pdf').write_bytes((folder / 'datsheet.pdf').read_bytes())
        read_definition(definition)
        if folder.exists():
            # A research folder and verified datasheet may be prepared before the definition.
            # Linking publishes the validated file atomically and never overwrites.
            if folder.is_symlink() or any(
                child.is_symlink() or not ((child.name == "research" and child.is_dir())
                                           or (child.name == "datsheet.pdf" and child.is_file()))
                for child in folder.iterdir()
            ):
                raise FileExistsError(f"Catalogue folder already exists for {part_id}")
            os.link(definition, folder / "working.yaml")
        else:
            pending.rename(folder)
    return folder / "working.yaml"


if __name__ == "__main__":
    import argparse
    import sys

    parser = argparse.ArgumentParser(description="Add one new part from YAML on standard input.")
    parser.add_argument("command", choices=["add"])
    parser.parse_args()
    try:
        print(add_definition(sys.stdin.buffer.read().decode("utf-8-sig")))
    except (ValueError, OSError, yaml.YAMLError) as error:
        parser.exit(1, f"{error}\n")
