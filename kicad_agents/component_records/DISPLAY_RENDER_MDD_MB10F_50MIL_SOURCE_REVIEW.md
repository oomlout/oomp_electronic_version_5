# MDD MB10F-50MIL source mismatch

The catalogue entry `electronic_diode_bridge_rectifier_mbf_mdd_microdiode_semiconductor_mb10f_50mil`
points to its local MDD MB05F–MB10F PDF, revision 2026A1. Its marking table
and drawing identify MB10F, not the exact suffix `MB10F-50MIL`. The PDF
specifies 0.8 A average current and 30 A surge, while the catalogue lists
1 A and 35 A. It therefore does not independently resolve whether the exact
50MIL orderable uses this particular package and marking.

The drawing's 2.3–2.7 mm dimension is associated with terminal geometry;
the other view shows a 3.6–4.1 mm body dimension. The earlier ledger note
that treated 2.3–2.7 mm as body width was not sufficiently supported. Obtain
an exact-orderable drawing and confirm lead spacing, marking and polarity
before using this drawing to create the 50MIL part's display model.
