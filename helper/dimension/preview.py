"""Render the example's full annotated view in isolation."""

from pathlib import Path
from tempfile import TemporaryDirectory


from helper.dimension import drawing as svg
from helper.dimension import views


def preview_example(values, result):

    settings = {"stylesheet": "style_oomp"}
    thing = svg.svg_help.get_default_thing(**settings)
    thing.update(values["thing"])
    views.get_oomp_component_dimensioned(thing, **settings)
    with TemporaryDirectory() as temp:
        path = Path(temp) / "example.svg"
        svg.opsvg.opsvg_make_object(
            str(path),
            thing["svg_components"],
            overwrite=True,
            padding=0,
            scale=float(thing.get("svg_output_scale", 1.0)),
        )
        return path.read_text(encoding="utf-8").replace("#333333", "#000000")
