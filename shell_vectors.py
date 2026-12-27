"""Adapt existing Android vectors without redrawing icons or stretching artwork."""
from functools import lru_cache
from io import BytesIO
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import cairosvg
from PIL import Image

from shell_theme import attr

TINTS = {'muted': '6f6f6f', 'white': 'ffffff', 'ink': '292929'}


def recolor(value, mode):
    """Change only RGB so Android alpha and path opacity survive either export."""
    if not mode:
        return value
    if mode == 'disabled':
        avg = sum(bytes.fromhex(value[-6:])) / 3
        color = ('%02x' % round(102 + avg * .55)) * 3
    else:
        color = TINTS[mode]
    return value[:-6] + color


def number(element, name, default=0):
    value = element.get(attr(name))
    if value is None:
        return default
    return float(re.fullmatch(r'([-+0-9.]+)(?:dip|dp)?', value)[1])


def vector(source, target, mode='', size=None):
    """Match an existing intrinsic box and pad the viewport symmetrically."""
    tree = ET.parse(source)
    root = tree.getroot()
    assert root.tag == 'vector', source
    if not size and target.is_file():
        old = ET.parse(target).getroot()
        if old.tag == 'vector':
            size = (number(old, 'width'), number(old, 'height'))
    if size:
        w, h = size
        x, y = number(root, 'viewportWidth'), number(root, 'viewportHeight')
        vx, vy = max(x, y * w / h), max(y, x * h / w)
        root.set(attr('width'), f'{w:g}dip')
        root.set(attr('height'), f'{h:g}dip')
        if abs(vx - x) + abs(vy - y) > 0.01:
            root.set(attr('viewportWidth'), f'{vx:g}')
            root.set(attr('viewportHeight'), f'{vy:g}')
            group = ET.Element('group', {attr('translateX'): f'{(vx-x)/2:g}',
                                         attr('translateY'): f'{(vy-y)/2:g}'})
            group.extend(root)
            root[:] = [group]
    for element in root.iter():
        for key, value in element.attrib.items():
            if value.startswith('@drawable/$'):
                name = value.split('/')[1]
                gradient = source.with_name(name + '.xml')
                new = 'shell_g_' + name.lstrip('$')
                (target.parent / (new + '.xml')).write_bytes(gradient.read_bytes())
                element.set(key, '@drawable/' + new)
            elif value.startswith(('@', '?')):
                raise ValueError(f'Unresolved resource {value} in {source.name}')
            if key in (attr('fillColor'), attr('strokeColor')) and value.startswith('#'):
                element.set(key, recolor(value, mode))
    tree.write(target, encoding='utf-8', xml_declaration=True)


def svg(source, mode=''):
    """Translate supplied vector drawables for raster-only resource slots."""
    root = ET.parse(source).getroot()
    assert root.tag == 'vector'
    width, height = (number(root, key) for key in ('viewportWidth', 'viewportHeight'))
    out = ET.Element('svg', xmlns='http://www.w3.org/2000/svg', viewBox=f'0 0 {width} {height}')
    definitions = ET.SubElement(out, 'defs')
    gradients = {}

    def color(node, name, default='none'):
        value = node.get(attr(name), default)
        if value == 'none':
            return value, 1.
        if value.startswith('@drawable/'):
            file = value.split('/')[1]
            if file not in gradients:
                label = 'g' + str(len(gradients))
                ref = ET.parse(source.with_name(file + '.xml')).getroot()
                assert ref.tag == 'gradient' and ref.get(attr('type')) == 'linear'
                coords = {axis + str(n): str(number(ref, key + axis.upper()))
                          for n, key in enumerate(('start', 'end'), 1) for axis in ('x', 'y')}
                grad = ET.SubElement(definitions, 'linearGradient', id=label,
                                     gradientUnits='userSpaceOnUse', **coords)
                for stop in ref:
                    rgb, alpha = color(stop, 'color')
                    ET.SubElement(grad, 'stop', offset=str(number(stop, 'offset')),
                                  **{'stop-color': rgb, 'stop-opacity': str(alpha)})
                gradients[file] = f'url(#{label})'
            return gradients[file], 1.
        assert value.startswith('#') and len(value) in (7, 9), (source, value)
        value = recolor(value, mode)
        return '#' + value[-6:], int(value[1:3], 16)/255 if len(value) == 9 else 1.

    def paths(group, parent):
        for node in group:
            if node.tag == 'group':
                x, y = number(node, 'pivotX'), number(node, 'pivotY')
                dx, dy = number(node, 'translateX'), number(node, 'translateY')
                sx, sy = number(node, 'scaleX', 1), number(node, 'scaleY', 1)
                rotation = number(node, 'rotation')
                transform = f'translate({dx+x} {dy+y}) rotate({rotation}) scale({sx} {sy}) translate({-x} {-y})'
                paths(node, ET.SubElement(parent, 'g', transform=transform))
            elif node.tag == 'clip-path':
                label = 'clip' + str(len(definitions))
                clip = ET.SubElement(definitions, 'clipPath', id=label)
                ET.SubElement(clip, 'path', d=node.get(attr('pathData')))
                parent = ET.SubElement(parent, 'g', **{'clip-path': f'url(#{label})'})
            elif node.tag == 'path':
                attrs = {'d': node.get(attr('pathData')),
                         'fill-rule': 'evenodd' if node.get(attr('fillType')) == 'evenOdd' else 'nonzero'}
                for prop in ['fill', 'stroke']:
                    rgb, alpha = color(node, prop + 'Color')
                    attrs[prop] = rgb
                    attrs[prop + '-opacity'] = str(alpha * number(node, prop + 'Alpha', 1.))
                attrs['stroke-width'] = str(number(node, 'strokeWidth'))
                for key in ('LineCap', 'LineJoin'):
                    if attr('stroke' + key) in node.attrib:
                        attrs['stroke-' + key.lower()] = node.get(attr('stroke' + key))
                ET.SubElement(parent, 'path', attrs)
            else:
                raise ValueError(f'Unknown vector element {node.tag}')
    paths(root, out)
    return ET.tostring(out)


@lru_cache(maxsize=32)
def rasterize(source, w, h, mode=''):
    png = cairosvg.svg2png(bytestring=svg(source, mode), output_width=w, output_height=h)
    image = Image.open(BytesIO(png)).convert('RGBA')
    assert image.getbbox(), source.name
    return image


def raster(source, slot, mode=''):
    with Image.open(slot) as original:
        size = original.size
    image = rasterize(source, *size, mode)
    image.save(slot, lossless=True)
