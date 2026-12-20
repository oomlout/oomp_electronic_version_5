"""Radial can mesh preparation, top detail and sleeve UV coordinates."""

import math
import numpy as np


def straight_sleeve_triangles(vertices, triangles, center_xy, radius, lower_z, upper_z, tolerance=.05):
    """Select triangles wholly on the reviewed cylindrical straight sleeve."""
    v = np.asarray(vertices, dtype=float)
    tri = np.asarray(triangles, dtype=int)
    center = np.asarray(center_xy, dtype=float)
    if (v.ndim != 2 or v.shape[1] != 3 or tri.ndim != 2 or tri.shape[1] != 3
        or center.shape != (2,) or not np.isfinite(v).all() or not np.isfinite(center).all()
        or not np.isfinite([radius, lower_z, upper_z, tolerance]).all()
        or radius <= 0 or tolerance <= 0 or upper_z <= lower_z
        or tri.size == 0 or tri.min() < 0 or tri.max() >= len(v)):
        raise ValueError('Invalid reviewed sleeve geometry')
    points = v[tri]
    radii = np.linalg.norm(points[:, :, :2] - center, axis=2)
    on_cylinder = np.all(np.abs(radii - radius) <= tolerance, axis=1)
    in_height = np.all((points[:, :, 2] >= lower_z - 1e-6)
                       & (points[:, :, 2] <= upper_z + 1e-6), axis=1)
    return on_cylinder & in_height


def stretch_sleeve(vertices, normals, triangles, lower_z, upper_z, extra_height):
    """Lengthen the straight sleeve while preserving leads and end details.

    Triangles must not straddle either deformation boundary. This prevents a
    silently bent face; split/re-tessellate geometry where necessary. Normals
    are transformed using the local inverse transpose.
    """
    v = np.asarray(vertices, dtype=float)
    n = np.asarray(normals, dtype=float)
    tri = np.asarray(triangles, dtype=int)
    if (v.ndim != 2 or v.shape[1] != 3 or n.shape != v.shape or tri.ndim != 2
        or tri.shape[1] != 3 or not np.isfinite(v).all() or not np.isfinite(n).all()
        or not np.isfinite([lower_z, upper_z, extra_height]).all()
        or upper_z <= lower_z or extra_height < 0 or tri.size == 0
        or tri.min() < 0 or tri.max() >= len(v)):
        raise ValueError('Invalid reviewed radial mesh or deformation')
    zs = v[tri, 2]
    for boundary in (lower_z, upper_z):
        if np.any((zs.min(axis=1) < boundary - 1e-7) & (zs.max(axis=1) > boundary + 1e-7)):
            raise ValueError('Triangle crosses a sleeve deformation boundary')
    scale = 1 + extra_height / (upper_z - lower_z)
    out = v.copy()
    middle = (v[:, 2] > lower_z) & (v[:, 2] < upper_z)
    above = v[:, 2] >= upper_z
    out[middle, 2] = lower_z + (v[middle, 2] - lower_z) * scale
    out[above, 2] = v[above, 2] + extra_height
    # Boundary vertices can belong to a stretched face even when their
    # position lies exactly on the boundary. Use incident triangles to select
    # the inverse-transpose transform; reject ambiguous sloped shared normals.
    transformed = n.copy()
    centers = zs.mean(axis=1)
    used_middle = np.zeros(len(v), dtype=bool)
    used_outer = np.zeros(len(v), dtype=bool)
    np.logical_or.at(used_middle, tri.ravel(), np.repeat((centers > lower_z) & (centers < upper_z), 3))
    np.logical_or.at(used_outer, tri.ravel(), np.repeat((centers <= lower_z) | (centers >= upper_z), 3))
    if np.any(used_middle & used_outer & (np.abs(n[:, 2]) > 1e-7)):
        raise ValueError('Split shared sloped normals at deformation boundaries')
    transformed[used_middle, 2] /= scale
    lengths = np.linalg.norm(transformed, axis=1)
    if np.any(lengths <= 0) or not np.isfinite(lengths).all():
        raise ValueError('Invalid radial mesh normal')
    transformed /= lengths[:, None]
    return out, transformed


def sleeve_triangle_uv(vertices, triangles, center_xy, bottom_z, top_z, seam_angle=0.0):
    """Return per-corner cylindrical UVs with each triangle unwrapped at seam.

    The caller must assign the UVs only to reviewed sleeve surfaces and use a
    repeating texture. Per-corner UVs permit the same vertex on either side of
    the seam to carry different coordinates.
    """
    v = np.asarray(vertices, dtype=float)
    tri = np.asarray(triangles, dtype=int)
    center = np.asarray(center_xy, dtype=float)
    if (v.ndim != 2 or v.shape[1] != 3 or tri.ndim != 2 or tri.shape[1] != 3
        or center.shape != (2,) or not np.isfinite(v).all() or not np.isfinite(center).all()
        or not np.isfinite([bottom_z, top_z, seam_angle]).all() or top_z <= bottom_z
        or tri.size == 0 or tri.min() < 0 or tri.max() >= len(v)):
        raise ValueError('Invalid cylindrical mapping input')
    points = v[tri]
    radial = points[:, :, :2] - center
    if np.any(np.linalg.norm(radial, axis=2) < 1e-8):
        raise ValueError('Cylindrical mapping is undefined on the axis')
    u = np.mod((np.arctan2(radial[:, :, 1], radial[:, :, 0]) - seam_angle) / (2 * np.pi), 1.0)
    crossing = np.ptp(u, axis=1) > .5
    u[crossing] += (u[crossing] < .5)
    if np.any(np.ptp(u, axis=1) > .5 + 1e-7):
        raise ValueError('Triangle spans too much of the cylinder')
    height = (points[:, :, 2] - bottom_z) / (top_z - bottom_z)
    if np.any(height < -1e-6) or np.any(height > 1 + 1e-6):
        raise ValueError('Sleeve UV extends beyond reviewed height')
    return np.stack((u, height), axis=2)



def write_meshes(groups, lower, upper, folder):
    scale = float(max(upper - lower))
    origin = (lower + upper) / 2
    origin[2] = lower[2]
    for role, group in groups.items():
        world = np.asarray(group['vertices'], dtype=float)
        points = (world - origin) / scale
        triangles = np.asarray(group['triangles'], dtype=int)
        radial = group.get('radial_uv')
        if radial:
            triangle_uv = sleeve_triangle_uv(world, triangles, radial['center_xy'],
                radial['bottom_z'], radial['top_z'], radial['seam_angle'])
        else:
            uvs = (world[:, :2] - lower[:2]) / (upper[:2] - lower[:2])
        with (folder / f'{role}.obj').open('w', encoding='ascii') as file:
            for v in points:
                file.write('v ' + ' '.join(f'{x:.8f}' for x in v) + '\n')
            if radial:
                for uv in triangle_uv.reshape(-1, 2):
                    file.write(f'vt {uv[0]:.8f} {uv[1]:.8f}\n')
            else:
                for uv in uvs:
                    file.write(f'vt {uv[0]:.8f} {uv[1]:.8f}\n')
            for normal in group['normals']:
                file.write('vn ' + ' '.join(f'{x:.8f}' for x in normal) + '\n')
            for index, triangle in enumerate(triangles):
                if radial:
                    file.write('f ' + ' '.join(f'{v+1}/{index*3+j+1}/{v+1}' for j, v in enumerate(triangle)) + '\n')
                else:
                    file.write('f ' + ' '.join(f'{v+1}/{v+1}/{v+1}' for v in triangle) + '\n')
    return scale


def replace_grooved_top(group, *, center_xy, radius, cutoff_z, disk_z, segments=128):
    """Replace only disconnected, entirely-above-cutoff metal triangles.

    Other metal geometry, including both leads, is preserved. A crossing
    triangle rejects the operation instead of silently cutting an unknown part.
    The resulting group keeps unreferenced original vertices, which do not
    appear in the render and avoid altering preserved triangle indices.
    """
    vertices = np.asarray(group['vertices'], dtype=float)
    normals = np.asarray(group['normals'], dtype=float)
    triangles = np.asarray(group['triangles'], dtype=int)
    center = np.asarray(center_xy, dtype=float)
    if (vertices.ndim != 2 or vertices.shape[1] != 3 or normals.shape != vertices.shape
        or triangles.ndim != 2 or triangles.shape[1] != 3 or triangles.size == 0
        or triangles.min() < 0 or triangles.max() >= len(vertices)
        or center.shape != (2,) or not np.isfinite(vertices).all()
        or not np.isfinite(normals).all() or not np.isfinite(center).all()
        or not np.isfinite([radius, cutoff_z, disk_z]).all()
        or radius <= 0 or disk_z <= cutoff_z or not isinstance(segments, int) or segments < 16):
        raise ValueError('Invalid reviewed flat top geometry')
    z = vertices[triangles, 2]
    below, above = z.min(axis=1), z.max(axis=1)
    if np.any((below < cutoff_z) & (above >= cutoff_z)):
        raise ValueError('A metal triangle crosses the top cutoff')
    removed = below >= cutoff_z
    if not removed.any() or removed.all():
        raise ValueError('Expected separate top and lead geometry')
    top_points = vertices[triangles[removed].ravel()]
    if np.any(np.linalg.norm(top_points[:, :2] - center, axis=1) > radius + 0.002):
        raise ValueError('Metal above cutoff exceeds reviewed top radius')
    angle = np.arange(segments) * (2 * np.pi / segments)
    ring = np.column_stack((center[0] + radius*np.cos(angle),
                            center[1] + radius*np.sin(angle),
                            np.full(segments, disk_z)))
    start = len(vertices)
    vertices = np.vstack((vertices, [[center[0], center[1], disk_z]], ring))
    normals = np.vstack((normals, np.tile([0., 0., 1.], (segments + 1, 1))))
    fan = np.array([(start, start+1+i, start+1+(i+1)%segments)
                    for i in range(segments)], dtype=int)
    return {'vertices': vertices.tolist(), 'normals': normals.tolist(),
            'triangles': np.vstack((triangles[~removed], fan)).tolist()}


def prepare_radial(groups, lower, upper, recipe, studio):
    """Stretch a reviewed sleeve and isolate its cylindrical printing face."""
    params = recipe['model']['radial_stretch']
    if 'flat_top' in recipe['model']:
        groups['termination'] = replace_grooved_top(groups['termination'], **recipe['model']['flat_top'])
    center, radius = params['center_xy'], params['radius']
    start, end, extra = params['lower_z'], params['upper_z'], params['extra_height']
    original = groups['coating']
    selected = straight_sleeve_triangles(original['vertices'], original['triangles'],
        center, radius, start, end, params['tolerance'])
    if not selected.any() or selected.all():
        raise ValueError('Expected distinct straight sleeve and end geometry')
    for group in groups.values():
        vertices, normals = stretch_sleeve(group['vertices'], group['normals'],
            group['triangles'], start, end, extra)
        group['vertices'], group['normals'] = vertices.tolist(), normals.tolist()
    original = groups['coating']
    triangles = np.asarray(original['triangles'], dtype=int)
    groups['sleeve_background'] = {'vertices': original['vertices'],
        'normals': original['normals'], 'triangles': triangles[~selected].tolist()}
    original['triangles'] = triangles[selected].tolist()
    direction = studio['camera_direction']
    original['radial_uv'] = {'center_xy': center, 'bottom_z': start,
        'top_z': end + extra, 'seam_angle': math.atan2(direction[1], direction[0]) - math.pi}
    return groups, np.asarray(lower, dtype=float), np.asarray(upper, dtype=float) + [0, 0, extra]
