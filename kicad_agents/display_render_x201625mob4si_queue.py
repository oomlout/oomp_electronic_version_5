"""Reviewed order, marking evidence, dimensions and source model for X201625MOB4SI."""
from kicad_agents.display_crystal_seam import reviewed

PART = "electronic_crystal_2016_surface_mount_4_pin_25_mhz_12_pf_100_ohm_esr_yxc_crystal_oscillators_x201625mob4si"


def prepare(recipes):
    return reviewed(recipes, PART, "c2826c041dca39f4a0765f68431d7b90d1f02407d297f4de058490f5631a1955")
