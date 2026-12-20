"""Prepare an illustrative green-lens 0603 LED using a saved LCSC example."""
from kicad_agents import display_render_generic_smd_bar as family

_base_recipe = family.recipe


def green_tint_recipe(part):
    if part != 'electronic_led_0603_green_tint':
        raise ValueError('Select the generic green-tinted 0603 LED')
    candidate = _base_recipe(part)
    candidate['unlit_lens_linear_rgb'] = [.10, .42, .11]
    candidate['appearance_status'] = candidate['appearance_status'].replace(
        'The neutral grey tint is illustrative; the actual tint hue and darkness are unspecified.',
        'The illustrative green tint follows an LCSC green-lens example; '
        'the exact shade and construction vary among generic parts.')
    return candidate


if __name__ == '__main__':
    family.recipe = green_tint_recipe
    family.main()
