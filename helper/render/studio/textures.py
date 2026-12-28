"""Surface markings, typefaces and axial resistor bands."""

import hashlib
import math
import os
from pathlib import Path


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def find_font(filename):
    configured = os.environ.get('OOMP_MARKING_FONT')
    candidates = [Path(configured)] if configured else [
        Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts' / filename,
        Path(os.environ.get('LOCALAPPDATA', '')) / 'Microsoft/Windows/Fonts' / filename,
    ]
    for path in candidates:
        if path.is_file():
            return path
    raise FileNotFoundError('Marking font not found. Set OOMP_MARKING_FONT explicitly; do not silently substitute.')


def marking_regions(marking, text, bounds_mm):
    """Check disjoint top-view text boxes. Model +Y points toward the top of the mask."""
    if (not text or any(marking.get(k) for k in ('rotation_degrees', 'offset_x_mm', 'offset_y_mm',
                                                  'underline', 'underline_prefix'))
            or marking.get('underline_character') is not None):
        raise ValueError('Positioned legends require plain upright text')
    boxes, labels = [], []
    for label, x, y, w, h in marking['text_regions_mm']:
        if (not isinstance(label, str) or not label.strip() or '\n' in label
                or not all(type(v) in (float, int) and math.isfinite(v) for v in (x, y, w, h))
                or not 0 < w <= marking['maximum_width_mm'] or not 0 < h <= marking['maximum_height_mm']
                or 2*abs(x)+w > bounds_mm[0] or 2*abs(y)+h > bounds_mm[1]):
            raise ValueError('Invalid marking region')
        if any(2*abs(x-u) < w+a and 2*abs(y-v) < h+b for u, v, a, b in boxes):
            raise ValueError('Overlapping marking regions')
        boxes.append((x, y, w, h))
        labels.append(label)
    if ''.join(labels) != text.replace('\n', ''):
        raise ValueError('Marking regions must reproduce the reviewed literal')
    return list(zip(labels, boxes))


def draw_regions(mask, font, marking, text, bounds_mm):
    from PIL import Image, ImageDraw
    px, py = mask.width / bounds_mm[0], mask.height / bounds_mm[1]
    for label, (x, y, w, h) in marking_regions(marking, text, bounds_mm):
        left, top, right, bottom = font.getbbox(label)
        glyph = Image.new('L', (right-left, bottom-top))
        ImageDraw.Draw(glyph).text((-left, -top), label, font=font, fill=255)
        scale = min(w/glyph.width, h/glyph.height)
        glyph = glyph.resize((max(1, round(glyph.width*scale*px)), max(1, round(glyph.height*scale*py))),
                             Image.Resampling.LANCZOS)
        mask.paste(glyph, (round((mask.width-glyph.width)/2 + x*px),
                           round((mask.height-glyph.height)/2 - y*py)))


def marking_origin(marking, bounds_mm, mask_size, glyph_size):
    """Place the rotated glyph in package coordinates. +Y is toward the top."""
    dx, dy = (marking.get('offset_' + axis + '_mm', 0) for axis in 'xy')
    if any(type(v) not in (int, float) or not math.isfinite(v) for v in (dx, dy)):
        raise ValueError('Marking offset must be a finite number of millimetres')
    width, height = mask_size
    w, h = glyph_size
    x = (width - w) // 2 + round(dx * width / bounds_mm[0])
    y = (height - h) // 2 - round(dy * height / bounds_mm[1])
    if x < 0 or x + w > width or y < 0 or y + h > height:
        raise ValueError('Marking offset places text outside the package')
    return x, y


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
    if 'text_regions_mm' in marking:
        if not text:
            raise ValueError('Missing legend for positioned marking')
        draw_regions(mask, font, marking, text, bounds_mm)
    elif text:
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
        prefix = marking.get('underline_prefix')
        if prefix is not None and (type(prefix) is not int or not 0 < prefix < len(text)
                                   or character is not None or marking.get('underline')):
            raise ValueError('Prefix underline requires a proper prefix and no other underline')
        underline = marking.get('underline', False) or character is not None or prefix is not None
        if underline and '\n' in text:
            raise ValueError('Underlined marking must be a single line')
        gap = max(3, round(text_height * .10)) if underline else 0
        thickness = max(2, round(text_height * .045)) if underline else 0
        glyph = Image.new('L', (glyph_width, text_height + gap + thickness), 0)
        draw = ImageDraw.Draw(glyph)
        draw.multiline_text((-left, -top), text, fill=255, font=font, align='center')
        if underline:
            if prefix is not None:
                x0 = 0
                x1 = min(glyph_width - 1, math.ceil(draw.textlength(text[:prefix], font=font) - left) - 1)
            elif character is None:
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
        if rotation not in (0, 90, 180, 270) or isinstance(rotation, bool):
            raise ValueError('Marking rotation must be 0, 90, 180 or 270 degrees')
        if rotation in (90, 270):
            # Width follows physical Y, height follows X; compensate for the
            # rectangular bitmap and the different physical dimensions.
            along, across = marking['maximum_width_mm'], marking['maximum_height_mm']
            if along > bounds_mm[1] * .75 or across > bounds_mm[0] * .7:
                raise ValueError('Marking exceeds the reviewed central coating area')
            scale_mm = min(along / glyph.width, across / glyph.height)
            pixel_width = round(glyph.height * scale_mm * width / bounds_mm[0])
            pixel_height = round(glyph.width * scale_mm * height / bounds_mm[1])
            direction = Image.Transpose.ROTATE_90 if rotation == 90 else Image.Transpose.ROTATE_270
            glyph = glyph.transpose(direction).resize(
                (max(1, pixel_width), max(1, pixel_height)), Image.Resampling.LANCZOS)
        elif marking.get('physical_aspect', False):
            # Bitmap pixels represent different physical distances on each
            # axis when a long leaded component has a narrow body.
            along, across = marking['maximum_width_mm'], marking['maximum_height_mm']
            if along > bounds_mm[0] * .7 or across > bounds_mm[1] * .75:
                raise ValueError('Marking exceeds the reviewed central coating area')
            scale_mm = min(along / glyph.width, across / glyph.height)
            glyph = glyph.resize((max(1, round(glyph.width * scale_mm * width / bounds_mm[0])),
                                  max(1, round(glyph.height * scale_mm * height / bounds_mm[1]))),
                                 Image.Resampling.LANCZOS)
        else:
            max_width = width * marking['maximum_width_mm'] / bounds_mm[0]
            max_height = height * marking['maximum_height_mm'] / bounds_mm[1]
            if max_width > width * .7 or max_height > height * .75:
                raise ValueError('Marking exceeds the reviewed central coating area')
            scale = min(max_width / glyph.width, max_height / glyph.height)
            glyph = glyph.resize((round(glyph.width * scale), round(glyph.height * scale)), Image.Resampling.LANCZOS)
        if rotation == 180:
            glyph = glyph.transpose(Image.Transpose.ROTATE_180)
        mask.paste(glyph, marking_origin(marking, bounds_mm, mask.size, glyph.size))
    mask.save(folder / 'marking.png')
    rng = np.random.default_rng(19)
    noise = np.clip(rng.normal(127, 25, (512, 1024)), 0, 255).astype('uint8')
    Image.fromarray(noise).save(folder / 'grain.png')
    return {'file': font_path.name if font_path else None,
            'sha256': digest(font_path) if font_path else None, 'bitmap_size': [width, height]}


def create_axial_band_texture(marking, lower, upper, folder):
    """Paint illustrative axial bands across the cylinder's X-coordinate UV."""
    from PIL import Image, ImageDraw
    palette = {'black': '#111315', 'brown': '#633627', 'red': '#c32827',
               'orange': '#ed791d', 'yellow': '#e9cc35', 'green': '#2a7c49',
               'blue': '#285ba6', 'violet': '#814889', 'grey': '#596163',
               'white': '#e5e4d9', 'gold': '#b89549', 'silver': '#b5b9bc'}
    bands = marking.get('bands')
    if not isinstance(bands, list) or (len(bands) not in (4, 5) and bands != ['black']) or any(c not in palette for c in bands):
        raise ValueError('Axial markings require one black jumper band or four/five reviewed band colours')
    body = marking.get('body_span_mm')
    if (not isinstance(body, list) or len(body) != 2 or not lower[0] < body[0] < body[1] < upper[0]):
        raise ValueError('Axial body span is not within reviewed model bounds')
    width = marking.get('band_width_mm', .21)
    if isinstance(width, bool) or not isinstance(width, (int, float)) or not 0 < width <= (body[1] - body[0]) * .1:
        raise ValueError('Invalid axial band width')
    image = Image.new('RGB', (2048, 32), '#7ca6ab')
    draw = ImageDraw.Draw(image)
    centres = {1: (.50,), 4: (.18, .33, .48, .78), 5: (.18, .30, .42, .54, .78)}[len(bands)]
    for colour, position in zip(bands, centres):
        centre = body[0] + position * (body[1] - body[0])
        half_width = width / 2
        x0 = round((centre - half_width - lower[0]) * image.width / (upper[0] - lower[0]))
        x1 = round((centre + half_width - lower[0]) * image.width / (upper[0] - lower[0]))
        draw.rectangle((x0, 0, x1, image.height - 1), fill=palette[colour])
    image.save(folder / 'axial_bands.png')
