"""Advertise existing, current display images without importing any CAD/render engine."""
import hashlib
import json
from pathlib import Path
import re
import copy
from kicad_agents.required_render_adapter import adapter_provenance_valid

ROOT = Path(__file__).resolve().parent

# Stock-ranked package and white-emission examples recorded on 2026-12-09.
# These examples use yellow encapsulant; they are not clear-lens matches.
WHITE_TINT_LCSC_EXAMPLES = {
    '0201': 'C52675959', '0402': 'C20613596', '0603': 'C965808',
    '0805': 'C965818', '1206': 'C965828',
}


def unmarked_visual_recipe(recipe):
    """Keep every image-affecting field; remove only part identity/evidence."""
    family = recipe.get('family')
    policy = recipe.get('marking', {}).get('policy')
    if (family, policy) not in {('chip_resistor', 'none'), ('chip_capacitor', 'unmarked_illustration'),
                                ('led', 'unmarked_illustration'), ('chip_inductor', 'unmarked_illustration')}:
        raise ValueError('Only reviewed unmarked chip or LED illustrations can share this image')
    if family == 'led':
        generic = re.fullmatch(r'generic_smd_(0201|0402|0603|0805|1206)', str(recipe.get('package', '')))
        if generic:
            size = generic.group(1)
            identity = re.fullmatch(r'generic (0201|0402|0603|0805|1206) (?:(blue|green|red|white|yellow) )?(clear|tint) LED',
                                    str(recipe.get('represented_mpn', '')))
            if (recipe.get('represented_manufacturer') != 'Unspecified' or not identity
                    or identity.group(1) != size
                    or recipe.get('unlit_lens_linear_rgb') !=
                    ([.32, .32, .32] if identity.group(3) == 'tint' else [.78, .78, .76])
                    or not recipe.get('model', {}).get('cathode_geometry_sha256')):
                raise ValueError('Only reviewed generic LED packages and lens treatments can share this image')
        else:
            reviewed_packages = {'0201_metric_0603': ('0201', ('blue', 'green', 'red', 'white', 'yellow')),
                             '0402_metric_1005Metric': ('0402', ('green', 'red', 'white', 'yellow')),
                             '0603_metric_1608Metric': ('0603', ('blue', 'green', 'red', 'white', 'yellow')),
                             '0805_metric_2012Metric': ('0805', ('blue', 'green', 'red', 'white', 'yellow')),
                             '1206_metric_3216Metric': ('1206', ('blue', 'green', 'red', 'white', 'yellow'))}
            specification = reviewed_packages.get(recipe.get('package'))
            if not specification or recipe.get('represented_manufacturer') != 'Unspecified':
                raise ValueError('Only reviewed unspecified-lens LED illustrations can share this image')
            size, colours = specification
            reviewed_leds = {f'generic {colour} {size} LED' for colour in colours}
            reviewed_leds.add(f'generic {size} LED, emission colour unspecified')
            if recipe.get('represented_mpn') not in reviewed_leds:
                raise ValueError('Only reviewed unspecified-lens LED illustrations can share this image')
    if family == 'chip_inductor':
        reviewed_inductors = {'CMI321609U2R2KT', 'CMI321609U4R7KT', 'CMI321609U5R6KT', 'CMI321609X100KT'}
        reviewed_generic = {'generic 0603 30 ohm', 'generic 0603 470 ohm', 'generic 0603 33 nano henry'}
        identity = (recipe.get('package'), recipe.get('represented_manufacturer'), recipe.get('represented_mpn'))
        valid = ((identity[0] == '1206_metric_3216' and identity[1] == 'Fenghua' and identity[2] in reviewed_inductors)
                 or (identity[0] == '0603_metric_1608' and identity[1] == 'Unspecified' and identity[2] in reviewed_generic))
        if not valid:
            raise ValueError('Only explicitly reviewed inductor illustrations can share this image')
    result = copy.deepcopy(recipe)
    for key in ('represented_manufacturer', 'represented_mpn', 'appearance_status'):
        result.pop(key, None)
    marking = result['marking']
    marking.pop('evidence', None)
    marking.pop('appearance_status', None)
    return result


def reused_image_valid(manifest, recipe, studio):
    reuse = manifest.get('reused_image')
    if reuse is None:
        return True
    if not isinstance(reuse, dict) or not re.fullmatch(r'electronic_[a-z0-9_]+', str(reuse.get('source_part', ''))):
        return False
    path = ROOT / 'parts' / reuse['source_part'] / 'data/display_render/manifest.json'
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != reuse.get('source_manifest_sha256'):
        return False
    try:
        source = json.loads(path.read_text(encoding='utf-8'))
        if (source.get('part_id') != reuse['source_part'] or source.get('reused_image') or source.get('composite')
            or source.get('studio') != studio or not renderer_source_available(source.get('renderer_source_sha256'))
            or source.get('renderer_source_sha256') != manifest.get('renderer_source_sha256')
            or unmarked_visual_recipe(source['recipe']) != unmarked_visual_recipe(recipe)
            or source.get('marking', {}).get('text') != ''
            or set(source.get('artifacts', {})) != {'render.png', 'preview.webp'}
            or source.get('artifacts') != manifest.get('artifacts')):
            return False
        if recipe.get('package', '').startswith('generic_smd_'):
            for key in ('adapter_sha256', 'material_adapter_sha256'):
                if not source.get('model', {}).get(key) or source['model'][key] != manifest.get('model', {}).get(key):
                    return False
        return all((path.parent / name).is_file() and hashlib.sha256((path.parent / name).read_bytes()).hexdigest() == details['sha256']
                   for name, details in source['artifacts'].items())
    except (KeyError, TypeError, ValueError, OSError):
        return False


def source_available(expected_hash, live_file):
    """Verify a source against the live file or an exact archive."""
    if not isinstance(expected_hash, str) or not re.fullmatch(r'[0-9a-f]{64}', expected_hash):
        return False
    candidates = [ROOT / live_file,
                  ROOT / 'source_file/display_render/renderer_versions' / (expected_hash + '.py')]
    return any(path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == expected_hash
               for path in candidates)


def _renderer_source(expected_hash):
    """Read reviewed renderer bytes without importing CAD or executing a recipe."""
    if not isinstance(expected_hash, str) or not re.fullmatch(r'[0-9a-f]{64}', expected_hash):
        return None
    for path in (ROOT / 'kicad_agents/display_render.py',
                 ROOT / 'kicad_agents/display_render_radial.py',
                 ROOT / 'source_file/display_render/renderer_versions' / (expected_hash + '.py')):
        if not path.is_file():
            continue
        source = path.read_bytes()
        if hashlib.sha256(source).hexdigest() != expected_hash:
            continue
        marker = b'\nRENDER_SOURCES = '
        if marker not in source:
            return source
        # Extract the literal JSON table without importing the archived script.
        try:
            block = source.split(marker, 1)[1].decode('utf-8')
            files, _ = json.JSONDecoder().raw_decode(block)
        except (ValueError, UnicodeError):
            return None
        if not isinstance(files, dict) or not files:
            return None
        for name, digest in files.items():
            if not re.fullmatch(r'helper/(?:three_d|render)/[a-z0-9_]+/[a-z0-9_]+\.py', name):
                return None
            if not source_available(digest, name):
                return None
        # Look for underline support in the pinned texture implementation.
        name = 'helper/render/studio/textures.py'
        if name in files:
            for candidate in (ROOT / name, ROOT / 'source_file/display_render/renderer_versions' / (files[name] + '.py')):
                if candidate.is_file():
                    contents = candidate.read_bytes()
                    if hashlib.sha256(contents).hexdigest() == files[name]:
                        return source + b'\n' + contents
        return source
    return None


def renderer_source_available(expected_hash):
    return _renderer_source(expected_hash) is not None


def renderer_supports_marking(expected_hash, marking):
    """Do not advertise underlines with a renderer that ignores them."""
    character = marking.get('underline_character') is not None
    prefix = marking.get('underline_prefix') is not None
    if not character and not prefix:
        return True
    source = _renderer_source(expected_hash) or b''
    for required, key in ((character, b'underline_character'), (prefix, b'underline_prefix')):
        if required and not (b"marking.get('" + key + b"')" in source or
                             b'marking.get("' + key + b'")' in source):
            return False
    return True


def composite_sources_valid(manifest, recipe, studio):
    details = manifest.get('composite')
    if details is None:
        return True
    if not isinstance(details, dict) or not source_available(
        details.get('compositor_source_sha256'), 'kicad_agents/display_render_composite.py'):
        return False
    if not isinstance(details.get('master_manifest'), str):
        return False
    path = (ROOT / details.get('master_manifest', '')).resolve()
    if (not path.is_relative_to((ROOT / 'source_file/display_render/masters').resolve())
        or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != details.get('master_manifest_sha256')):
        return False
    master = json.loads(path.read_text(encoding='utf-8'))
    inputs = master.get('inputs', {})
    if (inputs.get('model') != recipe.get('model') or inputs.get('family') != recipe.get('family')
        or inputs.get('disable_bump_for', []) != recipe.get('disable_bump_for', [])
        or inputs.get('studio') != studio or inputs.get('pixels') != 1400 or inputs.get('samples') != 256
        or inputs.get('renderer_sha256') != manifest.get('renderer_source_sha256')
        or not source_available(inputs.get('builder_sha256'), 'kicad_agents/display_render_composite.py')):
        return False
    if ('orientation_adapter_sha256' in inputs and not source_available(
        inputs['orientation_adapter_sha256'], 'kicad_agents/display_render_orientation.py')):
        return False
    if 'model_adapter_sha256' in inputs:
        if (manifest.get('model', {}).get('adapter_sha256') != inputs['model_adapter_sha256']
            or not source_available(inputs['model_adapter_sha256'],
                                    'kicad_agents/display_render_infineon_irfp4310z.py')):
            return False
    artifacts = master.get('artifacts', {})
    return set(artifacts) == {'body.png', 'ink.png'} and all(
        (path.parent/name).is_file() and (path.parent/name).stat().st_size == info.get('bytes')
        and hashlib.sha256((path.parent/name).read_bytes()).hexdigest() == info.get('sha256')
        for name, info in artifacts.items())


def apply_extras(extras_dict, recipes_override=None):
    from kicad_agents.display_render_studio import studio_for_recipe
    from kicad_agents.mat_render_action import current
    from kicad_agents.pinout_render_action import current as pinout_current
    recipes = json.loads((ROOT / 'source_file/display_render/recipes.json').read_text(encoding='utf-8'))
    if recipes_override:
        recipes.update(recipes_override)
    studio = json.loads((ROOT / 'source_file/display_render/studio.json').read_text(encoding='utf-8'))
    for part_id, recipe in recipes.items():
        if part_id not in extras_dict:
            continue
        extras_dict[part_id].pop('display_render', None)
        folder = ROOT / 'parts' / part_id / 'data/display_render'
        path = folder / 'manifest.json'
        if not path.is_file():
            continue
        manifest = json.loads(path.read_text(encoding='utf-8'))
        if recipes_override and part_id in recipes_override:
            settings = manifest.get('render', {})
            samples = settings.get('samples_per_master') if manifest.get('composite') else settings.get('samples')
            marking = recipe.get('marking', {})
            expected_text = '' if marking.get('policy') == 'none' else marking.get('text')
            if marking.get('policy') == 'avx_taj_illustrative':
                from helper.render.studio.markings import marking_text
                expected_text = marking_text(marking)
            if (settings.get('pixels') != recipe['output']['pixels'] or samples != recipe['output']['samples']
                or manifest.get('model', {}).get('sha256') != recipe['model']['sha256']
                or expected_text is None or manifest.get('marking', {}).get('text') != expected_text):
                continue
        recipe_hash = hashlib.sha256(json.dumps(recipe, sort_keys=True).encode()).hexdigest()
        expected_studio = studio_for_recipe(studio, recipe)
        if expected_studio is None:
            continue
        if (manifest.get('part_id') != part_id or manifest.get('recipe_sha256') != recipe_hash
            or manifest.get('studio') != expected_studio
            or not adapter_provenance_valid(recipe, manifest, source_available)
            or not renderer_source_available(manifest.get('renderer_source_sha256'))
            or not renderer_supports_marking(manifest.get('renderer_source_sha256'), recipe.get('marking', {}))
            or not composite_sources_valid(manifest, recipe, expected_studio)
            or not reused_image_valid(manifest, recipe, expected_studio)):
            continue
        evidence = recipe.get('marking', {}).get('evidence', {})
        evidence_file = (ROOT / evidence.get('file', '')).resolve()
        if (not evidence_file.is_relative_to(ROOT.resolve()) or not evidence_file.is_file()
            or hashlib.sha256(evidence_file.read_bytes()).hexdigest() != evidence.get('sha256')
            or manifest.get('marking', {}).get('evidence_sha256') != evidence.get('sha256')):
            continue
        files = manifest.get('artifacts', {})
        if set(files) != {'render.png', 'preview.webp'} or any(
            not (folder/name).is_file() or hashlib.sha256((folder/name).read_bytes()).hexdigest() != item['sha256']
            for name, item in files.items()
        ):
            continue
        description = recipe['appearance_status'] + ' ' + recipe['marking']['appearance_status']
        example = re.fullmatch(r'electronic_led_(0201|0402|0603|0805|1206)_white_tint', part_id)
        if example and recipe.get('package') == 'generic_smd_' + example.group(1):
            code = WHITE_TINT_LCSC_EXAMPLES[example.group(1)]
            description += (f' [LCSC example with yellow encapsulant](https://www.lcsc.com/product-detail/{code}.html)'
                            ' (stock-ranked search recorded 2026-12-09; actual generic parts vary).')
        if part_id == 'electronic_led_0603_green_tint' and recipe.get('package') == 'generic_smd_0603':
            description += (' [LCSC green-lens example](https://www.lcsc.com/product-detail/C7371905.html)'
                            ' (candidate in a stock-ranked search recorded 2026-12-09; actual generic parts vary).')
        if part_id == 'electronic_led_0603_clear' and recipe.get('package') == 'generic_smd_0603':
            description += (' [LCSC example with a clear lens](https://www.lcsc.com/product-detail/C2286.html)'
                            ' (red-emitting example from a stock-ranked search recorded 2026-12-09;'
                            ' generic emission colours and construction vary).')
        if manifest.get('composite') and not manifest['marking']['text']:
            description += ' Unmarked image derived from a shared path-traced package material pass.'
        elif manifest.get('composite'):
            description += (' Marking composited in linear light from shared path-traced material passes; '
                            'indirect reflections are approximate.')
        if manifest.get('reused_image'):
            description += ' Image reused from an identical unmarked package and material setup.'
        extras_dict[part_id]['display_render'] = {
            'image': 'data/display_render/render.png',
            'preview': 'data/display_render/preview.webp',
            'provenance': 'data/display_render/manifest.json',
            'marking': manifest['marking']['text'],
            'description': description,
            'model_credit': recipe['model']['copyright'],
            'model_source': recipe['model']['source_url'],
            'license': recipe['model']['license'],
        }
        if pinout_current(folder):
            extras_dict[part_id]['display_render'].update(
                pinout_image='data/display_render/pinout.png', pinout_preview='data/display_render/pinout_preview.webp')
        if current(folder):
            extras_dict[part_id]['display_render'].update(
                mat_image='data/display_render/mat.png', mat_preview='data/display_render/mat_preview.webp')
