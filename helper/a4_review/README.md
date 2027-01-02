# A4 engineering drawing review

[Open all four pages](samples/a4_review.pdf). Print landscape A4 at actual size. The calibration bar on the first page should measure 50 mm. The drawings are for review. Confirm dimensions, tolerances and clearance against the physical part and supplier drawing before cutting a panel.

| Page | Source and purpose |
| --- | --- |
| [1 · Guide](samples/a4_guide.svg) | The `project_base` starter plate at 4:1 demonstrates line weights, gaps and a print check. This local example uses that project's four-word phrase. |
| [2 · DC-022B](samples/dc_022b.svg) | [socket.py](socket.py) adapts the [existing barrel jack drawing](../mechanical/dc_022b/working.py) to paper. The 5:1 views follow Switch Electronics 210011 page 1. The listing supplies the round hole and 4 mm panel limit. The double-D is a nominal shaft envelope. The 17.8 × Ø10.0 drawing and 18.2 × Ø10.2 listing disagree. |
| [3 · 0603 resistor](samples/resistor_0603.svg) | [resistor.py](resistor.py) uses the UNI-ROYAL V.3 data for 0603WAF1001T5E, pages 3–4. The 100:1 views show the dimensions and indicative marking. Check each new supplier separately. |
| [4 · Labels](samples/drawer_labels.svg) | [build.py](build.py) uses the current [drawer-label layout](../label/layout.py) and both real templates at 1:1. |

The checked-in samples predate the identity change. New title blocks and both label sizes show four BIP39 words and six uppercase MD5 Alpha characters. Validate with `drawing_identity(part)`. Missing identifiers or conflicting stored values require review. For an older IC record with the exact historical lookup alias in both Alpha fields, the framework supplies the canonical printable code after verifying the full stored digest against the IC ID. Keep that lookup alias in `md5_6_alpha_legacy` on new records.

## Regenerate only the review

All paths start at the electronics project root. The proof uses the existing intake CadQuery environment, the reviewed KiCad STEP library, Inkscape on PATH, pypdf and Arial Narrow Bold. The guide SVG is a local copy of `helper/dimension/plate/examples/02_a4/preview.svg` from `project_base`. No sibling checkout is needed at runtime.

```powershell
python -B -m helper.a4_review.build
python -B -m pytest -q helper/a4_review/test_proofs.py helper/test_pilots.py
pdftoppm -scale-to 1240 -png helper/a4_review/samples/a4_review.pdf helper/a4_review/samples/proof
```

Inspect each PNG and the PDF at print size. [projection.py](projection.py) generates visible edges from the existing jack model and the hash-checked resistor STEP. Their pictorial views have independent scales and carry NTS. The proof builder writes only to `helper/a4_review/samples/`. It leaves the standalone artwork and catalogue directories in place.

## Rules for a new family after review

1. Use the barrel jack as the mechanical reference. Decide which orthographic views, mounting features, pin details and ratings are relevant. Confirm dimensions from the exact part's evidence. Mark missing dimensions and nominal features explicitly.
2. Use [helper/dimension/a4.py](../dimension/a4.py). The OOBB print guide in `oomlout_oobb_version_5/ASSEMBLY_INSTRUCTIONS_GUIDE.md` supplies the black-on-white style. The local [Oomlout artwork](../dimension/oomlout-LOGO-unshaded-vector.svg) has source SHA-256 `72918ba326599a1e6ae495ae4cabb51cc7a462035d35ee30de984229e30d9d67`. Use just its first three closed subpaths for the symbol.
3. Start with landscape 297 × 210 mm, 6 mm inset, 3 pt border and 1.1 pt internal rules. Reserve y = 170–204 mm for the title block. Allow space for dimensions, captions and arrows before calling `fit_scale`. Scale true geometry equally in both axes. Keep text, the frame and strokes in paper units. Use the smallest fitting ratio for all views sharing one scale.
4. Use 0.60 mm outlines, 0.35 mm details, 0.23 mm dimensions and 0.18 mm chain centre lines. Leave a 1.8 mm extension gap and a 1.6 mm overrun. Use `tangent_inset` for round parts. Check the small labels for collisions with the centre lines and arrows.
5. Derive both identifiers from the same record as the drawer label. Keep other repositories' identity conventions independent. Put evidence, restrictions and scale in the title block.
6. Keep the standalone drawing as a separate output. This pilot has no catalogue build hook. After sign-off, add a sibling A4 output through each applicable family helper, test both large and small parts and review exceptions before batch generation. Do not copy the two specific part dimensions to other models.
