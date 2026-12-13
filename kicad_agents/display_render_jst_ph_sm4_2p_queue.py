"""Prepare the drawing-based JST PH 2-position SMT display candidate."""
from pathlib import Path
import yaml
from kicad_agents.display_render import ROOT, digest

PART = 'electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_2_pin_jst_b2b_ph_sm4_tb'
MODEL = 'kicad_agents/display_model_jst_ph_sm4_top.py'
MODEL_SHA = 'bac3a7ad22e720b61abe4aae2f53734410bc32cbd5c4235d774b6f3d286d169e'
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_JST_PH_SMT_VERTICAL_2_6_RESEARCH.md')


def prepare(recipes):
    record = yaml.safe_load((ROOT / 'parts_source' / PART / 'working.yaml').read_bytes())
    drawing = ROOT / 'parts' / PART / 'data/datasheet.pdf'
    if (record.get('manufacturer') != 'JST' or record.get('part_number_manufacturer') != 'B2B-PH-SM4-TB'
        or (record.get('kicad') or {}).get('machine_solder') != 'Connector_JST:JST_PH_B2B-PH-SM4-TB_1x02-1MP_P2.00mm_Vertical'
        or digest(drawing) != '447624f4f2f7d37c58c1eaa7ee314ad757fe7aff48f6186491ef6f69fbc00b96'
        or digest(ROOT / MODEL) != MODEL_SHA):
        raise ValueError('Source, drawing or procedural model changed')
    return {
        'schema_version': 1, 'family': 'connector', 'package': 'jst_ph_sm4_top_2p',
        'represented_manufacturer': 'JST', 'represented_mpn': 'B2B-PH-SM4-TB',
        'model': {'relative_path': MODEL, 'sha256': MODEL_SHA,
                  'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL,
                  'copyright': 'Procedural model generated in this repository',
                  'license': 'Project source; procedural display geometry',
                  'expected_bounds_mm': [7.95, 7.0, 6.6], 'dimension_tolerance_mm': .015,
                  'required_roles': ['coating', 'termination']},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE.as_posix(), 'sha256': digest(ROOT / EVIDENCE),
                                 'document': 'JST PH SMT drawing page 4 and KiCad footprint',
                                 'source_record': f'parts_source/{PART}/working.yaml'},
                    'appearance_status': 'Moulded recess at circuit one. No printed ink shown.'},
        'disable_bump_for': ['coating', 'termination'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': ('Procedural JST PH two-position SMT illustration with ivory housing and tin-coloured contacts. '
                              'Overall size, pitch, mounting locations and circuit-one indication follow the drawing and KiCad footprint. '
                              'Cavity, wall thickness, terminal bends and reinforcement detail are illustrative.')}
