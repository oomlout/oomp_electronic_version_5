"""TI TXS0108ERGYR, SCES642L pp. 24 and 32. Reuse the reviewed RGY20 body."""
from hashlib import sha256
from pathlib import Path

from kicad_agents import display_model_pcf8574rgyr as rgy

PART = "electronic_ic_interface_bidirectional_level_translator_8_bit_vqfn_20_texas_instruments_txs0108ergyr"
PACKAGE = rgy.PACKAGE
BOUNDS = rgy.BOUNDS
PAGE = 24
MARKING = dict(policy="verified_literal", text="YF08E", physical_aspect=True,
               maximum_width_mm=2.22, maximum_height_mm=.51,
               rotation_degrees=270, offset_x_mm=.86)
INK = rgy.INK
MATERIALS = rgy.MATERIALS


def solids():
    if sha256(Path(rgy.__file__).read_bytes()).hexdigest() != "41c7cc7b808ae074afe0e20137da23aa0f072b839bed5b1a5380ebf8cc35896a":
        raise ValueError("Recheck shared RGY20 geometry against the TXS0108E package")
    yield from rgy.solids()
