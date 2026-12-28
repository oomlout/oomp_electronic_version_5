"""Reviewed order, marking evidence, dimensions and source model for X201624MMB4SI."""
from kicad_agents.display_crystal_seam import reviewed

PART = "electronic_crystal_2016_surface_mount_4_pin_24_mhz_10_pf_100_ohm_esr_yxc_crystal_oscillators_x201624mmb4si"


def prepare(recipes):
    return reviewed(recipes, PART, "d457cded4ee80402767439c21b727c30e61404b20f5acb2800a5155033f2dfd9")
