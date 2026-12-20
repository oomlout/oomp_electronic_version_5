"""Current-data electronic drawer labels: SVG only, two physical sizes."""

from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
import yaml

from helper.label.layout import (
    CONTEXT,
    FORMATS,
    TEMPLATES,
    bip39,
    clean,
    content,
    fit,
    font,
    identifier,
    layout,
    package_token,
    quantity,
    render,
    template,
    token,
    width,
    words,
    wrap_width,
)

# Roboclick can stage this entry point separately from the helper library.
ROOT = Path(__file__).resolve().parent
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
DUMPER = getattr(yaml, "CSafeDumper", yaml.SafeDumper)


def load(path):
    return yaml.load(Path(path).read_text(encoding="utf-8"), Loader=LOADER) or {}


def merge(base, update):
    result = dict(base)
    for k, v in update.items():
        result[k] = (
            merge(result.get(k, {}), v)
            if isinstance(v, dict) and isinstance(result.get(k, {}), dict)
            else v
        )
    return result


def is_component(part):
    return part.get("taxonomy_1") == "electronic"


def is_manifest(block):
    return any(
        str(a.get("file_python", ""))
        .replace("\\", "/")
        .endswith("web_manifest_action.py")
        for a in block.get("actions", [])
    )


def add_actions(part, count=0, root=ROOT):
    if not is_component(part):
        return count
    # Keep the manifest last, including when this is called on existing metadata.
    manifests = {
        k: part.pop(k)
        for k in list(part)
        if k.startswith("oomlout_ai_roboclick_")
        and isinstance(part[k], dict)
        and is_manifest(part[k])
    }
    for k in list(part):
        if k.startswith("oomlout_ai_roboclick_") and any(
            a.get("file_output") == CONTEXT for a in part[k].get("actions", [])
        ):
            del part[k]
    indices = [
        int(k.rsplit("_", 1)[1])
        for k in part
        if re.fullmatch(r"oomlout_ai_roboclick_\d+", k)
    ]
    index = max([count] + indices) + 1
    actions = [
        {
            "command": "run_python",
            "description": "Read current component details and prepare drawer labels; remove stale label PDFs",
            "file_python": str(Path(root).resolve() / "working_drawer_labels.py"),
            "file_output": CONTEXT,
            "timeout": "120",
        }
    ]
    for size in FORMATS:
        actions.append(
            {
                "command": "text_jinja_template",
                "description": f"Drawer label {size}",
                "file_template": str(
                    Path(root).resolve() / TEMPLATES / f"{size}.svg.j2"
                ),
                "file_output": f"label_drawer_{size}.svg",
                "dict_data_yaml_files": {"label_drawer": CONTEXT},
                "convert_to_pdf": False,
                "convert_to_png": False,
            }
        )
    part[f"oomlout_ai_roboclick_{index}"] = {
        "file_test": "",
        "always_run_on_regeneration": True,
        "actions": actions,
    }
    for block in manifests.values():
        index += 1
        part[f"oomlout_ai_roboclick_{index}"] = block
    return index


def current_part(directory, root=ROOT):
    directory = Path(directory).resolve()
    root = Path(root).resolve()
    if not directory.is_relative_to(root / "parts"):
        raise ValueError("Part directory must be inside this repository parts folder")
    part = (
        load(directory / "working.yaml")
        if (directory / "working.yaml").exists()
        else {}
    )
    source = root / "parts_source" / directory.name / "working.yaml"
    if source.exists():
        part = merge(part, load(source))
    manual = directory / "working_manual.yaml"
    if manual.exists():
        part = merge(part, load(manual))
    return part


def clean_renders(directory):
    removed = 0
    directory = Path(directory).resolve()
    for folder in (directory, directory / "data"):
        for size in FORMATS:
            for ext in ("pdf", "png"):
                path = folder / f"label_drawer_{size}.{ext}"
                if (
                    path.is_file()
                    and not path.is_symlink()
                    and path.resolve().is_relative_to(directory)
                ):
                    path.unlink()
                    removed += 1
    return removed


def prepare(directory, root=ROOT):
    directory = Path(directory).resolve()
    part = current_part(directory, root)
    if not is_component(part):
        raise ValueError("Drawer labels require an electronic component")
    context = layout(part)
    path = directory / CONTEXT
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        yaml.dump(context, Dumper=DUMPER, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    clean_renders(directory)
    return context


def regenerate(root=ROOT, filter_text=""):
    root = Path(root).resolve()
    count = 0
    names = sorted(
        {p.parent.name for p in (root / "parts_source").glob("*/working.yaml")}
        | {p.parent.name for p in (root / "parts").glob("*/working.yaml")}
    )
    for name in names:
        if filter_text and filter_text not in name:
            continue
        source = root / "parts_source" / name / "working.yaml"
        if source.exists() and not is_component(load(source)):
            continue
        directory = root / "parts" / name
        part = current_part(directory, root)
        if not is_component(part):
            continue
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / "working.yaml"
        metadata = load(path) if path.exists() else dict(part)
        add_actions(metadata, root=root)
        path.write_text(
            yaml.dump(metadata, Dumper=DUMPER, sort_keys=False, allow_unicode=True),
            encoding="utf-8",
        )
        context = layout(part)
        data = directory / CONTEXT
        data.parent.mkdir(parents=True, exist_ok=True)
        data.write_text(
            yaml.dump(context, Dumper=DUMPER, sort_keys=False, allow_unicode=True),
            encoding="utf-8",
        )
        for size in FORMATS:
            (directory / f"label_drawer_{size}.svg").write_text(
                render(context, size, root), encoding="utf-8"
            )
        clean_renders(directory)
        count += 1
        if count % 250 == 0:
            print(f"Regenerated {count} components...", flush=True)
    if not count:
        raise ValueError("No matching electronic components")
    print(
        f"Generated {count*2} SVG drawer labels for {count} components. PDF generation disabled.",
        flush=True,
    )
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kwargs", help="Roboclick action arguments")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--filter", default="")
    args = parser.parse_args()
    if args.kwargs:
        prepare(json.loads(args.kwargs)["directory"], args.root)
    else:
        regenerate(args.root, args.filter)
