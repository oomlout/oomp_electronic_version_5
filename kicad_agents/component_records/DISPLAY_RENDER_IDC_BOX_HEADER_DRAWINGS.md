# IDC box header drawing review

The four pending vertical IDC box headers have local supplier drawings and exact LCSC references in their source records. The drawings show two rows of square contacts, a centre key opening, a chamfered or bevelled shroud opening and a circuit-one triangle on the outer wall. The 2.54 mm drawings specify black PBT and gold-plated brass contacts. The 2 mm drawing shows black housings and gold-coloured contacts in its family photo. Use the drawing for the geometric features and treat the mould texture and triangle depth as illustrative.

| Catalogue reference | Contact count | Pitch and row spacing (mm) | Nominal housing length × max width × height (mm) | Lead projection (mm) | Key opening (mm) |
| --- | ---: | ---: | --- | ---: | ---: |
| [C5665](https://www.lcsc.com/product-detail/C5665.html) | 2 × 5 | 2.54 | 20.30 × 9.00 × 8.80 | 3.30–3.50 | 4.50 |
| [C3406](https://www.lcsc.com/product-detail/C3406.html) | 2 × 8 | 2.54 | 27.92 × 9.00 × 8.80 | 3.30–3.50 | 4.50 |
| [C3405](https://www.lcsc.com/product-detail/C3405.html) | 2 × 10 | 2.54 | 33.02 × 8.90 × 9.00 | 3.00 ± 0.20 | 4.50 |
| [C5661](https://www.lcsc.com/product-detail/C5661.html) | 2 × 5 | 2.00 | 17.30 × 5.50 × 5.70 | 2.80 | 4.00 |

The first two drawings use `n × 2.54 + 7.60` for housing length, where `n` is the number of contacts per row. The third gives explicit dimensions for each count. The first three drawings call out 0.64 mm square contacts and the 2 mm drawing calls out 0.50 mm. The drawings show a small housing standoff on the 2.54 mm variants. Use the appropriate height and lead projection for each source.

For C3405 the 8.80 mm shroud and 0.20 mm feet give the 9.00 mm housing envelope. The drawing gives 12.05 mm overall height including the leads, which places the lead ends 3.05 mm below the feet, within the lead-projection tolerance.

| Catalogue reference | Existing drawing SHA-256 |
| --- | --- |
| C5665 | `257e4a246b117a4af732b8dde8ed567105d14046ad2a1058e58a205cdcfec9c2` |
| C3406 | `ea32c1e95c0811b6731c95199424de56ade109a3e226ebcfb2bd12affbe4678b` |
| C3405 | `ce3f2a7666262e53fa9d4739e312256712b0c50f0d5c5b11ee67a205f7b23967` |
| C5661 | `cd85580a291258d4013bed5b68c7f39faa17b431c6fc9749feef9befc41a9646` |

The installed KiCad 2.54 mm vertical IDC STEP entries measure `9.10 × 20.36 × 12.10`, `9.10 × 27.98 × 12.10` and `9.10 × 33.06 × 12.10` mm with leads. The procedural family uses each nominal envelope and the circuit-one triangle shown in the drawings. The installed `Connector_IDC` library has direct 2.54 mm footprints for the three contact counts. The 2 mm drawing provides the exact 2.00 mm pad layout for C5661.
