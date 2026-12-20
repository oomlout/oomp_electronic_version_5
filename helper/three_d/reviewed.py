"""Evidence checks for the catalogue's procedural display geometry."""

from hashlib import sha256
import json
from pathlib import Path

from helper._framework.discovery import ROOT
from helper.catalogue import recipes


def _check(path, expected):
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Source changed since review: {path.relative_to(ROOT)}")
    return path


def checked_model(entry, part_id, historical_path):
    model = recipes().get(part_id, {}).get("model", {})
    if model.get("relative_path") != historical_path:
        raise ValueError(f"No reviewed recipe for {part_id} and {historical_path}")
    _check(ROOT / historical_path, model["sha256"])
    _check(Path(entry).with_name("geometry.py"), model["sha256"])
    return model


def parameters(entry, part_id):
    options = json.loads(Path(entry).with_name("parameters.json").read_bytes())
    if part_id not in options:
        raise ValueError(f"No reviewed geometry parameters for {part_id}")
    return options[part_id]


def checked_step(part_id, expected):
    source = (ROOT / "parts_source" / part_id / "model_3d.step").resolve()
    if not source.is_relative_to(ROOT / "parts_source"):
        raise ValueError("Expected local model")
    return _check(source, expected)


def verify(part_id, result):
    model = recipes()[part_id]["model"]
    bounds = result["bounds_mm"]
    expected = model["expected_bounds_mm"]
    if len(bounds) != 3 or any(
        not abs(actual - target) <= model["dimension_tolerance_mm"]
        for actual, target in zip(bounds, expected, strict=True)
    ):
        raise ValueError(f"{part_id}: expected {expected}, measured {bounds}")
    for role in model["required_roles"]:
        if result["triangles"].get(role, 0) <= 0:
            raise ValueError(f"{part_id}: missing {role}")
