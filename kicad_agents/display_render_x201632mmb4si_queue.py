"""Reviewed order, marking evidence, dimensions and source model for X201632MMB4SI."""
from kicad_agents.display_crystal_seam import reviewed

PART = "electronic_crystal_2016_surface_mount_4_pin_32_mhz_10_pf_80_ohm_esr_yxc_crystal_oscillators_x201632mmb4si"


def prepare(recipes):
    return reviewed(recipes, PART, "8d836bd9aee3ddedf8e9df6796396b3d69a921900041f3fb3e6fae58be26f90a")
