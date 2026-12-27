import json
from pathlib import Path
from unittest.mock import patch

import pytest
import yaml

from kicad_agents import publish_display_render


@pytest.mark.parametrize('explicit', [False, True])
def test_publish_derived_recipe_does_not_bypass_explicit_recipe(tmp_path, explicit):
    part_id = 'electronic_test_component'
    source = tmp_path / 'parts_source' / part_id / 'working.yaml'
    definition = tmp_path / 'config/zcode_part_details' / part_id / 'working.yaml'
    report = tmp_path / 'parts' / part_id / 'data/intake_assets.yaml'
    recipes = tmp_path / 'source_file/display_render/recipes.json'
    for path in (source, definition, report, recipes):
        path.parent.mkdir(parents=True, exist_ok=True)
    source.write_text('{}', encoding='utf-8')
    definition.write_text('{}', encoding='utf-8')
    report.write_text('{}', encoding='utf-8')
    recipes.write_text(json.dumps({part_id: {}} if explicit else {}), encoding='utf-8')

    def validate(parts, recipes_override=None):
        if recipes_override:
            parts[part_id]['display_render'] = {'image': 'verified.png'}

    with patch.object(publish_display_render, 'ROOT', tmp_path), \
         patch.object(publish_display_render.os, 'chdir'), \
         patch.object(publish_display_render, 'apply_extras', side_effect=validate), \
         patch('zcode_part_details.read_definition', return_value={'package_marking': { 'text': 'X' }}), \
         patch('kicad_agents.intake_render.intake_recipe', return_value={'recipe': 'derived'}) as derive, \
         patch('working_oomp.main'), \
         patch('kicad_agents.readme_action.regenerate_readmes'), \
         patch('kicad_agents.web_manifest_action.build_web_manifest'):
        if explicit:
            with pytest.raises(ValueError, match='outdated'):
                publish_display_render.publish(part_id)
            derive.assert_not_called()
            assert yaml.safe_load(source.read_text(encoding='utf-8')) == {}
        else:
            publish_display_render.publish(part_id)
            derive.assert_called_once()
            assert yaml.safe_load(source.read_text(encoding='utf-8'))['display_render']['image'] == 'verified.png'
