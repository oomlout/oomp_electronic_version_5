from pathlib import Path
from types import SimpleNamespace

import pytest

from kicad_agents import intake_render, publish_reviewed_display


def test_uncached_led_dispatch_and_preserve_on_bad_recipe(tmp_path, monkeypatch):
    folder = tmp_path / 'display_render'
    folder.mkdir()
    (folder / 'render.png').write_text('old')
    calls = []
    valid = {'staged': True}

    def validate(part, target, queue):
        calls.append((part, target, queue))
        if target == folder and not (target / 'manifest.json').exists():
            raise ValueError('stale bundle')
        if target != folder and not valid['staged']:
            raise ValueError('recipe mismatch')

    def render(command, **kwargs):
        assert command[1:3] == ['-m', 'kicad_agents.display_render_sk6805_ec15']
        assert command[3] == '--output' and len(command) == 5
        target = Path(command[4])
        assert not list(target.iterdir())
        for name in ('render.png', 'preview.webp', 'manifest.json'):
            (target / name).write_text('new')
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr(publish_reviewed_display, 'validate', validate)
    monkeypatch.setattr(intake_render.subprocess, 'run', render)
    part = 'electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15'
    valid['staged'] = False
    with pytest.raises(ValueError, match='recipe mismatch'):
        intake_render._reviewed_led_bundle(part, folder, 'display_render_sk6805_ec15')
    assert (folder / 'render.png').read_text() == 'old'
    valid['staged'] = True
    intake_render._reviewed_led_bundle(part, folder, 'display_render_sk6805_ec15')
    assert (folder / 'render.png').read_text() == 'new'
    assert all(call[2] == 'display_render_sk6805_ec15_queue' for call in calls)
