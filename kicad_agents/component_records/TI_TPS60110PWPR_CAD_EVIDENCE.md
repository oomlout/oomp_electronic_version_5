# TI TPS60110PWPR regulated charge pump

TI [SLVS215C](https://www.ti.com/lit/ds/symlink/tps60110.pdf), page 2,
identifies the PWP package and the `R` tape-and-reel suffix. The catalogue
and JLC C7096 identify `TPS60110PWPR`. The reviewed local copy is
`tmp/terra_cad/sheets/ti_tps60110.pdf`.

Page 2 assigns 1 GND, 2 SYNC, 3 ENABLE, 4 FB, 5 OUT, 6 C1+, 7 IN,
8 C1−, 9–12 PGND, 13 C2−, 14 IN, 15 C2+, 16 OUT, 17 SKIP, 18 COM,
19 CLK and 20 GND. The PowerPAD must be soldered for thermal dissipation
and should connect to PGND. The generated symbol adds a separate visible
passive PowerPAD pin 21, a CAD numbering convention for the exposed land,
not a manufacturer-numbered lead. Both IN pins, both OUT pins and all PGND
pins need the datasheet's short external connections. OUT 5 is typed power
output and OUT 16 passive so that their required connection does not cause a
spurious output-to-output ERC conflict. Pin 16 is still a physical output.
The symbol is independently approved, without a footprint binding.

Pages 25–27 give 6.40–6.60 × 4.30–4.50 mm body dimensions, 0.65 mm pitch,
up to 0.15 mm side mould protrusions, and PowerPAD device dimensions
1.97–3.38 × 1.50–2.40 mm. The example lands are 1.60 × 0.30 mm on
5.60 mm row centres; the mask opening is 3.38 × 2.40 mm. The installed
HTSSOP-20 candidate uses 1.575 × 0.40 mm lands on 5.725 mm row centres and
a 3.7 × 2.4 mm mask opening. Verify peripheral lead fit, pad 21 connection,
PowerPAD mask/paste coverage and the maximum-body courtyard including mould
protrusions before footprint release. The illustrated stencil depends on
thickness, and board-level thermal vias and dissipation must be designed for
the application. Default official silkscreen is accepted; separate hand
soldering CAD is optional. Project fallback remains disabled.
