"""Generate the DC-022B mechanical reference sheet from nominal dimensions."""
import argparse
from helper._framework.discovery import registry
from pathlib import Path

from working_oomp_populate_connector_dc_022b import SOURCE


def shaft_profile(x, y, pixels_per_mm):
    return registry().require("mechanical/dc_022b").module().shaft_profile(x, y, pixels_per_mm)


def make_svg():
    return registry().require("mechanical/dc_022b").run()


def main():
    import cairosvg

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=SOURCE)
    output = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    svg = make_svg()
    (output / "mechanical_drawing.svg").write_text(svg, encoding="utf-8")
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(output / "mechanical_drawing.png"))


if __name__ == "__main__":
    main()
