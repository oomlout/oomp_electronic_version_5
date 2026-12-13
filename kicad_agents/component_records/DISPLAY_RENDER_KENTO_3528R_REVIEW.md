# Hubei KENTO 3528R display review

The JLC C2305 listing identifies Hubei KENTO 3528R, a red-emitting,
water-clear 3528 LED. Its linked local KT-3528 family specification has
SHA-256 `a4539cb2d92fd7d4aa26dbe827c39759e851a10801ec63bc17d6ef73b357a125`.
Page 2 draws a nominal 3.5 × 2.8 × 1.88 mm envelope, a circular optical
opening and a corner package mark on the cathode side. Its schematic names
the anode pin 1 and cathode pin 2. The older source record incorrectly used
0805 dimensions and the opposite manufacturer pin numbers; these have been
corrected, and its unverified 0805 footprint removed. KiCad's Device:LED
symbol numbers cathode 1 and anode 2, so a footprint must be checked and
mapped to the symbol before use.

The display geometry uses the drawing's nominal envelope and cathode corner.
Its white housing, circular clear lens, terminals, mark shading and internal
features are simplified visual approximations, not a manufacturing model.
