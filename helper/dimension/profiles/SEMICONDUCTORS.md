# Semiconductor dimension profiles

Use [semis.py](semis.py) for packages in ranked groups 7, 11, 12, 13, 16, 17, 18 and 24. The catalogue router in [__init__.py](__init__.py) calls `build(group, part, d)`. The returned [Profile](model.py) holds mechanical geometry in millimetres for both drawing layouts. Artwork, copper, holes, solder paste and silkscreen are separate.

## Check one part without writing anything

Run from the repository root. This example reads the saved TI SOIC-14 source. Its nominal display body is 8.7 × 3.9. The mechanical drawing instead labels body length 8.55–8.75, span 5.80–6.20, seated height 1.75 maximum and six intervals of 1.27 between outer lead axes.

```python
from pathlib import Path

import yaml
from helper.dimension.profiles import resolve

part_id = "electronic_ic_logic_quad_bus_buffer_tri_state_soic_14_texas_instruments_sn74ahc125dr"
source = Path("parts_source") / part_id / "working.yaml"
part = yaml.safe_load(source.read_text(encoding="utf-8"))
drawing = resolve(part)
assert drawing is not None
print(drawing.labels, drawing.span, drawing.rows, drawing.sources)
```

The example still needs the normal identity and drawing pipeline to produce an identified sheet. Keep `bip_39_4_word_space` or all four `bip_39_4_word_array` words and `md5_6_alpha_upper` intact. Family geometry never edits identifiers.

## Resolver contract

- Use exact `manufacturer`, `part_number_manufacturer` including ordering suffix, `pins`, positive `dimensions_mm` and package taxonomy. The package is `taxonomy_5` for ICs, `taxonomy_3` for transistors and `taxonomy_4` for the listed diodes.
- A geometry hold, missing dimensions, an isolated 10 × 5 default, wrong package, wrong pin count or conflicting pitch leaves the part unresolved by this helper. Do not clear the hold to get a drawing.
- For repeated small-outline packages the verified sheet controls lead span, mould width, height and pin width limits. Explicitly named dimensions in `dimensions_mm`, `ic_dimensions_mm` and `transistor_dimensions_mm` must agree with the sheet. An exposed pad requires separate evidence.
- Historical `length` and `width` can follow different axes or include formed leads. Their presence alone never selects a series. Reading `pin_pitch` as the distance between adjacent projected axes can give 0.95 for a three-lead SOT. The paired lead axes are 1.90 apart in the verified DBZ and Nexperia SOT23 sheets.
- If the manufacturer supplies limits only, the drawing uses their midpoint to position features and prints the limits. A dimension labelled REF is derived. A rectangular height envelope gives the extent above the seat. It does not specify the mould contour, bend radius or solder-joint shape.

## Evidence and current reach

These figures count source records resolving to verified geometry at the time of the ranked review. They describe **potential coverage**. Only the review IDs selected by the coordinator are eligible for sample generation. All other records still require their normal rollout checks.

| Group | Verified / ranked | Input examples and boundaries |
| --- | ---: | --- |
| 7 · SOIC and TSSOP | 181 / 596 | TI D0008A, D0014A, DW0016A, DW0020A, PW0014A, PW0016A and PW0020A. Nexperia SOT108-1, SOT109-1, SOT163-1, SOT360-1, SOT402-1 and SOT403-1. Nuvoton ISD1932SYI has a separate wide 28-pin outline on p. 28. |
| 11 · SOT | 19 / 258 | Nexperia SOT753 and SOT23, TI DBV0005A and DBZ0003A, ROHM BD48K24G-TL and BD49K30G-TL SSOP3 p. 3. One upper lead for three pins, two outer upper leads for five. |
| 12 · Diodes | 5 / 154 | onsemi MM3Z case 477 p. 7, MBR0520LT1G case 425-04 p. 4 and 1N5817RLG case 59-10 p. 7. Cathode named in the view. DO-41 shows body limits with wire information in the table. |
| 13 · PDIP | 3 / 112 | TI LM386N-1/NOPB p. 33, SN7406N p. 20 and CD4017BE p. 18. Width is row spacing at the gauge plane. Seat limit and below-seat lead minimum are separate. The notch or dot is identified in text because dimensions for the index are absent. |
| 16 · TO | 3 / 164 | FQP30N06L p. 8, LM317TG p. 12 and IRFP4110PBF p. 8. Front, leads down. Use the case bore and top offset. End-to-end length is derived. Omit lead transitions and unmeasured recesses. |
| 17 · Quad leads | 2 / 33 | RA8875L3N pp. 173–174 and LPC2148FBD64 p. 40. Four centred banks. Lead offset measured from the outer span edge is derived. |
| 18 · Leadless and grid | 2 / 289 | STUSB4500QTR pp. 31–32, 24 contacts and exposed pad, bottom pin 1 lower left. Ambiq AMA3B1KK-KBR-B0 pp. 830–831, complete 9 × 9 bottom grid with A1 lower left. |
| 24 · Special | 2 / 46 | MMC5603NJ p. 17, complete 2 × 2 WLP with A1 upper right in bottom view. TSOP38238 p. 7, receiver body with lens. Optical axis is 8.25 minus 5.55 from the top. Leads excluded from the body view. |

### Finding the exact source

1. Look up `ORDERS[part_number_manufacturer]`. Read the source field. Each page number counts from the start of the local PDF, starting at one.
2. Open `parts_source/<id>/datasheet.pdf` or `config/zcode_part_details/<id>/datsheet.pdf`. The latter filename is the existing intake spelling. If `drawing.sources` contains `shared_source_id`, a sibling order has a copy of the same PDF.
3. For the repeated TI and Nexperia sheets, `ORDER_PAGES` records the page with the order or device type, mechanical outline page and saved PDF SHA-256 prefix for each listed variant. Nexperia often lists the device type without the reel suffix. Retain the complete catalogue order in the lookup. Use the digest to locate the document in the evidence index and verify the archived copy. Drawing generation performs no PDF reads.
4. Check the drawing revision and limits. The saved Nexperia SOT108-1 issue dated 2003-02-19 is keyed as `SOT108-1/03`. Its lead width is 0.36–0.49. The later version allows 0.31–0.51. The Nexperia SOT360-1 height maximum is 1.10, while the TI PW0020A maximum is 1.20. The 16-pin SOIC name covers both 3.9 and 7.5 body widths.
5. Recheck the source if its digest changes. Conflicting examples left out of the list include `74VHCT125PW,118` with catalogue maximum height 1.10 against 1.20 on the sheet, and `TLVH431AQDBZR` with an illustrative 1.20 against 1.12 maximum.

## Extending a series

1. Inspect the exact order variant, package drawing, pin numbering and underside orientation. Keep the mechanical page and the ordering page. Compare the full outline and revision before sharing an existing sheet, including lead width, standoff, height and any exposed pad.
2. For an identical two-bank sheet add one order record to the matching `ORDER_PAGES` entry. For a different revision add a distinct key to `DUAL_LIMITS`. Store the pairs for length, mould width, lead span and lead width, followed by maximum height and standoff limits. Record the correct pitch and pin count in the index. Handle asymmetric leads separately.
3. For a distinct outline add an exact `Spec` and explicit routing in `build`. Confirm which face each detail belongs to. A full grid needs evidence of every ball position. Never extrapolate through omitted balls, thermal pads or tabs.
4. Add an in-memory test for the intended combination and a conflicting input to [test_profiles_semis.py](../../../tests/test_profiles_semis.py). Check pitch span, seat datum, pin count and alignment using the actual maker page. Run `python -B -m pytest -q -p no:cacheprovider tests/test_profiles_semis.py`.
5. For visual review, use the coordinator's isolated allowlist only. Inspect focused and A4 views, identification, orientation, printed scale and dimension clearance. Leave catalogue publication to the rollout owner.
