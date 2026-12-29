"""Bourns 3314J-1, same mechanical drawing for both resistance values."""
from hashlib import sha256
from pathlib import Path
from kicad_agents import display_model_bourns_3314j_1_104e as package

if sha256(Path(package.__file__).read_bytes()).hexdigest() != "588911d84193c969043106328d8c6456941a93d5467d9502e311a61f4407f1b1":
    raise ValueError("Recheck shared 3314J geometry, materials and marking placement")

PART = "electronic_potentiometer_trimmer_4_mm_200_ohm_bourns_3314j_1_201e"
PACKAGE = package.PACKAGE
BOUNDS = package.BOUNDS
PAGE = 6
MARKING = dict(package.MARKING, text="201")
INK = package.INK
MATERIALS = package.MATERIALS
solids = package.solids
