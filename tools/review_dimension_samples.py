"""Build a bounded, isolated sample set. Never write to parts or parts_source."""
import argparse
import json
from pathlib import Path
import re
import shutil
import sys
import time
import xml.etree.ElementTree as ET

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from helper.dimension import profiles
from helper.label import layout
from kicad_agents import engineering_action as action
from working_drawer_labels import current_part

WORK = ROOT / "tmp/ranked_work"
OUT = WORK / "review"
LIST = ROOT / "config/drawing_samples.json"
PILOTS = ["electronic_resistor_0603_"+value+"_ohm" for value in ("10000","0","0_012","0_05","6000")]
PILOTS.append("electronic_capacitor_0603_100_nano_farad")


def allowlist():
    cases = {}
    listing = json.loads(LIST.read_text(encoding="utf8"))
    for group, keys in listing.items():
        if not 1 <= int(group) <= 26 or not 2 <= len(keys) <= (5 if group == "1" else 4):
            raise ValueError(f"Invalid sample size {group}")
        for n, key in enumerate(keys):
            if not re.fullmatch("[a-z0-9_]+", key) or key in cases.values():
                raise ValueError(f"Invalid or duplicate sample {key}")
            cases[f"{int(group):02}{chr(97+n)}"] = key
    if list(cases.values())[:6] != PILOTS or tuple(listing["1"]) != tuple(PILOTS[:5]):
        raise ValueError("Keep the six requested pilots first")
    return cases


def inspect(tag, key):
    original = ROOT / "parts" / key
    part = current_part(original)
    if part["id"] != key or profiles.family(part) != int(tag[:2]):
        raise ValueError(f"Wrong taxonomy for {tag}")
    profile = profiles.resolve(part)
    if not profile:
        raise ValueError(f"No reviewed profile for {key}")
    if not part.get("zcode_part_source") and not action.reviewed.reviewed_dimensions(part):
        raise ValueError("No legacy opt-in")
    phrase, code = layout.drawing_identity(part)
    if key == PILOTS[0] and (phrase,code) != ("obvious soft minimum domain","5YJ0QX"):
        raise ValueError("Incorrect 10k identity")
    return part, profile, phrase, code


def throttle():
    import psutil
    for retry in range(12):
        cpu = psutil.cpu_percent(.35)
        ram = psutil.virtual_memory().percent
        gb = shutil.disk_usage(ROOT).free/2**30
        if gb < 2:
            raise RuntimeError("Low free disk")
        if cpu < 60 and ram < 75:
            return f"CPU {cpu}% RAM {ram}% disk {gb:.2f} GiB free"
        print(f"Waiting for capacity CPU {cpu}% RAM {ram}%",flush=True)
        time.sleep(4)
    raise RuntimeError("Retry when system pressure subsides")


def review(tag, key):
    import pymupdf as fitz
    part, profile, phrase, code = inspect(tag, key)
    base = OUT/tag
    target = base/key
    if not target.resolve().is_relative_to((ROOT/"tmp").resolve()):
        raise ValueError("Review directory outside tmp")
    target.mkdir(parents=True, exist_ok=True)
    (target/"working.yaml").write_text(yaml.dump(part, Dumper=yaml.CSafeDumper, allow_unicode=True),
                                       encoding="utf8")
    original = ROOT/"parts"/key
    assets, units, _, _ = action.sources(original, part)
    if assets:
        cad = target/"data/kicad"
        cad.mkdir(parents=True,exist_ok=True)
        for src in [original/"data/kicad/manifest.json",*assets.values(),*units,
                    *(u.with_suffix(".svg") for u in units)]:
            dest = cad / src.relative_to(original/"data/kicad")
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(src,dest)
    result = action.build(target)
    assert result.get("profile") and {"dimensions","a4"} <= set(result["views"]), result.get("gaps")
    folder = target/"data/drawings"
    timestamp = (folder/"manifest.json").stat().st_mtime_ns
    assert result == action.build(target) and (folder/"manifest.json").stat().st_mtime_ns == timestamp
    svgs = [folder/(name+".svg") for name in result["views"]]
    ctx = layout.layout(part)
    labels = []
    for fmt in layout.FORMATS:
        path = base/f"label_{fmt}.svg"
        svg = layout.render(ctx,fmt)
        if not (path.exists() and path.read_text(encoding="utf8")==svg and path.with_suffix(".png").is_file()):
            path.write_text(svg,encoding="utf8")
            labels.append(path)
    for path in svgs + labels:
        text = " ".join(node.text or "" for node in ET.parse(path).iterfind(".//{*}text"))
        assert phrase in text and code in text, (path,phrase,code)
    if labels:
        action.run_command([action.find_inkscape(),"--export-area-page","--export-type=png",
                            "--export-width=640",*labels])
    with fitz.open(folder/"a4.pdf") as pdf:
        page = pdf[0]
        assert len(pdf)==1 and abs(page.rect.width*25.4/72-297)<.02 and abs(page.rect.height*25.4/72-210)<.02
        text = " ".join(page.get_text().split())
        assert phrase in text and code in text, (phrase,code,text)
        page.get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save(base/"print.png")
        info = dict(id=key, order=part.get("part_number_manufacturer"), phrase=phrase,code=code,
                    stored_code=part.get("md5_6_alpha_upper"),profile=profile.title,
                    reference=profile.reference,note=profile.note,dimensions=[profile.length,profile.width,profile.height],
                    labels=profile.labels,rows=profile.rows, gaps=result["gaps"],signature=result["inputs"])
        (base/"review.json").write_text(json.dumps(info,indent=2,ensure_ascii=False),encoding="utf8")
    return profile.title


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tags",nargs="+",help="Explicit sample tags such as 01a 01b")
    parser.add_argument("--check",action="store_true",help="Read inputs and verify eligibility only")
    args = parser.parse_args()
    cases = allowlist()
    if any(tag not in cases for tag in args.tags):
        parser.error("Choose tags from config/drawing_samples.json")
    if not args.check and any(cases[tag] not in PILOTS for tag in args.tags):
        if not all((OUT/t/"review.json").is_file() for t in list(cases)[:6]):
            parser.error("Review 01a 01b 01c 01d 01e 02a first")
    errors = []
    for tag in args.tags:
        key = cases[tag]
        try:
            if args.check:
                print(tag,inspect(tag,key)[1].title)
            else:
                print(tag,throttle(),flush=True)
                print(tag,review(tag,key),flush=True)
        except Exception as exc:
            import traceback
            traceback.print_exc()
            errors.append(tag)
            if "pressure" in str(exc) or "disk" in str(exc):
                break
    if errors:
        raise SystemExit("Review failed: "+", ".join(errors))


if __name__ == "__main__":
    main()
