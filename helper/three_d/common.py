"""Inspect models in the configured CAD environment. Never publish a mesh."""

import json
import subprocess
import sys
from importlib.util import find_spec

from helper._framework.discovery import ROOT, registry


def inspect(key, part_id):
    if find_spec("cadquery") is not None:
        return measure(key, part_id)
    from kicad_agents.intake_render import cad_python

    process = subprocess.run(
        [cad_python(), "-B", "-m", "helper.three_d.common", key, part_id],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=180,
        encoding="utf-8",
        errors="replace",
    )
    if process.returncode:
        raise RuntimeError(process.stderr or process.stdout)
    return json.loads(process.stdout.strip().splitlines()[-1])


def measure(key, part_id):
    helper = registry().require(key)
    if not helper.key.startswith("three_d/"):
        raise ValueError("Expected a geometry helper")
    groups, lower, upper = helper.module().geometry(part_id)[:3]
    return {
        "bounds_mm": (upper - lower).round(4).tolist(),
        "triangles": {k: len(g["triangles"]) for k, g in groups.items()},
    }


if __name__ == "__main__":
    print(json.dumps(measure(*sys.argv[1:])))
