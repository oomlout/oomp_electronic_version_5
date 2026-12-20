"""Generate the two non-dimensioned views in the local intake CAD environment."""

from hashlib import sha256
import json
import xml.etree.ElementTree as ET

from helper.catalogue import recipes
from helper.three_d.dc_022b.working import build
from helper.three_d.kicad_step.step import locate_model


def project(shape, direction, cx, cy, w, h):
    from cadquery.occ_impl.exporters import svg

    # Fit the actual visible edges. Ignore the exporter's screen size and margin.
    svg.DISCRETIZATION_TOLERANCE = 0.0015
    raw = svg.getSVG(shape, {"projectionDir": direction, "showHidden": False,
                             "showAxes": False})
    edges = []
    for path in ET.fromstring(raw).iter("{http://www.w3.org/2000/svg}path"):
        points = [tuple(map(float, p[1:].split(","))) for p in path.get("d").split()]
        if len(points) > 1:
            edges.append(points)
    xs, ys = zip(*(p for edge in edges for p in edge))
    scale = min(w / (max(xs)-min(xs)), h / (max(ys)-min(ys)))
    mx, my = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2
    return "".join(("L" if i else "M") + f"{cx+(x-mx)*scale:.2f} {cy-(y-my)*scale:.2f}"
                   for edge in edges for i, (x, y) in enumerate(edge))


if __name__ == "__main__":
    import cadquery as cq

    jack = cq.Compound.makeCompound([shape for group in build().values() for shape in group])
    model = recipes()["electronic_resistor_0603_1000_ohm"]["model"]
    file = locate_model(model["relative_path"])
    if sha256(file.read_bytes()).hexdigest() != model["sha256"]:
        raise ValueError("KiCad STEP source has changed")
    chip = cq.importers.importStep(str(file)).val()
    print(json.dumps([project(jack, (1.1, -1.5, 1), 251, 49, 67, 60),
                      project(chip, (1.1, -1.6, 1), 251, 49, 66, 54)]))
