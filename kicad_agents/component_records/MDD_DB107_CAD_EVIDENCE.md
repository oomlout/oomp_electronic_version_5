# MDD DB107 and DB107S bridge-rectifier CAD review

MDD DB101–DB107 rev. 2024A2 p. 1 and DB101S–DB107S rev. 2024A4 p. 1 identify the exact 1 A, 1000 V DB107 and DB107S respectively. Both circuit diagrams explicitly identify **1 positive, 2 negative, 3 AC and 4 AC**. The earlier `1+, 2/3 AC, 4-` review note was incorrect. The approved symbol `Device:D_Bridge_+-AA` follows the manufacturer's numbering. The manufacturer marks the package's positive and negative terminals; check top/bottom orientation when mapping a future footprint.

DB107 uses through-hole DB leads; DB107S is the surface-mount DBS variant. They are not interchangeable footprint selections. DB107 needs verified hole positions, finished-hole fit and maximum-body courtyard. DB107S needs a compatible four-pad land pattern, lead contact limits, polarity orientation and maximum-body courtyard. Neither footprint is approved or linked to the independently approved symbols. Project fallback remains disabled.

Local sources: `parts_source/electronic_diode_bridge_rectifier_db_mdd_microdiode_semiconductor_db107/datasheet.pdf` and `parts_source/electronic_diode_bridge_rectifier_dbs_mdd_microdiode_semiconductor_db107s/datasheet.pdf`.
