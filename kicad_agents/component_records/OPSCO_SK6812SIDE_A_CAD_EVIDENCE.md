# OPSCO SK6812SIDE-A CAD evidence

OPSCO's SK6812SIDE-A-012 rev. B/2 manufacturer sheet, cached as `tmp/display_render/terra_backfill/C5378721.pdf`, gives a 4.0 x 2.0 x 1.6 mm SIDE-A package with general ±0.1 mm dimensional tolerance (page 4). Page 5 assigns 1 DIN, 2 VDD, 3 DOUT and 4 GND. Page 4 describes -012 as an internal serial code; confirm it applies to the ordered catalogue component.

The `LED:SK6812` symbol has the correct functional geometry, but its generic pin numbering is different. This exact-part symbol variant changes numbers to the SIDE-A datasheet mapping and names the ground GND. It is approved independently, with no footprint. Do not apply this mapping to other SK6812 packages.

The manufacturer recommended pad layout on page 5 has stepped outer lands and unequal gaps. The superficially similar official Xinglight 4020 footprint has equal rectangular lands and must not be assumed compatible. Establish actual copper coverage and separation against manufacturer package tolerances, pin-one orientation, side-emission and board-edge clearance and maximum-body courtyard before footprint approval. Default official silkscreen is accepted; project fallback remains disabled.
