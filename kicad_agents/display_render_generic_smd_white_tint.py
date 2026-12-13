"""Stage and render generic white LEDs with an evidence-informed yellow tint.

The rendering adapter remains the generic SMD adapter; this wrapper changes
the hashed recipe, not the underlying KiCad geometry or renderer. The shade
is illustrative and does not claim a precise match to a named manufacturer.
"""
import re

from kicad_agents import display_render_generic_smd_bar as family

_base_recipe = family.recipe


def white_tint_recipe(part):
    if not re.fullmatch(r'electronic_led_(0201|0402|0603|0805|1206)_white_tint', part):
        raise ValueError('Select a generic white tinted LED of a reviewed size')
    candidate = _base_recipe(part)
    candidate['unlit_lens_linear_rgb'] = [.72, .53, .12]
    candidate['appearance_status'] = candidate['appearance_status'].replace(
        'The neutral grey tint is illustrative; the actual tint hue and darkness are unspecified.',
        'The illustrative yellow tint follows a stock-ranked LCSC white LED example; '
        'the exact shade and construction vary among generic parts.')
    return candidate


if __name__ == '__main__':
    family.recipe = white_tint_recipe
    family.main()
