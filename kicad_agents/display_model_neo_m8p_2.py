"""NEO-M8P-2 per UBX-15016656 figs. 7 and 9."""
from kicad_agents import display_model_neo_m9n_00b as neo

PART = "electronic_module_gnss_rtk_u_blox_neo_m8p_2"
PACKAGE = "neo_m8p_2"
PAGE = 27
BOUNDS = neo.BOUNDS
INK = neo.INK
MATERIALS = dict(neo.MATERIALS, coating=("plastic", [.82, .82, .80], .46))
MARKING = dict(policy="verified_literal", text="NEO-M8P-2", maximum_width_mm=7.50,
               maximum_height_mm=.85, offset_x_mm=-2.53, offset_y_mm=1.61, physical_aspect=True)
solids = neo.solids
