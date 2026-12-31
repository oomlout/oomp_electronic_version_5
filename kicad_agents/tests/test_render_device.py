"""Render workers should select a compatible GPU without changing saved settings."""
from types import SimpleNamespace

import pytest

from kicad_agents import render_device


@pytest.mark.parametrize('available, expected', [
    (['CUDA','OPTIX'], 'OPTIX'), (['CUDA'], 'CUDA'), (['HIP'], 'HIP'),
    (['ONEAPI'], 'ONEAPI'), (['METAL'], 'METAL'), ([], 'CPU'),
])
def test_cycles_device_selection(available, expected, monkeypatch):
    monkeypatch.setenv('OOMP_RENDER_BACKEND', 'auto_cuda')
    scene = SimpleNamespace(cycles=SimpleNamespace(device='CPU'))
    devices = [SimpleNamespace(name=kind+' device', type=kind, use=True)
               for kind in [*available, 'CPU']]
    prefs = SimpleNamespace(devices=devices, refresh_devices=lambda: None)
    assert render_device.select_device(scene, prefs) == expected
    if available:
        assert [d.type for d in devices if d.use] == [expected]
        assert scene.cycles.device == 'GPU'
    else:
        assert scene.cycles.device == 'CPU'
    monkeypatch.setenv('OOMP_RENDER_BACKEND', 'scalar')
    assert render_device.select_device(scene, prefs) == scene.cycles.device == 'CPU'


def test_broken_backend_does_not_hide_another_gpu(monkeypatch):
    monkeypatch.delenv('OOMP_RENDER_BACKEND', raising=False)
    scene = SimpleNamespace(cycles=SimpleNamespace(device='CPU'))
    prefs = SimpleNamespace(devices=[SimpleNamespace(type='CUDA', name='Card')])

    def refresh():
        if prefs.compute_device_type == 'OPTIX':
            raise RuntimeError('OptiX unavailable')

    prefs.refresh_devices = refresh
    assert render_device.select_device(scene, prefs) == 'CUDA'
