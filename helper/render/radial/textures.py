"""Radial sleeve and marking textures."""

import math
import numpy as np

from helper.render.studio.textures import find_font, digest


def create_textures(marking, text, bounds_mm, folder):
    """Planar top projection with a separately shaded ink mask and subtle microtexture."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    width, height = 1024, 512
    mask = Image.new('L', (width, height), 0)
    font_path = None
    if text:
        font_path = find_font(marking['font_file'])
        font = ImageFont.truetype(str(font_path), 350)
        box = ImageDraw.Draw(mask).multiline_textbbox((0, 0), text, font=font, align='center')
        left, top = math.floor(box[0]), math.floor(box[1])
        right, bottom = math.ceil(box[2]), math.ceil(box[3])
        glyph_width, text_height = right - left, bottom - top
        if glyph_width <= 0 or text_height <= 0:
            raise ValueError('Marking has no visible glyphs')
        character = marking.get('underline_character')
        if character is not None and (type(character) is not int or not 0 <= character < len(text)
                                      or '\n' in text or marking.get('underline', False)):
            raise ValueError('Character underline requires one valid index on a single line')
        underline = marking.get('underline', False) or character is not None
        if underline and '\n' in text:
            raise ValueError('Underlined marking must be a single line')
        gap = max(3, round(text_height * .10)) if underline else 0
        thickness = max(2, round(text_height * .045)) if underline else 0
        glyph = Image.new('L', (glyph_width, text_height + gap + thickness), 0)
        draw = ImageDraw.Draw(glyph)
        draw.multiline_text((-left, -top), text, fill=255, font=font, align='center')
        if underline:
            if character is None:
                x0, x1 = 0, glyph_width - 1
            else:
                offset = draw.textlength(text[:character], font=font)
                bbox = draw.textbbox((offset, 0), text[character], font=font)
                x0 = max(0, math.floor(bbox[0] - left))
                x1 = min(glyph_width - 1, math.ceil(bbox[2] - left) - 1)
                if x0 > x1:
                    raise ValueError('Character underline has no visible width')
            draw.rectangle((x0, text_height + gap, x1, glyph.height - 1), fill=255)
        rotation = marking.get('rotation_degrees', 0)
        if rotation not in (0, 90) or isinstance(rotation, bool):
            raise ValueError('Marking rotation must be 0 or 90 degrees')
        if rotation == 90:
            # Width follows physical Y, height follows X; compensate for the
            # rectangular bitmap and the different physical dimensions.
            along, across = marking['maximum_width_mm'], marking['maximum_height_mm']
            if along > bounds_mm[1] * .75 or across > bounds_mm[0] * .7:
                raise ValueError('Marking exceeds the reviewed central coating area')
            scale_mm = min(along / glyph.width, across / glyph.height)
            pixel_width = round(glyph.height * scale_mm * width / bounds_mm[0])
            pixel_height = round(glyph.width * scale_mm * height / bounds_mm[1])
            glyph = glyph.transpose(Image.Transpose.ROTATE_90).resize(
                (max(1, pixel_width), max(1, pixel_height)), Image.Resampling.LANCZOS)
        else:
            max_width = width * marking['maximum_width_mm'] / bounds_mm[0]
            max_height = height * marking['maximum_height_mm'] / bounds_mm[1]
            if max_width > width * .7 or max_height > height * .75:
                raise ValueError('Marking exceeds the reviewed central coating area')
            scale = min(max_width / glyph.width, max_height / glyph.height)
            glyph = glyph.resize((round(glyph.width * scale), round(glyph.height * scale)), Image.Resampling.LANCZOS)
        offset = marking.get('offset_x_mm', 0)
        if isinstance(offset, bool) or not isinstance(offset, (int, float)) or not math.isfinite(offset):
            raise ValueError('Marking offset must be a finite number of millimetres')
        x = (width - glyph.width) // 2 + round(offset * width / bounds_mm[0])
        y = (height - glyph.height) // 2
        if x < 0 or x + glyph.width > width or y < 0 or y + glyph.height > height:
            raise ValueError('Marking offset places text outside the package')
        mask.paste(glyph, (x, y))
    mask.save(folder / 'marking.png')
    rng = np.random.default_rng(19)
    noise = np.clip(rng.normal(127, 25, (512, 1024)), 0, 255).astype('uint8')
    Image.fromarray(noise).save(folder / 'grain.png')
    return {'file': font_path.name if font_path else None,
            'sha256': digest(font_path) if font_path else None, 'bitmap_size': [width, height]}


def create_radial_textures(marking, text, params, folder):
    """Fit illustrative text in physical units onto the curved sleeve mask."""
    from PIL import Image, ImageDraw, ImageFont
    width, height = 2048, 1024
    font_path = find_font(marking['font_file'])
    font = ImageFont.truetype(str(font_path), 350)
    probe = Image.new('L', (1, 1), 0)
    box = ImageDraw.Draw(probe).multiline_textbbox((0, 0), text, font=font, align='center')
    glyph = Image.new('L', (math.ceil(box[2] - box[0]), math.ceil(box[3] - box[1])), 0)
    if not text or glyph.width <= 0 or glyph.height <= 0:
        raise ValueError('Radial marking has no visible glyphs')
    ImageDraw.Draw(glyph).multiline_text((-box[0], -box[1]), text, fill=255, font=font, align='center')
    circumference = 2 * math.pi * params['radius']
    sleeve_height = params['upper_z'] - params['lower_z'] + params['extra_height']
    max_w, max_h = marking['maximum_width_mm'], marking['maximum_height_mm']
    if max_w <= 0 or max_h <= 0 or max_w > circumference * .4 or max_h > sleeve_height * .7:
        raise ValueError('Radial marking exceeds reviewed sleeve area')
    physical_scale = min(max_w / glyph.width, max_h / glyph.height)
    glyph = glyph.resize((max(1, round(glyph.width * physical_scale / circumference * width)),
                          max(1, round(glyph.height * physical_scale / sleeve_height * height))),
                         Image.Resampling.LANCZOS)
    mask = Image.new('L', (width, height), 0)
    mask.paste(glyph, ((width - glyph.width) // 2, (height - glyph.height) // 2))
    mask.save(folder / 'marking.png')
    rng = np.random.default_rng(19)
    noise = np.clip(rng.normal(127, 25, (512, 1024)), 0, 255).astype('uint8')
    Image.fromarray(noise).save(folder / 'grain.png')
    return {'file': font_path.name, 'sha256': digest(font_path), 'bitmap_size': [width, height]}
