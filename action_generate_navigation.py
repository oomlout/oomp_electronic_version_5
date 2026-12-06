"""Generate the taxonomy navigation tree in one dedicated pass."""

import argparse
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

import working_oomp_metadata

try:
    # libyaml's C loader parses the ~3000 working.yaml files several times
    # faster than the pure-python loader; fall back when unavailable.
    from yaml import CSafeLoader as _FastSafeLoader
except ImportError:  # pragma: no cover
    from yaml import SafeLoader as _FastSafeLoader

REPOSITORY_ROOT = Path(__file__).resolve().parent
NAVIGATION_ROOT = REPOSITORY_ROOT / "navigation"
TEMPLATE_DIR = REPOSITORY_ROOT / "source_file" / "template_jinja" / "navigation"


def _collect_part_rows(parts_directory: Path, filter_text: str = ""):
    parts = []
    last_group = None
    for part_directory in sorted(parts_directory.iterdir(), key=lambda path: path.name.lower()):
        if not part_directory.is_dir():
            continue
        if filter_text and filter_text not in part_directory.name:
            continue
        working_file = part_directory / "working.yaml"
        if not working_file.is_file():
            continue
        working = yaml.load(working_file.read_text(encoding="utf-8"), Loader=_FastSafeLoader) or {}
        if not isinstance(working, dict):
            continue
        if str(working.get("taxonomy_1", "")) == "navigation":
            continue
        taxonomy = []
        for index in range(1, 16):
            value = str(working.get(f"taxonomy_{index}", "")).strip()
            if value:
                taxonomy.append(value)
        if taxonomy == []:
            continue
        group = str(working.get("category_name") or working.get("category") or taxonomy[0])
        if group != last_group:
            print(f"Reading parts: {group}", flush=True)
            last_group = group
        parts.append(working)
    return parts


def _render_navigation_page(navigation_data):
    template = Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        trim_blocks=True,
        lstrip_blocks=True,
    ).get_template("canonical.md.j2")
    return template.render(p={"navigation": navigation_data})


def generate(filter_text=""):
    parts_directory = REPOSITORY_ROOT / "parts"
    if not parts_directory.exists():
        raise FileNotFoundError(f"Missing parts directory: {parts_directory}")

    # Shared ancestors must describe every sibling, even in a targeted build.
    print("Collecting component details for navigation...", flush=True)
    source_parts = _collect_part_rows(parts_directory)
    print(f"Collected {len(source_parts)} parts; preparing navigation pages...", flush=True)
    selected_categories = None
    if filter_text:
        filters = (filter_text,) if isinstance(filter_text, str) else tuple(filter_text)
        selected_parts = [
            part for part in source_parts
            if any(fragment in str(part.get('id') or part.get('name') or '') for fragment in filters)
        ]
        if not selected_parts:
            raise ValueError('No generated component matches navigation filters: ' + ', '.join(filters))
        selected_categories = set()
        for part in selected_parts:
            values = working_oomp_metadata.taxonomy_values(part)
            selected_categories.update(tuple(values[:length]) for length in range(len(values)))
    navigation_parts = working_oomp_metadata.add_navigation_parts(list(source_parts))

    # Only a full (unfiltered) build may sweep existing pages: a filtered run
    # regenerates just its own pages and must leave other categories intact.
    if NAVIGATION_ROOT.exists() and not filter_text:
        print("Replacing existing generated navigation pages...", flush=True)
        for path in sorted(NAVIGATION_ROOT.rglob("README.md"), key=lambda item: len(item.relative_to(NAVIGATION_ROOT).parts), reverse=True):
            path.unlink()
        for path in sorted(NAVIGATION_ROOT.rglob("*"), key=lambda item: (len(item.relative_to(NAVIGATION_ROOT).parts), str(item)), reverse=True):
            if path.is_dir() and not any(path.iterdir()):
                path.rmdir()
    NAVIGATION_ROOT.mkdir(parents=True, exist_ok=True)

    for part in navigation_parts:
        category_path = part.get("navigation", {}).get("category_path", [])
        if selected_categories is not None and tuple(category_path) not in selected_categories:
            continue
        if 0 < len(category_path) <= 2:
            print(f"Writing navigation: {' / '.join(map(str, category_path))}", flush=True)
        # Strip only the leading output-root component.  A taxonomy value may
        # itself be named ``navigation``; a global replacement would silently
        # collapse that real category out of the generated path.
        relative_path = Path(
            working_oomp_metadata._navigation_file_path(category_path).removeprefix("navigation/")
        )
        page_path = NAVIGATION_ROOT / relative_path
        page_path.parent.mkdir(parents=True, exist_ok=True)
        page_path.write_text(_render_navigation_page(part["navigation"]), encoding="utf-8")

    print("Navigation generation complete.", flush=True)
    return NAVIGATION_ROOT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", action="append", help="Part filter to limit the navigation build, repeatable")
    arguments = parser.parse_args()
    generate(filter_text=arguments.filter)


if __name__ == "__main__":
    main()
