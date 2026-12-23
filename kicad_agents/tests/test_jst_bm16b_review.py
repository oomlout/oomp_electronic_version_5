from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_lcsc_extra import rejection_reason
from working_oomp_populate_lcsc_research_data import LCSC_RESEARCH


def test_sh_connector_is_guarded_and_ghds_search_is_rejected():
    key = 'electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_16_pin_jst_bm16b_srss_tb'
    part = {
        'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
        'taxonomy_14': 'jst', 'taxonomy_15': 'bm16b_srss_tb',
        'part_number_manufacturer': 'BM16B-SRSS-TB',
    }
    add_kicad_details(part)
    assert '16-contact SH' in part['kicad_review_blocked']
    assert '1.25 mm' in rejection_reason(part, LCSC_RESEARCH[key])
    # The search result remains rejected even if purchasing identity has not
    # yet been populated when the supplier merge runs.
    assert rejection_reason({}, LCSC_RESEARCH[key])
