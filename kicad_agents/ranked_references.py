"""Board-derived catalogue references. These never supply an order or a footprint."""
import json
import re

import yaml


STATUS = "catalogue reference"
SAM = "electronic_sensor_gnss_module_u_blox_sam_m8q"
MODEL = "kicad_agents/ranked_reference_models.py"


def mappings(folder):
    path = folder / "board_parts.json"
    return json.loads(path.read_bytes()) if path.exists() else {}


def check_assignment(component, mapping):
    expected = {ref for refs in component["where_used"].values() for ref in refs}
    assigned = [ref for refs in mapping.values() for ref in refs]
    if (not mapping or set(assigned) != expected or len(assigned) != len(expected)
            or any(not refs or not re.fullmatch(r"electronic_[a-z0-9_]+", key)
                   for key, refs in mapping.items())):
        raise ValueError(f"Check board reference coverage at {component['rank']}")


def reference_fields(root, component, mapping):
    from zcode_part_details import read_definition

    check_assignment(component, mapping)
    paths, symbols, holds = [], [], []
    for key, refs in mapping.items():
        folder = "parts_source" if key == SAM else "config/zcode_part_details"
        path = root / folder / key / "working.yaml"
        part = yaml.safe_load(path.read_bytes()) if key == SAM else read_definition(path)
        cad = part["kicad"]
        if (cad["machine_solder"] or cad["hand_solder"] or cad["allow_project_fallback"]
                or not part["dimensions_mm"] or (key != SAM and part.get("part_number_manufacturer"))):
            raise ValueError(f"Review board reference before promotion of {key}")
        paths.append(path.relative_to(root).as_posix())
        symbols.append(cad["symbol"])
        holds.append("Hold assembly. Check revised courtyard, stencil and antenna layout against the board."
                     if key == SAM else part["drawing_handoff"]["assembly"])
    return dict(status=STATUS, catalogue_id=" | ".join(mapping), definition=" | ".join(paths),
                symbol=" | ".join(symbols), policy="reference only", model=MODEL,
                marking_notes="No production text asserted.", assembly=" | ".join(dict.fromkeys(holds)))
