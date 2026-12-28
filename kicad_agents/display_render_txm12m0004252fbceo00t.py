"""KiCad 2520 metal-lid display for TXM12M0004252FBCEO00T."""
from kicad_agents import display_crystal_seam as studio
from kicad_agents import display_render_txm12m0004252fbceo00t_queue as batch

if __name__ == "__main__":
    studio.main(batch, __file__)
