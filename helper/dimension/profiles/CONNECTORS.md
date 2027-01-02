# Mechanical connector profiles

[connectors.py](connectors.py) selects a drawing only after checking manufacturer, order code, variant, taxonomy and mechanical dimensions. The unbranded long header requires a specific drawing reference and complete post data. The router retains geometry holds. Unsupported records return no new profile. Never copy the nearest pitch, colour or circuit count to make a rule match.

The two views share a horizontal datum. Dimensions are in millimetres. For a centred row the pitch span is A = (N − 1) × pitch. The first centre is (B − A) / 2 from the left edge of a body of length B. Terminal blocks add the left interlock separately. The views show axes where only contact pitch is known. There is no implied cavity width or PCB drill diameter. Reference dimensions carry REF. An unqualified value is nominal unless the source states a limit. Use the linked manufacturer drawing for manufacturing tolerances and any omitted features.

## 6 · Headers

| Evidence | Permitted use |
|---|---|
| [Samtec FTSH revision BY](../../../config/zcode_part_details/electronic_connector_header_1_27_mm_pitch_through_hole_dual_row_10_pin_samtec_ftsh_105_01_l_d/datsheet.pdf), PDF p.1 figure 1 and tables 1–2 | FTSH-105-01-L-D only. Two rows of five. The 3.05 post, 2.51 insulator and 2.30 tail give a 7.86 stack. The 0.406 square post is a reference. No key, mould relief or terminal bevel is inferred. |
| [HOAUC HYC-1812011115](../../../parts_source/electronic_connector_header_long_2_54_mm_pitch_through_hole_40_pin/datasheet.pdf), p.1 tables A/B and PA/PC | Generic long straight headers with 1–40 posts, carrier depth 2.50 and overall post 15.00. The stored width is the post length. Plan shows the carrier. This family reference does not establish an exact order code. |

Keep female, angled, keyed, OOBB and other generic header variants separate. A single post has no pitch span dimension.

## 8 · Board connectors

| Saved series document | Order and dimensions |
|---|---|
| [JST PH](../../../parts_source/electronic_connector_jst_ph_2_mm_pitch_housing_10_pin_white_jst_phr_10/datasheet.pdf) p.3 | BnB-PH-K-S and SnB-PH-K-S with 2–16 circuits. B = A + 3.90. Top entry depth × height is 4.50 × 6.00. Side entry is 7.60 × 4.80. Tails are 3.40 REF below the seat. |
| [JST PH](../../../parts_source/electronic_connector_jst_ph_2_mm_pitch_housing_10_pin_white_jst_phr_10/datasheet.pdf) p.4 | BnB-PH-SM4-TB with 2–16 circuits has B = A + 5.95 and body 5.00 × 6.60. SnB-PH-SM4-TB covers 2–15 only. B = A + 5.90 and height is 5.50. The side entry shoulder and toe give 6.00 + 2.60 REF. Show that extension dashed because the lower ledge size is unspecified. |
| [JST SH](../../../parts_source/electronic_connector_jst_sh_1_mm_pitch_crimp_1_pin_socket_28_to_32_awg_tin_jst_ssh_003t_p0_2_h/datasheet.pdf) p.3 | BMnnB-SRSS-TB supports 02–16. SMnnB-SRSS-TB supports 02–15 and 20. B = A + 3.00. Body depth × height is 2.90 × 4.25 for top entry, reversed for side entry. The 0.70 tail and 0.05 offset are separate. |
| [JST XH](../../../parts_source/electronic_connector_jst_xh_10_mm_pitch_housing_2_pin_white_plugged_cavities_jst_xhp_2_10_0_u/datasheet.pdf) pp.2 and 5 | BnB-XH-A with 2–16 or 20 contacts, and SnB-XH-A with 2–16. B = A + 4.90. Body depth × height is 5.75 × 7.00 and 11.50 × 6.10 REF respectively. Row offset is 2.35 REF or 9.20 from the front. The -AM boss and -A-1 row need independent rules. |

Two known legacy PH footprint outlines differ from the manufacturer's mechanical dimensions. Accept them only when the exact KiCad F.Fab document prefix matches. Through-hole top entry has 0.41 added on both axes. Surface mount side entry has a 7.60 footprint depth. Never draw those footprint dimensions in place of the mechanical dimensions.

The SH table gives natural ivory. Hold the two black four-position records that share those order strings pending confirmation. The [SM06B-GHS-TB reference](../../../config/zcode_part_details/electronic_connector_jst_gh_1_25_mm_pitch_surface_mount_right_angle_6_pin_jst_sm06b_ghs_tb_lf_sn/datsheet.pdf) p.2 gives 4.05 + 0.80, which disagrees with stored width 4.95. Do not reuse the top-entry depth. Other manufacturers using JST-compatible connectors need their own evidence.

## 9 · Terminal blocks

* [4UCON 19710](../../../parts_source/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_16_pin_green_4ucon_technology_19710/datasheet.pdf) and individual drawings 19711–19718, revision B0 sheet 1, have the same dimensioned geometry. Each order maps to 16–24 contacts in sequence. The plug-in interlock adds 0.40 to the left of N × 3.50. The 0.90 × 0.50 tails extend 3.50. The square 1.60 entry has no vertical centre dimension. Show its size in the table only. Keep the smaller undrawn codes pending.
* [Tyco BUCHANAN 1308389](../../../parts_source/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_te_connectivity_1776275_2/datasheet.pdf), printed p.96, saved PDF p.1. For 1776275-2 the 7.00 body plus 0.50 left interlock gives a 7.50 overall length. The two Ø2.00 entries sit 2.10 above the seat. Leads are Ø0.90 and extend 4.20. Neither family's screw diameter is dimensioned. Use centre lines.

## 19 · Housings and crimp contacts

The housing views locate active cavity axes. Retention shoulders, latches, throats and tapers require their own section dimensions. There is no mating PCB pattern in these views.

| Saved source | Supported versions |
|---|---|
| [Harwin M20-106XX00 issue 8](../../../parts_source/electronic_connector_header_2_54_mm_pitch_housing_10_pin_black_harwin_m20_1061000/datasheet.pdf), sheet 2, PDF p.1 | 01–10 and 12. Count 11 is explicitly obsolete. B = N × 2.54 + 0.20 ±0.30. Mating post length is 5.50–6.30. |
| [Harwin M20-11800XX issue 13](../../../parts_source/electronic_connector_header_2_54_mm_pitch_crimp_1_pin_socket_22_to_30_awg_gold_harwin_m20_1180042/datasheet.pdf), sheet 2, PDF p.1 | 42 gold and 46 tin. Use 11.70 nominal length. Keep 12.04 REF separate. Draw the X and Z end envelopes only. Section Y has no dimensioned longitudinal position. |
| [JST PH](../../../parts_source/electronic_connector_jst_ph_2_mm_pitch_housing_10_pin_white_jst_phr_10/datasheet.pdf) p.3 | PHR-2 through PHR-16. B = A + 3.80. |
| [JST GH](../../../parts_source/electronic_connector_jst_gh_1_25_mm_pitch_housing_10_pin_white_jst_ghr_10v_s/datasheet.pdf) p.3 | GHR-02V-S through GHR-15V-S. B = A + 2.50. |
| [JST SH](../../../parts_source/electronic_connector_jst_sh_1_mm_pitch_crimp_1_pin_socket_28_to_32_awg_tin_jst_ssh_003t_p0_2_h/datasheet.pdf) p.2 | SHR-nnV-S with 02–15 circuits has B = A + 2.00. The -B version with protrusions supports 02–16 and 20, with B = A + 4.00. |
| [JST XH](../../../parts_source/electronic_connector_jst_xh_10_mm_pitch_housing_2_pin_white_plugged_cavities_jst_xhp_2_10_0_u/datasheet.pdf) p.4 | XHP-1 through XHP-16 and XHP-20. B = A + 4.80. Depth is 7.50 + 0.25. The plugged XHP-2(10.0)-U and XHP-6(5.0)-U have active pitches of 10 and 5 respectively. |

Leave JST loose contacts to separate rules. PH p.2, SH p.2, XH p.3 and GH p.2 show differing sections. A crimp section height cannot stand in for the entire terminal or locking lance.

## 21 · Other interfaces

* [Same Sky PJ-102A](../../../config/zcode_part_details/electronic_connector_dc_power_jack_through_hole_right_angle_same_sky_pj_102a/datsheet.pdf) p.2, 03/11/25. Align the plan with the mating face. The 9.00 housing excludes tabs. The Ø6.40 mouth and Ø2.00 centre pin share an axis 6.50 ±0.10 above the seat. The nominal plug diameter and bore diameter differ.
* [Molex 2005281000-SD revision C](../../../config/zcode_part_details/electronic_connector_fpc_1_mm_pitch_surface_mount_15_pin_right_angle_bottom_contact_flip_lock_molex_200528_0150/datsheet.pdf), sheet 2, PDF p.5. Only order 200528-0150, bottom-contact flip lock. The housing measures 20.20 ±0.20 across. Width with fitting nails is excluded. The closed depth 5.25 REF excludes the toe. Record open height separately. No assumptions transfer to other FPC or USB connectors.

## Extending and checking

1. Follow the source record's shared PDF pointer or local order folder. Confirm order suffix, colour, circuit count, mounting direction and drawing page. Check for gaps in each column of the order table.
2. Compare mechanical measures against the record. Only replace a known footprint outline when the exact document and its dimensions match. Leave unresolved records unchanged.
3. Add a narrowly scoped branch in [connectors.py](connectors.py) and a passing and failing fixture in [test_profiles_connectors.py](../../../tests/test_profiles_connectors.py). Include the actual drawing reference and omitted details. Run `python -B -m unittest discover -s tests -p test_profiles_connectors.py` from the repository root. This checks in-memory geometry without writing drawings.
4. Review explicitly allowed examples in temporary output. Check the same centres, orientation, identification and body dimensions on focused and A4 sheets. Keep full production generation separate.
