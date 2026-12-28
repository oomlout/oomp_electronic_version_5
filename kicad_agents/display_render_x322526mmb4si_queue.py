"""Reviewed order, marking evidence, dimensions and source model for X322526MMB4SI."""
from kicad_agents.display_crystal_seam import reviewed

PART = "electronic_crystal_3225_surface_mount_4_pin_26_mhz_10_pf_50_ohm_esr_yxc_crystal_oscillators_x322526mmb4si"


def prepare(recipes):
    return reviewed(recipes, PART, "6cf350899c526026a9247a8091476ffebc177602d9ad07acd9a6570f60893d8c")
