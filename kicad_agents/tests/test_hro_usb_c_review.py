from working_oomp_populate_kicad import add_kicad_details


def test_hro_usb_c_fit_is_guarded_during_regeneration():
    part = {
        'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
        'taxonomy_14': 'korean_hroparts_elec', 'taxonomy_15': 'typec31m12',
        'part_number_manufacturer': 'TYPE-C-31-M-12',
    }
    add_kicad_details(part)
    assert 'rear shell slots' in part['kicad_review_blocked']
