import pytest

from kicad_agents import display_render_package_pilots as pilots
from kicad_agents import display_render_probe as probe
from kicad_agents import display_render_connector_coverage as coverage
from kicad_agents import publish_reviewed_display as publication


@pytest.mark.parametrize('size,colour', pilots.LED_MODELS)
def test_tinted_leds_require_matching_source(size, colour):
    part = {'name_proper': f'LED {colour.title()} Tint {size}_MM', 'manufacturers': [],
            'kicad': {'machine_solder': f'LED_THT:LED_D{size}.0mm'},
            'dimensions_mm': dict(length=size, width=size)}
    recipe = pilots.led(part, (size, colour))
    assert recipe['model']['sha256'] == pilots.LED_MODELS[size, colour]
    assert set(recipe['model']['required_roles']) == {'ceramic', 'termination'}
    part['name_proper'] = f'LED {colour.title()} Clear {size}_MM'
    with pytest.raises(ValueError, match='lens'):
        pilots.led(part, (size, colour))


def test_probe_keeps_all_footprint_models_without_promoting_missing_files(tmp_path, monkeypatch):
    path = tmp_path / 'switch.kicad_mod'
    path.write_text('(footprint "sw" (model "${KICAD10_3DMODEL_DIR}/a.wrl" (rotate (xyz 90 0 0)))'
                    ' (model "${KICAD10_3DMODEL_DIR}/b.step"))')

    def locate(candidate):
        if candidate.name == 'b.step':
            raise FileNotFoundError()
        return tmp_path / candidate

    monkeypatch.setattr(probe, 'locate_model', locate)
    found = probe.footprint_models(path)
    assert [row['installed_step'] for row in found] == ['a.step', None]
    assert '90' in found[0]['placement'][0]


def test_publication_preserves_another_render(tmp_path, monkeypatch):
    part = 'electronic_example'
    target = tmp_path / 'parts' / part / 'data/display_render'
    target.mkdir(parents=True)
    (target / 'manifest.json').write_text('original')
    (tmp_path / 'manifest.json').write_text('different')
    monkeypatch.setattr(publication, 'ROOT', tmp_path)
    with pytest.raises(ValueError, match='already installed'):
        publication.install(part, tmp_path, {'artifacts': {}})
    assert (target / 'manifest.json').read_text() == 'original'


@pytest.mark.parametrize('family,construction,workflow', [
    ('jst_gh', 'housing', 'cable housing'), ('jst_ph', 'through_hole_right_angle', 'JST board connector'),
    ('header', 'crimp', 'crimp contact'), ('header', 'through_hole_right_angle_long_pin', 'angled header'),
    ('header_long', 'through_hole', 'extended header'), ('header_oobb', 'power', 'OOBB header'),
    ('terminal_block', 'free_hanging', 'free-hanging terminal'), ('rf_cable_assembly', '', 'RF cable assembly'),
    ('dc_power_jack', 'panel_mount', 'panel power jack'), ('dc_power_jack', 'right_angle', 'board power jack'),
])
def test_connector_routes_follow_physical_construction(family, construction, workflow):
    assert coverage.route(family, construction) == workflow
    assert workflow in coverage.RULES


def test_new_connector_family_is_visible_to_auditor():
    assert coverage.route('new_family', '') == 'unclassified'


@pytest.mark.parametrize('pixels,samples,repaired', [(600, 24, 0), (1400, 16, 0), (1400, 256, 1)])
def test_preview_and_nonfinite_output_are_refused_before_install(tmp_path, pixels, samples, repaired):
    recipe = {'output': {'pixels': 1400, 'samples': 256}}
    manifest = {'render': {'pixels': pixels, 'samples': samples, 'nonfinite_pixels_repaired': repaired}}
    with pytest.raises(ValueError, match='Preview settings or nonfinite'):
        publication.validate_images(tmp_path, manifest, recipe)
