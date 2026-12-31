"""Cylindrical package lighting and materials."""

import os
import time
from pathlib import Path
from helper.render.studio.scene import repair_nonfinite_pixels
from .working import radial_palette
from .sleeve import write_meshes


def render_scene(groups, lower, upper, recipe, studio, scratch, pixels, samples):
    import numpy as np
    import mitsuba as mi
    import drjit as dr
    # The scalar backend is a portable multithreaded fallback when LLVM is absent.
    backend = os.environ.get('OOMP_RENDER_BACKEND', 'auto')
    if backend not in ('auto', 'scalar'):
        raise ValueError('OOMP_RENDER_BACKEND must be auto or scalar')
    variant = 'llvm_ad_rgb' if backend == 'auto' and dr.has_backend(dr.JitBackend.LLVM) else 'scalar_rgb'
    mi.set_variant(variant)
    T = mi.ScalarTransform4f
    rgb = lambda value: {'type': 'rgb', 'value': value}
    bitmap = lambda name: {'type': 'bitmap', 'filename': str(scratch / name), 'raw': True, 'wrap_mode': 'repeat' if name == 'marking.png' else 'clamp'}
    materials = {
        'termination': {'type': 'principled', 'base_color': rgb([.61, .65, .70]),
                        'metallic': 1., 'roughness': .24, 'anisotropic': .22},
        'ceramic': {'type': 'roughplastic', 'diffuse_reflectance': rgb([.53, .50, .43]),
                    'alpha': .30, 'int_ior': 1.52},
        'pin_indicator': {'type': 'roughplastic', 'diffuse_reflectance': rgb([.48, .47, .44]),
                          'alpha': .4, 'int_ior': 1.48},
        'coating': {'type': 'blendbsdf', 'weight': bitmap('marking.png'),
                    'body': {'type': 'roughplastic', 'diffuse_reflectance': rgb([.016, .019, .024]),
                             'alpha': .30, 'int_ior': 1.48},
                    'ink': {'type': 'roughplastic', 'diffuse_reflectance': rgb([.65, .64, .59]),
                            'alpha': .38, 'int_ior': 1.45}},
    }
    if recipe.get('family') == 'axial_resistor':
        materials['coating'] = {'type': 'roughplastic',
            'diffuse_reflectance': {'type': 'bitmap', 'filename': str(scratch / 'axial_bands.png'),
                                    'raw': False, 'wrap_mode': 'clamp'},
            'alpha': .25, 'int_ior': 1.52}
    if recipe.get('family') == 'cement_power_resistor':
        materials['coating'] = {'type': 'blendbsdf', 'weight': bitmap('marking.png'),
            'body': {'type': 'roughplastic', 'diffuse_reflectance': rgb([.72, .71, .67]),
                     'alpha': .40, 'int_ior': 1.48},
            'ink': {'type': 'roughplastic', 'diffuse_reflectance': rgb([.025, .025, .022]),
                    'alpha': .45, 'int_ior': 1.48}}
    if recipe.get('family') == 'tantalum_capacitor':
        materials['coating'] = {'type': 'blendbsdf', 'weight': bitmap('marking.png'),
            'body': {'type': 'roughplastic', 'diffuse_reflectance': rgb([.72, .45, .055]),
                     'alpha': .30, 'int_ior': 1.48},
            'ink': {'type': 'roughplastic', 'diffuse_reflectance': rgb([.055, .037, .025]),
                    'alpha': .40, 'int_ior': 1.48}}
        materials['pin_indicator'] = {'type': 'roughplastic',
            'diffuse_reflectance': rgb([.53, .14, .055]), 'alpha': .35, 'int_ior': 1.48}
    if recipe.get('family') == 'aluminum_capacitor':
        materials['ceramic'] = {'type': 'roughplastic',
            'diffuse_reflectance': rgb([.018, .019, .021]), 'alpha': .34, 'int_ior': 1.48}
        materials['coating'] = {'type': 'blendbsdf', 'weight': bitmap('marking.png'),
            'body': {'type': 'principled', 'base_color': rgb([.61, .65, .70]),
                     'metallic': 1., 'roughness': .24, 'anisotropic': .22},
            'ink': {'type': 'roughplastic', 'diffuse_reflectance': rgb([.018, .019, .021]),
                    'alpha': .4, 'int_ior': 1.48}}
    if recipe.get('family') == 'radial_aluminum_capacitor':
        palette = radial_palette(recipe.get('radial_palette', 'black_white'))
        body = {'type': 'roughplastic', 'diffuse_reflectance': rgb(palette['body']),
                'alpha': .28, 'int_ior': 1.48}
        materials['sleeve_background'] = body
        materials['ceramic'] = {'type': 'roughplastic', 'diffuse_reflectance': rgb(palette['stripe_marks']),
                                'alpha': .28, 'int_ior': 1.48}
        materials['pin_indicator'] = {'type': 'roughplastic',
            'diffuse_reflectance': rgb(palette['stripe']), 'alpha': .35, 'int_ior': 1.48}
        materials['coating'] = {'type': 'blendbsdf', 'weight': bitmap('marking.png'),
            'body': body, 'ink': {'type': 'roughplastic',
            'diffuse_reflectance': rgb(palette['ink']), 'alpha': .4, 'int_ior': 1.48}}
    scale = write_meshes(groups, lower, upper, scratch)
    height = float((upper[2] - lower[2]) / scale)
    target = np.array([0., 0., height * .48])
    direction = np.array(studio['camera_direction'], dtype=float)
    direction /= np.linalg.norm(direction)
    transform = T().look_at(origin=target + direction * 5, target=target, up=[0, 0, 1])
    # Fit the projected model envelope, preserving room for its contact shadow.
    extent = (upper - lower) / scale
    bounds = np.array([[x, y, z] for x in [-extent[0]/2, extent[0]/2]
                       for y in [-extent[1]/2, extent[1]/2] for z in [0, height]])
    basis = np.asarray(transform.matrix)[:3, :3]
    span = np.ptp(bounds @ basis, axis=0)[:2].max()
    half = float(span / (2 * (1 - 2 * studio['framing_margin'])))
    scene = {
        'type': 'scene', 'integrator': {'type': 'path', 'max_depth': 8, 'hide_emitters': True},
        'sensor': {'type': 'orthographic', 'to_world': transform @ T().scale([half, half, 1]),
                   'sampler': {'type': 'independent', 'sample_count': samples},
                   'film': {'type': 'hdrfilm', 'width': pixels, 'height': pixels,
                            'pixel_format': 'rgb', 'rfilter': {'type': 'tent'}}},
        'floor': {'type': 'rectangle', 'to_world': T().translate([0, 0, -.0001]) @ T().scale([100, 100, 1]),
                  'bsdf': {'type': 'diffuse', 'reflectance': rgb(studio['floor_reflectance'])}},
        'environment': {'type': 'constant', 'radiance': rgb(studio['world_radiance'])},
    }
    disabled_bump = recipe.get('disable_bump_for', [])
    if not isinstance(disabled_bump, list) or set(disabled_bump) - set(groups):
        raise ValueError('Bump exclusions must name reviewed material roles in this model')
    for role in groups:
        material = materials[role]
        if role not in disabled_bump:
            material = {'type': 'bumpmap', 'texture': bitmap('grain.png'),
                        'scale': .00035 if role == 'termination' else .00018,
                        'material': material}
        scene[role] = {'type': 'obj', 'filename': str(scratch / f'{role}.obj'),
                       'face_normals': False, 'bsdf': material}
    for light in studio['lights']:
        scene[light['name']] = {
            'type': 'rectangle',
            'to_world': T().look_at(origin=light['position'], target=target, up=[0, 0, 1]) @ T().scale([*light['half_size'], 1]),
            'emitter': {'type': 'area', 'radiance': rgb(light['radiance'])}}
    started = time.perf_counter()
    linear = np.asarray(mi.render(mi.load_dict(scene), seed=studio['seed'], spp=samples))
    linear, repaired_pixels = repair_nonfinite_pixels(linear)
    linear = np.maximum(linear, 0) * studio['exposure']
    mapped = np.clip(linear * (2.51 * linear + .03) / (linear * (2.43 * linear + .59) + .14), 0, 1)
    srgb = np.where(mapped <= .0031308, 12.92 * mapped, 1.055 * mapped ** (1 / 2.4) - .055)
    import cv2
    pixels_rgb = np.rint(srgb * 255).astype('uint8')
    denoised = cv2.fastNlMeansDenoisingColored(
        cv2.cvtColor(pixels_rgb, cv2.COLOR_RGB2BGR), None,
        studio['denoise_strength'], studio['denoise_strength'], 7, 15)
    pixels_rgb = cv2.cvtColor(denoised, cv2.COLOR_BGR2RGB)
    def portable(value):
        if isinstance(value, dict):
            return {k: Path(v).name if k == 'filename' else portable(v) for k, v in value.items()}
        return value
    return pixels_rgb, {'variant': variant, 'seconds': round(time.perf_counter() - started, 2),
        'samples': samples, 'pixels': pixels, 'materials': portable(materials), 'normalized_unit_mm': scale,
        'tone_mapping': 'ACES fitted curve then sRGB; not Blender AgX',
        'nonfinite_pixels_repaired': repaired_pixels,
        'bump_disabled_roles': disabled_bump,
        'denoising': {'method': 'OpenCV non-local means', 'strength': studio['denoise_strength']}}
