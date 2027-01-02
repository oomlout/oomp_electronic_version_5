"""Preflight or verify explicit review tags. Read-only, no exporters."""
import argparse
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.review_dimension_samples import ROOT, OUT, action, allowlist, inspect, layout


def text_boxes(root):
    """Conservative visible-ink boxes in mm for the engineering fonts."""
    for e in root.findall("{*}text"):
        x,y,size = map(float,(e.get("x"),e.get("y"),e.get("font-size")))
        if x>=166 and root.get("width")=="297mm" and 20<y<103:
            continue  # pad map has its own numbered contact sizes
        assert size >= 2.5, (size,e.text)
        width = len(e.text or "")*size*(.55 if "Consolas" in e.get("font-family","") else .50)
        x1 = -width*{"start":0,"middle":.5,"end":1}[e.get("text-anchor","start")]
        if "-90" in e.get("transform",""):
            box = (x-.74*size, y-x1-width, x+.19*size,y-x1)
        else:
            box = (x+x1,y-.74*size,x+x1+width,y+.19*size)
        yield e.text, box


def check_boxes(boxes,w,h):
    for i,(text,(x,y,r,b)) in enumerate(boxes):
        if not (0<x<r<w and 0<y<b<h):
            raise ValueError(f"Clipping {text} at {x,y,r,b}")
        for other,(xx,yy,rr,bb) in boxes[:i]:
            if min(r,rr)-max(x,xx)>.2 and min(b,bb)-max(y,yy)>.2:
                raise ValueError(f"Text collision {text!r} / {other!r}")


def verify_svg(data, profile, full):
    root = ET.fromstring(data)
    w,h = (297,210) if full else (212,144)
    assert (root.get("width"), root.get("height")) == (str(w)+"mm",str(h)+"mm")
    boxes = list(text_boxes(root))
    check_boxes(boxes,w,h)
    scales = [e.text for e in root.findall("{*}text") if re.fullmatch(r"[\d.]+:[\d.]+", e.text or "")]
    n,d = map(float,scales[0].split(":"))
    scale = n/d
    # Read arrow tips, which remain on the measured ends even with outward arrows.
    arrows = [tuple(map(float,re.match(r"M([0-9.]+) ([0-9.]+)",e.get("d")).groups()))
              for e in root.findall("{*}path") if e.get("class")=="arrow"]
    dims = [profile.length]
    if profile.span:
        dims.append(profile.span[1]-profile.span[0])
    dims.append(profile.width)
    if profile.height:
        dims.append(profile.height)
    if "bottom_end" in profile.sources.get("series",{}).get("measurements",{}):
        dims.append(profile.sources["series"]["measurements"]["bottom_end"]["nom"])
    for i,dim in enumerate(dims):
        dist = math.dist(arrows[2*i],arrows[2*i+1])
        assert abs(dist-scale*dim)<.002, (dist,scale,dim)
    assert all(e.get("stroke-width")==width for e in root.findall("{*}path")
               for role,width in (("extension","0.13"),("dimension","0.18")) if e.get("class")==role)
    return scales[0]


def verify(tag,key,preflight):
    part,profile,phrase,code = inspect(tag,key)
    if not part.get("zcode_part_source"):
        review = action.reviewed.reviewed_dimensions(part)
        part.update(dimensions_mm=review["dimensions_mm"],drawing_note=review["note"])
        profile = action.profiles.resolve(part)
    assets,_,_,status = action.sources(ROOT/"parts"/key,part)
    cad = assets.get("machine_solder") or assets.get("hand_solder")
    views,_,_ = action.prepare(part,cad,status)
    scales = [verify_svg(views[k],profile,k=="a4") for k in ("dimensions","a4")]
    if preflight:
        return
    import pymupdf
    base = OUT/tag
    folder = base/key/"data/drawings"
    info = json.loads((base/"review.json").read_bytes())
    manifest = json.loads((folder/"manifest.json").read_bytes())
    assert info["signature"] == manifest["inputs"]
    assert info["id"]==key and (info["phrase"],info["code"])==(phrase,code)
    for name,value in views.items():
        assert (folder/(name+".svg")).read_text(encoding="utf8")==value,name
    for name,digest in manifest["outputs"].items():
        assert action.digest((folder/name).read_bytes())==digest,name
    for name in layout.FORMATS:
        assert layout.render(layout.layout(part),name)==(base/f"label_{name}.svg").read_text(encoding="utf8")
        assert (base/f"label_{name}.png").is_file()
    with pymupdf.open(folder/"a4.pdf") as pdf:
        page=pdf[0]
        assert len(pdf)==1 and abs(page.rect.width*25.4/72-297)<.02 and abs(page.rect.height*25.4/72-210)<.02
        words=" ".join(page.get_text().split())
        assert phrase in words and code in words and scales[1] in words
        # Check actual text bounds in mm, including the title block margins.
        for x,y,r,b,text,*_ in page.get_text("words"):
            x,y,r,b = (v*25.4/72 for v in (x,y,r,b))
            assert 6 <= x <= r <= 291 and 6 <= y <= b <= 204, (text,x,y,r,b)
            if 178 < y < 189 and 120<x<208:
                assert r <= 207.5, ("title/logo",text,r)
        gray=page.get_pixmap(colorspace=pymupdf.csGRAY)
        assert min(gray.samples)<40 and max(gray.samples)==255


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--layout", action="store_true", help="Check only geometry before export")
    parser.add_argument("tags",nargs="+")
    args=parser.parse_args()
    cases=allowlist()
    failed=[]
    for tag in args.tags:
        if tag not in cases:
            parser.error(f"Unlisted tag {tag}")
        try:
            verify(tag,cases[tag],args.layout)
        except Exception as exc:
            import traceback
            print(tag,type(exc).__name__,exc,traceback.extract_tb(exc.__traceback__)[-1].line)
            failed.append(tag)
    print(len(args.tags)-len(failed),"passed", len(failed),"failed")
    if failed:
        raise SystemExit("Review "+", ".join(failed))


if __name__=="__main__":
    main()
