# MDD DB107 and DB107S package review

The exact-device source records identify DB107 as LCSC C2492 and DB107S as
the distinct surface-mount package. Their catalogue 10 × 5 mm dimensions are
not suitable package specifications, and neither record selects a footprint.

The existing MDD DB101–DB107 Rev 2024A2 drawing has SHA-256
`3c4c041c2924f7a057b8ce21389b13904b5e31b6b2343db3f46a0e8a3ef43c07`.
Page 1 gives the DB body as 8.10–8.51 × 6.2–6.5 × 2.2–3.4 mm,
with 5.0–5.2 mm pitch, 3.81–4.69 mm lead extension, and pin diameter
0.41–0.51 mm. Its lead form is through-hole, not the surface-mount form.

The existing MDD DB101S–DB107S Rev 2024A4 drawing has SHA-256
`98a8c1d693ec6d6716e4fad8387a14e874d9ad901b6499842bc2eb8bbc54d195`.
Page 1 gives the DBS body as 7.8–8.5 × 6.2–6.5 × 2.2–3.0 mm,
the overall terminal span as 9.70–10.2 mm, lead pitch 5.0–5.2 mm,
lead width 0.88–1.20 mm, and terminal thickness 0.15–0.35 mm. The
10 mm measurement is across the terminals, not the body length.

Each drawing shows pin 1 (+) and pin 2 (−) on the same side, and pins
3 and 4 as the AC terminals on the opposite side. The table specifies
marking `MDD DB107` or `MDD DB107S` respectively. Type, finish, precise
layout, chamfer and terminal details are illustrative unless otherwise
established. Do not imply a footprint is verified from this illustration.

The DBS draft model uses range midpoints, 8.15 × 6.35 × 2.60 mm for the
body and 9.95 mm terminal span, with 5.1 mm pitch and 1.04 mm lead width.
It is a display approximation. A preview, polarity and marking review,
publisher validation and full mat render are still required; this evidence
does not authorize publishing it automatically.
