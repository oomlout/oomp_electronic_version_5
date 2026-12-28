"""KiCad 2016 metal-lid display for R2016-40.000-10-F-1010-TR-NS1."""
from kicad_agents import display_crystal_seam as studio
from kicad_agents import display_render_r2016_40_000_10_f_1010_tr_ns1_queue as batch

if __name__ == "__main__":
    studio.main(batch, __file__)
