# ST UC3845BD1013TR SO-8 CAD review

The [ST product page](https://www.st.com/en/power-management/uc3845b.html)
lists the exact UC3845BD1013TR orderable in SO-8; the earlier independent
display review records that identity in `DISPLAY_RENDER_ST_UC3845_SOIC8_EVIDENCE.md`.
ST's [UC3842B family datasheet](https://www.st.com/resource/en/datasheet/uc3842b.pdf),
cached as `tmp/terra_cad/sheets/j116.pdf`, gives the pin connections and
functions on PDF page 2: 1 COMP, 2 VFB, 3 ISENSE, 4 RT/CT, 5 ground,
6 output, 7 supply and 8 reference. The official KiCad UC3845 SOIC-8 symbol
has the same numbered signals, with abbreviated FB, CS and RC labels. COMP
and RC are passive for external compensation and timing connections, the
driver output is an output, and the reference is a power output.

The SO-8 drawing on page 13 specifies 4.80–5.00 mm body length,
3.80–4.00 mm body width, 5.80–6.20 mm lead span, 0.35–0.48 mm lead width,
0.40–1.27 mm foot length, 1.27 mm pitch and up to 0.15 mm mould flash.
The official footprint has 1.95 × 0.60 mm pads centred at ±2.475 mm;
their 1.50–3.45 mm span covers the specified leads, with 0.67 mm between
adjacent pads. The ±3.70 × ±2.90 mm courtyard covers the lands and maximum
body with flash plus at least 0.25 mm margin. This is a compatible standard
pattern, not an ST example land pattern. Default silkscreen is accepted by
the owner rule; a separate hand-solder footprint is optional.
