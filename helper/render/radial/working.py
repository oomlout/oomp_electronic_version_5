"""Palettes for radial capacitor materials."""

PALETTES = {
    'black_white': {'body': [.016, .018, .022], 'ink': [.78, .79, .76],
                    'stripe': [.56, .57, .55], 'stripe_marks': [.016, .018, .022]},
    'black_gold': {'body': [.016, .018, .022], 'ink': [.66, .43, .11],
                   'stripe': [.55, .38, .13], 'stripe_marks': [.016, .018, .022]},
    'green_gold': {'body': [.012, .095, .035], 'ink': [.66, .43, .11],
                   'stripe': [.55, .38, .13], 'stripe_marks': [.012, .095, .035]},
}


def radial_palette(name):
    if name not in PALETTES:
        raise ValueError('Unreviewed radial display palette')
    return {key: value[:] for key, value in PALETTES[name].items()}



def action(palette):
    return radial_palette(palette)
