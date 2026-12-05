"""Publish the source PDF and existing KiCad models for one YAML-defined part."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from kicad_agents import kicad_sexpr as sx
from kicad_agents.display_render import locate_model
from kicad_agents.kicad_library_agent import Masters, build_part, retire_obsolete, write_changed, write_report
from zcode_part_details import SOURCE, read_definition


def collect_models(footprint_id, masters, data, report):
    footprint = masters.footprint_path(footprint_id)
    if footprint is None:
        report["issues"].append(f"Footprint unavailable: {footprint_id}")
        return
    nodes = sx.children(sx.parse(footprint.read_text(encoding="utf-8")), "model")
    if not nodes:
        report["issues"].append(f"No 3D model reference in {footprint_id}")
    for node in nodes:
        reference = str(node[1])
        entry = {
            "footprint": footprint_id,
            "reference": reference,
            "placement": [sx.dumps(item) for item in node[2:] if isinstance(item, list)],
        }
        report["models"].append(entry)
        match = re.fullmatch(r"\$\{KICAD(?:\d+_)?3DMODEL_DIR\}/(.+)", reference)
        relative = Path(match[1]) if match else None
        if (relative is None or relative.is_absolute() or relative.drive or ".." in relative.parts
                or relative.suffix.lower() not in {".step", ".stp", ".wrl"}):
            report["issues"].append(f"Unresolved library reference: {reference}")
            continue
        # Some KiCad releases ship the identical library model under its STEP
        # counterpart while the master footprint still references the WRL.
        paths = [relative]
        if relative.suffix.lower() == ".wrl":
            paths.append(relative.with_suffix(".step"))
        for candidate in paths:
            try:
                source = locate_model(candidate)
            except FileNotFoundError:
                continue
            payload = source.read_bytes()
            destination = Path("kicad_models") / candidate
            write_changed(data / destination, payload)
            entry.update(file=destination.as_posix(), sha256=hashlib.sha256(payload).hexdigest())
            break
        else:
            report["issues"].append(f"Model file unavailable: {reference}")


def publish(directory, root=ROOT):
    directory = Path(directory).resolve()
    root = Path(root).resolve()
    if directory.parent != root / "parts":
        raise ValueError("Expected a generated component folder under parts/")
    source = root / SOURCE / directory.name / "working.yaml"
    definition = read_definition(source)
    working = yaml.safe_load((directory / "working.yaml").read_bytes())
    if working.get("zcode_part_source") != definition["zcode_part_source"]:
        raise ValueError("The generated part does not belong to this YAML definition")
    data = directory / "data"
    manifest = data / "intake_assets.yaml"
    previous = yaml.safe_load(manifest.read_bytes()) if manifest.exists() else {}
    report = {
        "part_id": directory.name, "definition": definition["zcode_part_source"],
        "models": [], "issues": [], "license_url": "https://www.kicad.org/libraries/license/",
    }
    pdf = source.with_name("datsheet.pdf")
    if pdf.is_file():
        write_changed(data / "datasheet.pdf", pdf.read_bytes())
        report["datasheet"] = "datasheet.pdf"
    elif previous.get("datasheet") == "datasheet.pdf":
        (data / "datasheet.pdf").unlink(missing_ok=True)

    selections = definition["kicad"]
    footprints = list(dict.fromkeys(filter(None, (selections["machine_solder"], selections["hand_solder"]))))
    if not footprints:
        report["issues"].append("No verified KiCad footprint selected")
    masters = None
    if footprints or selections["symbol"]:
        try:
            masters = Masters()
        except FileNotFoundError as error:
            report["issues"].append(str(error))
    if masters is None:
        output = data / "kicad"
        prior = output / "manifest.json"
        if prior.is_file():
            old = json.loads(prior.read_text(encoding="utf-8"))
            retire_obsolete(output, [asset["file"] for asset in old["assets"]], [])
        write_report(output / "manifest", {
            "format_version": 1, "oomp_id": directory.name, "status": "needs_review",
            "assets": [], "issues": report["issues"].copy(),
        })
        write_changed(output / "README.md", "# KiCad assets\n\nSee the [availability report](manifest.yaml).\n")
    else:
        build_part(directory, masters=masters, candidates={})
        for footprint in footprints:
            collect_models(footprint, masters, data, report)
    active = {row["file"] for row in report["models"] if "file" in row}
    for old in previous.get("models", []):
        filename = old.get("file")
        if filename and filename not in active:
            stale = (data / filename).resolve()
            if stale.is_relative_to((data / "kicad_models").resolve()) and stale.is_file():
                stale.unlink()
    report["model_status"] = ("partial" if report["issues"] else "available") if active else "unavailable"
    write_changed(manifest, yaml.safe_dump(report, sort_keys=False, allow_unicode=True))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kwargs", required=True)
    publish(json.loads(parser.parse_args().kwargs)["directory"])
