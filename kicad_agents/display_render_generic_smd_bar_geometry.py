"""Display-only cathode bar for reviewed generic KiCad SMD LED packages.

The source model's existing orientation region is retained as body material;
the small green face is a catalogue convention on the underside, not a claim
about an orderable part. Pad 1 is at negative X in the checked footprints.
"""
import numpy as np

from kicad_agents import display_render


# Capture the original before an adapter installs ``load`` as a render hook.
_load_step = display_render.load_coloured_step


def load(path, model):
    if model.get('cathode_geometry_sha256') != display_render.digest(__file__):
        raise ValueError('Reviewed cathode geometry changed')
    groups, lower, upper, counts = _load_step(path, model)
    marker = groups['pin_indicator']
    body = groups['ceramic']
    vertices = np.asarray(marker['vertices'], dtype=float)
    if vertices.ndim != 2 or vertices.shape[1] != 3 or not len(vertices):
        raise ValueError('Expected the reviewed KiCad underside orientation region')
    extent = np.asarray(upper) - np.asarray(lower)
    if np.any(extent <= 0) or vertices[:, 2].max() > lower[2] + .1 * extent[2]:
        raise ValueError('Orientation region is not on the underside')

    # Keep the source geometry closed, but remove the old orientation colour.
    offset = len(body['vertices'])
    body['vertices'].extend(marker['vertices'])
    body['normals'].extend(marker['normals'])
    body['triangles'].extend(tuple(offset + index for index in face)
                             for face in marker['triangles'])

    x = lower[0] + .35 * extent[0]
    dx, dy = .045 * extent[0], .24 * extent[1]
    z = max(lower[2] + .00001, vertices[:, 2].min() - .00001)
    groups['pin_indicator'] = {
        'vertices': [(x-dx, -dy, z), (x+dx, -dy, z),
                     (x+dx, dy, z), (x-dx, dy, z)],
        'normals': [(0., 0., -1.)] * 4,
        'triangles': [(0, 2, 1), (0, 3, 2)],
    }
    counts = dict(counts, generic_cathode_bar=1)
    return groups, lower, upper, counts
