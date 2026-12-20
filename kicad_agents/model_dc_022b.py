"""Build and render the nominal DC-022B socket in millimetres."""
import argparse
from helper._framework.discovery import registry
from pathlib import Path

from working_oomp_populate_connector_dc_022b import PART, SOURCE


def build():
    return registry().require("three_d/dc_022b").module().build()


def mesh(solids):
    return registry().require("three_d/dc_022b").module().mesh(solids)


def render(output, pixels, samples):
    return registry().require("three_d/dc_022b").module().render(output, pixels, samples)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=SOURCE)
    parser.add_argument("--pixels", type=int, default=1000)
    parser.add_argument("--samples", type=int, default=64)
    args = parser.parse_args()
    render(args.output, args.pixels, args.samples)
