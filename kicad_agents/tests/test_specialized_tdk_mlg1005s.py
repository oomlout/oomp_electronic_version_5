from pathlib import Path

import pytest

from kicad_agents.specialized_render_dispatch import REGISTRY


def test_tdk_dispatch_is_limited_to_three_reviewed_parts():
    builder = REGISTRY['display_render_tdk_mlg1005s']
    output = Path('tmp/candidates/stage')
    for value in ('3_9', '68', '2_2'):
        part = f'electronic_inductor_0402_{value}_nano_henry'
        assert builder(part, output) == ['--part', part, '--output', str(output)]
    with pytest.raises(ValueError):
        builder('electronic_inductor_0402_4_7_nano_henry', output)
