"""Prepare browser-only component research and safely import browser downloads.

This module intentionally has no HTTP client.  It writes explicit research
tasks for a human or an AI agent controlling the available browser.  A browser
download can then be validated and imported into ``parts_source``.
"""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import re
import shutil
import tempfile
import time
from pathlib import Path
from urllib.parse import quote_plus, urlsplit

import yaml

from kicad_agents.run_error_report import log_run_error


def _component_value(component):
    pcb = component.get("pcb") or {}
    schematic = component.get("schematic") or {}
    units = schematic.get("units") or []
    value = str(pcb.get("value") or "").strip()
    if value == "" and len(units) > 0:
        value = str(units[0].get("value") or "").strip()
    return value


def _should_research(component):
    pcb = component.get("pcb") or {}
    reference = str(component.get("reference") or "").upper()
    value = _component_value(component)
    if pcb == {} or pcb.get("exclude_from_bom", False):
        return False
    if value.upper() == "DNF":
        return False
    if (
        reference.startswith("FID")
        or reference.startswith("H")
        or reference.startswith("LOGO")
        or reference.startswith("SJ")
        or pcb.get("is_mounting_hole", False)
    ):
        return False
    status = str((component.get("oomp") or {}).get("status") or "")
    return status in ["unmatched", "ambiguous"]


def _research_query(component):
    pcb = component.get("pcb") or {}
    match = component.get("oomp") or {}
    inferred = match.get("inferred") or {}
    query_sections = [
        _component_value(component),
        str(inferred.get("mpn") or ""),
        str(pcb.get("library_id") or ""),
    ]
    unique_sections = []
    for query_section in query_sections:
        query_section = query_section.strip()
        if query_section != "" and query_section not in unique_sections:
            unique_sections.append(query_section)
    return " ".join(unique_sections)


def build_browser_research_queue(project_data):
    tasks = []
    grouped = {}
    for component in project_data.get("components", []):
        if not _should_research(component):
            continue
        pcb = component.get("pcb") or {}
        value = _component_value(component)
        footprint = str(pcb.get("library_id") or "")
        group_key = (value, footprint)
        if group_key not in grouped:
            grouped[group_key] = []
        grouped[group_key].append(component)

    grouped_keys = list(grouped.keys())
    grouped_keys.sort(key=lambda key: (key[0].lower(), key[1].lower()))
    for task_number in range(len(grouped_keys)):
        group_key = grouped_keys[task_number]
        components = grouped[group_key]
        first_component = components[0]
        match = first_component.get("oomp") or {}
        query = _research_query(first_component)
        references = [str(component.get("reference") or "") for component in components]
        references.sort()
        tasks.append(
            {
                "task_id": f"component_research_{task_number + 1}",
                "status": "needs_browser_research",
                "priority": "high",
                "references": references,
                "value": group_key[0],
                "footprint": group_key[1],
                "query": query,
                "browser_urls": {
                    "lcsc_search": f"https://www.lcsc.com/search?q={quote_plus(query)}",
                    "datasheet_search": f"https://www.google.com/search?q={quote_plus(query + ' datasheet pdf')}",
                },
                "current_match_status": str(match.get("status") or ""),
                "proposed_oomp_id": str(match.get("proposed_oomp_id") or ""),
                "candidate_oomp_ids": [
                    str(candidate.get("oomp_id") or "")
                    for candidate in match.get("candidates", [])
                    if str(candidate.get("oomp_id") or "") != ""
                ],
                "required_result": {
                    "manufacturer": "",
                    "manufacturer_part_number": "",
                    "lcsc_part_number": "",
                    "datasheet_url": "",
                    "confirmed_oomp_id": "",
                    "confidence": "",
                    "evidence_notes": "",
                },
            }
        )

    return {
        "format_version": 1,
        "generated_by": "kicad_agents.browser_research_agent",
        "network_policy": {
            "research_surface": "available interactive browser",
            "python_http_clients_allowed": False,
            "download_method": "browser download followed by validated local import",
        },
        "instructions": [
            "Open the supplied URLs with the available browser; do not replace this with requests, urllib, curl, or an unofficial API.",
            "Confirm exact package, suffix, pinout, and dimensions from the manufacturer datasheet before accepting a match.",
            "Record uncertain results as unresolved instead of guessing.",
            "Download PDFs with the browser, then import them with the import-datasheet command documented in AGENT_GUIDE.md.",
        ],
        "task_count": len(tasks),
        "tasks": tasks,
    }


def _write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as output_file:
        json.dump(data, output_file, indent=2, ensure_ascii=False)
        output_file.write("\n")


def _write_yaml(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as output_file:
        yaml.safe_dump(data, output_file, sort_keys=False, allow_unicode=True)


def _write_markdown(path, queue):
    lines = [
        "# Browser component research queue",
        "",
        "This queue is generated by Python. Research and downloads must be performed with the available interactive browser.",
        "",
        f"Open tasks: **{queue['task_count']}**",
        "",
        "| Task | References | Value | Footprint | LCSC | Datasheet |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for task in queue["tasks"]:
        references = ", ".join(task["references"])
        lines.append(
            f"| `{task['task_id']}` | {references} | {task['value']} | `{task['footprint']}` | "
            f"[search]({task['browser_urls']['lcsc_search']}) | "
            f"[search]({task['browser_urls']['datasheet_search']}) |"
        )
    lines.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def write_browser_research_queue(project_data, output_directory):
    output_directory = Path(output_directory).resolve()
    queue = build_browser_research_queue(project_data)
    _write_json(output_directory / "browser_research_queue.json", queue)
    _write_yaml(output_directory / "browser_research_queue.yaml", queue)
    _write_markdown(output_directory / "browser_research_queue.md", queue)
    return queue


def _sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as input_file:
        while True:
            block = input_file.read(1024 * 1024)
            if block == b"":
                break
            digest.update(block)
    return digest.hexdigest()


def _check_url(url):
    source = urlsplit(url)
    if source.scheme != "https" or not source.hostname or source.username or source.password:
        raise ValueError("Use a verified public HTTPS drawing URL.")


@contextmanager
def open_drawing(path):
    """Only complete, readable PDFs qualify for staging or import."""
    import pymupdf
    path = Path(path)
    with path.open("rb") as stream:
        if stream.read(5) != b"%PDF-":
            raise ValueError("Missing PDF header. Check for an HTML error page.")
        stream.seek(max(0, path.stat().st_size - 4096))
        if b"%%EOF" not in stream.read():
            raise ValueError("Incomplete PDF download. Missing end marker.")
    with pymupdf.open(path) as doc:
        if not doc.is_pdf or doc.needs_pass or doc.is_repaired or not doc.page_count:
            raise ValueError("PDF is locked, damaged or empty. Obtain a complete drawing.")
        doc.load_page(0)
        doc.load_page(doc.page_count - 1)
        yield doc


def import_browser_datasheet(part_id, downloaded_file, source_url, parts_source_directory, replace=False,
                             acquisition_method="interactive_browser", expected_sha256=None):
    _check_url(source_url)
    if re.fullmatch(r"[a-z0-9_]+", part_id) is None:
        raise ValueError("Expected a canonical OOMP part ID.")
    downloaded_file = Path(downloaded_file).resolve()
    parts_source_directory = Path(parts_source_directory).resolve()
    if not downloaded_file.is_file():
        raise FileNotFoundError(f"Browser download not found: {downloaded_file}")
    if downloaded_file.suffix.lower() != ".pdf":
        raise ValueError("Datasheet imports must be PDF files.")
    with open_drawing(downloaded_file) as doc:
        pages = doc.page_count
    downloaded_sha256 = _sha256(downloaded_file)
    if expected_sha256 and downloaded_sha256 != expected_sha256.lower():
        raise ValueError("File changed since inspection. Check the SHA-256.")
    staged = downloaded_file.with_suffix(".capture.yaml")
    capture = {}
    if staged.exists():
        capture = yaml.safe_load(staged.read_bytes())
        if capture["source_url"] != source_url or capture["sha256"] != downloaded_sha256:
            raise ValueError("Capture URL or hash mismatch. Review the staged PDF.")
        acquisition_method = capture["acquisition_method"]

    destination_directory = parts_source_directory / part_id
    destination_directory.mkdir(parents=True, exist_ok=True)
    destination = destination_directory / "datasheet.pdf"
    record = destination_directory / "datasheet_source.yaml"
    if destination.exists() and not replace:
        if _sha256(destination) != downloaded_sha256:
            raise FileExistsError(f"Datasheet already exists: {destination}; pass --replace to update it.")
        if record.exists():
            saved = yaml.safe_load(record.read_bytes())
            if saved.get("sha256") != downloaded_sha256 or saved.get("source_url") != source_url:
                raise ValueError("Existing provenance differs. Review before replacing it.")
            return destination
    elif downloaded_file != destination.resolve():
        shutil.copyfile(downloaded_file, destination)
    provenance = {
        "source_url": source_url,
        "acquisition_method": acquisition_method,
        "file": "datasheet.pdf",
        "original_filename": capture.get("original_filename", downloaded_file.name),
        "page_count": pages,
        "file_size_bytes": destination.stat().st_size,
        "sha256": downloaded_sha256,
        "validated_pdf_header": True,
    }
    if "captured_utc" in capture:
        provenance["captured_utc"] = capture["captured_utc"]
    _write_yaml(record, provenance)
    return destination


@contextmanager
def _chrome_pdf(source_url, timeout=35):
    """Keep the isolated profile alive until the caller has copied the file."""
    from selenium import webdriver
    from selenium.common.exceptions import WebDriverException

    with tempfile.TemporaryDirectory(prefix="oomp-chrome-pdf-") as temp:
        download_directory = Path(temp) / "downloads"
        download_directory.mkdir()
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")
        options.add_argument(f"--user-data-dir={Path(temp) / 'profile'}")
        options.add_experimental_option("prefs", {
            "download.default_directory": str(download_directory),
            "download.prompt_for_download": False,
            "plugins.always_open_pdf_externally": True,
        })
        with webdriver.Chrome(options=options) as browser:
            browser.set_page_load_timeout(45)
            browser.execute_cdp_cmd("Browser.setDownloadBehavior", {
                "behavior": "allow", "downloadPath": str(download_directory),
            })
            try:
                browser.get(source_url)
            except WebDriverException as error:
                # Chrome can abort navigation because it hands the response to its downloader.
                if "net::ERR_ABORTED" not in str(error):
                    raise

            deadline = time.monotonic() + timeout
            while time.monotonic() < deadline:
                files = list(download_directory.iterdir())
                if len(files) == 1 and files[0].suffix.lower() not in (".crdownload", ".tmp"):
                    with open_drawing(files[0]):
                        pass
                    yield files[0]
                    return
                if not files and re.search(r"access denied|forbidden|captcha|404 not found", browser.title, re.I):
                    raise RuntimeError(f"Chrome returned {browser.title!r} for {source_url}. Check the product page.")
                time.sleep(0.25)
            raise TimeoutError(f"No completed PDF after {timeout}s from {source_url}. "
                               f"Chrome title {browser.title!r}. Inspect the product page or use Save As.")


def stage_chrome_datasheet(source_url, output_directory):
    """Save one review copy with provenance. Never change component sources."""
    _check_url(source_url)
    with _chrome_pdf(source_url) as downloaded:
        digest = _sha256(downloaded)
        directory = Path(output_directory) / digest
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / "drawing.pdf"
        if path.exists() and _sha256(path) != digest:
            raise ValueError("Existing staged copy has changed.")
        record = path.with_suffix(".capture.yaml")
        if record.exists():
            previous = yaml.safe_load(record.read_bytes())
            if previous["source_url"] != source_url or previous["sha256"] != digest:
                raise ValueError("Different provenance for this content. Choose another staging directory.")
        if not path.exists():
            shutil.copyfile(downloaded, path)
        if not record.exists():
            _write_yaml(record, dict(source_url=source_url, sha256=digest, original_filename=downloaded.name,
                                     acquisition_method="chrome_browser_download",
                                     captured_utc=datetime.now(timezone.utc).isoformat()))
        return path


def check_chrome_download():
    """Exercise Chrome's actual downloader with an isolated, local one-page PDF."""
    import pymupdf
    with tempfile.TemporaryDirectory(prefix="oomp-download-check-") as temp:
        page = Path(temp) / "check.html"
        sample = page.with_name("test.pdf")
        with pymupdf.open() as doc:
            doc.new_page().insert_text((60, 60), "Local OOMP download check")
            doc.save(sample)
        page.write_text('<a download href="test.pdf">PDF</a><script>document.querySelector("a").click()</script>',
                        encoding="utf-8")
        with _chrome_pdf(page.as_uri(), timeout=15) as captured:
            if _sha256(sample) != _sha256(captured):
                raise ValueError("Downloaded PDF differs from the test document.")


def download_chrome_datasheet(part_ids, source_url, parts_source_directory):
    """Legacy shortcut for a previously verified drawing and its exact IDs."""
    _check_url(source_url)
    if not part_ids or any(re.fullmatch(r"[a-z0-9_]+", part_id) is None for part_id in part_ids):
        raise ValueError("Provide canonical OOMP part IDs.")
    with _chrome_pdf(source_url) as downloaded:
        if downloaded.suffix.lower() != ".pdf":
            downloaded = downloaded.rename(downloaded.with_name("drawing.pdf"))
        return [import_browser_datasheet(part_id, downloaded, source_url, parts_source_directory,
                                         acquisition_method="chrome_browser_download")
                for part_id in part_ids]


def main():
    parser = argparse.ArgumentParser(description="Prepare browser research or import a browser-downloaded datasheet.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    queue_parser = subparsers.add_parser("queue", help="Build a browser research queue from generated project.json.")
    queue_parser.add_argument("project_json")
    queue_parser.add_argument("--output-dir")

    import_parser = subparsers.add_parser("import-datasheet", help="Validate and import a PDF downloaded with the browser.")
    import_parser.add_argument("part_id")
    import_parser.add_argument("downloaded_file")
    import_parser.add_argument("--source-url", required=True)
    import_parser.add_argument("--parts-source-dir", default="parts_source")
    import_parser.add_argument("--replace", action="store_true")
    import_parser.add_argument("--sha256", help="Require the hash printed during inspection.")
    stage = subparsers.add_parser("stage-datasheet", help="Use Chrome to capture a drawing for inspection only.")
    stage.add_argument("--source-url", required=True)
    stage.add_argument("--output-dir", default="tmp/cad_research")
    subparsers.add_parser("check-browser", help="Test a real local PDF download in isolated Chrome.")

    download_parser = subparsers.add_parser("download-datasheet", help="Download via a temporary Chrome session.")
    download_parser.add_argument("part_ids", nargs="+")
    download_parser.add_argument("--source-url", required=True)
    download_parser.add_argument("--parts-source-dir", default="parts_source")

    arguments = parser.parse_args()
    try:
        if arguments.command == "check-browser":
            check_chrome_download()
            print("Chrome local PDF download and SHA-256 check passed. Supplier access remains untested.")
        if arguments.command == "stage-datasheet":
            print(stage_chrome_datasheet(arguments.source_url, arguments.output_dir))
        if arguments.command == "queue":
            project_json = Path(arguments.project_json).resolve()
            project_data = json.loads(project_json.read_text(encoding="utf-8"))
            output_directory = Path(arguments.output_dir).resolve() if arguments.output_dir else project_json.parent
            queue = write_browser_research_queue(project_data, output_directory)
            print(f"wrote {queue['task_count']} browser research tasks to {output_directory}")
        if arguments.command == "import-datasheet":
            destination = import_browser_datasheet(
                arguments.part_id,
                arguments.downloaded_file,
                arguments.source_url,
                arguments.parts_source_dir,
                replace=arguments.replace,
                expected_sha256=arguments.sha256,
            )
            print(f"imported browser datasheet to {destination}")
        if arguments.command == "download-datasheet":
            for destination in download_chrome_datasheet(
                arguments.part_ids, arguments.source_url, arguments.parts_source_dir
            ):
                print(f"downloaded and imported Chrome datasheet to {destination}")
    except Exception as error:
        log_run_error("browser_research_agent", error)
        print(error)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
