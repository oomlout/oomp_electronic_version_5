"""KiCad 3225 metal-lid display for X322526MMB4SI."""
from kicad_agents import display_crystal_seam as studio
from kicad_agents import display_render_x322526mmb4si_queue as batch

if __name__ == "__main__":
    studio.main(batch, __file__)
