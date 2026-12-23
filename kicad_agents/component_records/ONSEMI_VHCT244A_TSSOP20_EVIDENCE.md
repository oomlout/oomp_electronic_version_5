# onsemi 74VHCT244AMTCX CAD review

The exact onsemi ordering code and TSSOP-20 case 948AQ are documented in the
[onsemi 74VHCT244A datasheet](https://www.onsemi.com/download/data-sheet/pdf/74vhct244a-d.pdf)
and the existing display evidence `DISPLAY_RENDER_ONSEMI_VHCT244A_TSSOP20_EVIDENCE.md`.
The earlier Fairchild datasheet, `tmp/terra_cad/sheets/j432.pdf`, page 1,
identifies 74VHCT244AMTC as its TSSOP-20 variant and says X denotes tape and
reel. Its connection diagram and truth table on pages 1–2 show two active-low
enables, eight noninverting input/output pairs and tri-state outputs. The
KiCad 74HCT244 symbol's two-bank A/Y labels correspond to the manufacturer's
global I/O labels; all pins and output types were checked individually.

The onsemi case 948AQ drawing is reproduced on page 9 of
`tmp/terra_cad/sheets/on_74lcx245.pdf`: body length 6.4–6.6 mm, width
4.3–4.5 mm, lead span 6.3–6.5 mm, lead length 0.45–0.75 mm, lead width
0.19–0.30 mm and pitch 0.65 mm. The historical Fairchild MTC20 drawing,
`j432.pdf` page 7, gives matching package dimensions and an example board
pattern of 1.78 × 0.42 mm pads, 4.16 mm inside gap, and 7.72 mm outside
span. The generated footprint uses that example, with centres ±2.97 mm.
Its 2.08–3.86 mm radial coverage accommodates the 948AQ lead tips and feet;
the 0.42 mm pad width exceeds the 0.30 mm maximum lead width. This is a
compatible historical example, not a claim that onsemi specified it for 948AQ.

The rectangular courtyard is ±4.15 × ±3.75 mm, enclosing the lands and the
current 6.6 mm maximum body with additional margin. The older drawing says
body length excludes flash without giving a flash limit; the 948AQ drawing
gives maximum length and does not make that exclusion. No numerical flash
limit is inferred from the historical drawing. The current case dimensions
are used for the courtyard. The official silk is accepted by owner rule and
a separate hand-solder footprint is optional.
