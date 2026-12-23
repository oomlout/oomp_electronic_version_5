# Microchip TC7660EOA713 SOIC-8 CAD review

The cached Microchip TC7660 datasheet DS21465C, `tmp/terra_cad/sheets/j112.pdf`,
identifies TC7660EOA713 as the
extended-temperature SOIC tape-and-reel part on PDF p17. Its pinout and
pin descriptions on pp1 and 5 match the numbered ICL7660 master. The flying
capacitor terminals on pins 2 and 4 transfer charge, so their symbol electrical
types are changed from input to passive; pin 1 is no-connect, 5 is the output,
6 and 7 are control inputs, and 3 and 8 are supply inputs.
The manufacturer's [current TC7660 datasheet](https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/TC7660-Data-Sheet-DS20001465.pdf)
is separately linked in the prior display review; the page numbers here refer
to the cached DS21465C revision.

The manufacturer OA drawing C04-057C on pp13–14 specifies 1.27 mm pitch,
6.00 mm basic lead span, 3.90 × 4.90 mm basic body, 0.31–0.51 mm lead
width and 0.40–1.27 mm foot length. It calls out 0.10 mm body profile,
0.20 mm lead-tip profile, 0.25 mm lead-position tolerance at maximum material,
and up to 0.15 mm body protrusion per side. The selected KiCad SOIC8 pads
are 1.95 mm long with centres ±2.475 mm (1.50–3.45 mm radial coverage).
The generated 0.80 mm pad width provides coverage for the 0.51 mm maximum
lead plus the 0.25 mm positional tolerance; pitch leaves 0.47 mm between
adjacent pads. The rectangular courtyard ±3.75 × ±2.95 mm covers the lands,
body profile, and permitted protrusions with margin. These are a compatible
derived pattern, not a manufacturer-recommended land drawing. Standard silk
is accepted under the owner rule. A separate hand pattern is optional.
