"""Preview a reframed render of the existing SHR-04V-S reference model.

This writes only to the explicitly supplied scratch PNG; it does not publish or
modify the original model, render, or provenance record.
"""
import argparse
import hashlib
import json
from pathlib import Path

import cadquery as cq
import mitsuba as mi

from kicad_agents.crimp_3d import verify_solid
from kicad_agents.crimp_studio import render_studio
from working_oomp_populate_connector_jst_cable_data import PARTS

PART = "electronic_connector_jst_sh_1_mm_pitch_housing_4_pin_white_without_protrusions_jst_shr_04v_s"


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--samples", type=int, default=24)
    parser.add_argument("--resolution", type=int, default=600)
    args = parser.parse_args()
    manifest = args.output.with_suffix(".json")
    if args.output.exists() or manifest.exists():
        raise FileExistsError("Existing output preserved")
    rows = [row for row in PARTS if row["id"] == PART and row["mpn"] == "SHR-04V-S"]
    if len(rows) != 1:
        raise ValueError("Expected exactly one matching source row")
    path = Path("parts") / PART / "data/model_3d.step"
    provenance = path.with_name("model_3d_source.yaml")
    studio = Path("kicad_agents/crimp_studio.py")
    frozen = {"model_sha256": digest(path), "source_record_sha256": digest(provenance),
              "studio_sha256": digest(studio), "adapter_sha256": digest(__file__)}
    shape = cq.importers.importStep(str(path)).val()
    verify_solid(shape, rows[0])
    original = mi.load_dict
    seen = []

    def wider_frame(scene, *a, **kw):
        if not isinstance(scene, dict) or scene.get("type") != "scene":
            raise ValueError("Unexpected studio scene")
        camera = scene.get("camera", {})
        if camera.get("type") != "perspective" or camera.get("fov") != 26:
            raise ValueError("Unexpected studio camera")
        camera["fov"] = 33
        seen.append(True)
        return original(scene, *a, **kw)

    mi.load_dict = wider_frame
    try:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        render_studio(shape, rows[0], args.output, samples=args.samples, resolution=args.resolution)
    finally:
        mi.load_dict = original
    if len(seen) != 1 or not args.output.is_file():
        raise RuntimeError("Preview did not render with the reviewed camera override")
    if frozen != {"model_sha256": digest(path), "source_record_sha256": digest(provenance),
                  "studio_sha256": digest(studio), "adapter_sha256": digest(__file__)}:
        raise RuntimeError("Model, provenance, studio or adapter changed while rendering")
    record = {"part_id": PART, "model": str(path), **frozen,
              "camera_fov_degrees": 33, "samples": args.samples,
              "resolution": args.resolution, "render_sha256": digest(args.output),
              "note": "Reframed existing drawing-based reference model; geometry unchanged."}
    manifest.write_text(json.dumps(record, indent=2) + "\n", encoding="utf8")
    print(f"Reframed preview: {args.output}", flush=True)


if __name__ == "__main__":
    main()
