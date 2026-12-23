# TI ADS1219IPW TSSOP-16 CAD review

[TI ADS1219 datasheet SBAS924A](https://www.ti.com/lit/ds/symlink/ads1219.pdf),
cached at `tmp/terra_cad/sheets/ti_ads1219.pdf`, identifies the exact
ADS1219IPW orderable as PW TSSOP-16 on PDF p44. Its PW pin diagram and
function table on p3 specify pins 1–16 as A0, A1, active-low RESET, DGND,
AGND, AIN3, AIN2, REFN, REFP, AIN1, AIN0, AVDD, DVDD, active-low DRDY,
SDA and SCL. The WQFN has a different pinout and exposed pad and was not
used. Page 23 identifies DRDY as open drain; SDA is bidirectional and SCL
is input. The ADS1220 PW master graphic is adapted with a guarded, complete
pin-map check; it is not electrically interchangeable without that adaptation.

TI PW0016A drawing on p49 gives 4.9–5.1 mm length excluding protrusions of
up to 0.15 mm per side, and 4.3–4.5 mm width excluding interlead flash of
up to 0.25 mm per side. The p50 example board layout specifies 1.5 × 0.45 mm
pads on 0.65 mm pitch, with 5.8 mm row-centre spacing. The generated machine
footprint uses those dimensions and a ±3.9 × ±3.0 mm rectangular courtyard,
covering the maximum body including protrusions and the outermost lands with
at least 0.25 mm clearance. Standard KiCad silkscreen is accepted under the
owner rule. A separate hand-solder pattern is optional and not selected.
