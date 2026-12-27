"""Shared resource and layout tools for the global-shell presentation."""
import re
import xml.etree.ElementTree as ET

ANDROID = 'http://schemas.android.com/apk/res/android'
APP = 'http://schemas.android.com/apk/res-auto'
ET.register_namespace('android', ANDROID)
ET.register_namespace('app', APP)
NS = f'xmlns:android="{ANDROID}"'

COLORS = {
    'ink': '#ff292929', 'secondary': '#ff616161', 'muted': '#ff6f6f6f',
    'surface': '#ffffffff', 'canvas': '#fff5f5f5', 'line': '#ffe0e0e0',
    'gold': '#ffffbc0d', 'cream': '#fffff2cc', 'press': '#1a292929',
    'disabled': '#ffe6e6e6', 'disabled_text': '#ff686868',
}
# The global Headline2, Headline3, Body, Subheader and Footnote scale.
# The extended fonts also supply Cyrillic and the ruble sign.
TEXT = {
    'title': (26, 'bold', '-0.02'), 'section': (22, 'bold', '-0.01'),
    'heading': (17, 'bold', '-0.01'), 'body': (16, 'regular', '0.0'),
    'button': (16, 'bold', '0.0'), 'label': (14, 'bold', '0.0'),
    'detail': (14, 'regular', '0.0'), 'caption': (12, 'regular', '-0.01'),
    'tab': (12, 'bold', '-0.01'),
}
INK = '@color/shell_ink_active'
MUTED = '@color/shell_secondary'
WHITE = '@color/shell_surface'
GOLD = '@color/shell_gold'
CANVAS = '@color/shell_canvas'
BOLD = '@font/shell_bold'
REGULAR = '@font/shell_regular'


def typography(role, color=INK):
    size, weight, spacing = TEXT[role]
    return dict(textSize=f'{size}sp', fontFamily=f'@font/shell_{weight}', textStyle='normal',
                textColor=color, letterSpacing=spacing)


def attr(key):
    if key.startswith('android_'):
        return f'{{{ANDROID}}}' + key[8:]
    if key.startswith('app_'):
        return f'{{{APP}}}' + key[4:]
    if key.startswith(('layout_constraint', 'layout_gone')) or key in {
        'srcCompat', 'drawableStartCompat', 'drawableTopCompat', 'drawableEndCompat',
        'drawableRightCompat', 'drawableTint', 'backgroundTint', 'iconTint', 'cornerRadius',
        'cardCornerRadius', 'showShadow', 'navigationIcon', 'titleTextColor', 'tint',
        'layout_scrollFlags', 'autoSizeMaxTextSize', 'autoSizeMinTextSize',
    }:
        return f'{{{APP}}}' + key
    if key in ('style', 'layout'):
        return key
    return f'{{{ANDROID}}}' + key


def set_attrs(element, **options):
    for name, value in options.items():
        if value is None:
            element.attrib.pop(attr(name), None)
        else:
            element.set(attr(name), value)


def resource(root, kind, name, value):
    pattern = rf'(<{kind} name="{name}">).*?(</{kind}>)'
    path = root / f'values/{kind}s.xml'
    s, count = re.subn(pattern, lambda m: m[1] + value + m[2], path.read_text(), flags=re.S)
    if count != 1:
        raise ValueError(f'{name} matched {count} {kind} resources')
    path.write_text(s)


def selector(res, name, pairs):
    items = []
    for state, color in pairs:
        flag = ''
        if state:
            value = 'false' if state.startswith('!') else 'true'
            flag = f'android:state_{state.lstrip("!")}="{value}" '
        items.append(f'<item {flag}android:color="{color}"/>')
    (res / f'color/{name}.xml').write_text(f'<selector {NS}>' + ''.join(items) + '</selector>')


def shape(res, name, color, radius=8, ripple=False, border=None):
    stroke = f'<stroke android:width="1dip" android:color="{border}"/>' if border else ''
    s = (f'<shape {NS}><solid android:color="{color}"/>{stroke}'
         f'<corners android:radius="{radius}dip"/></shape>')
    if ripple:
        s = f'<ripple {NS} android:color="@color/shell_press"><item>{s}</item></ripple>'
    (res / f'drawable/{name}.xml').write_text(s)


class Layouts:
    """Edit only explicit UI attributes. Preserve the original IDs, custom views and bindings."""

    def __init__(self, res):
        self.res = res
        self.layouts = {}

    def root(self, layout):
        path = self.res / 'layout' / (layout + '.xml')
        if path not in self.layouts:
            self.layouts[path] = ET.parse(path).getroot()
        return self.layouts[path]

    def find(self, layout, name):
        root = self.root(layout)
        if name is None:
            return root
        matches = [e for e in root.iter() if e.get(attr('id')) == '@id/' + name]
        if len(matches) != 1:
            raise ValueError(f'{layout} has {len(matches)} elements with id {name}')
        return matches[0]

    def field(self, layout, name=None, **options):
        element = self.find(layout, name)
        set_attrs(element, **options)
        return element

    def text(self, layout, name, role, color=INK, **options):
        return self.field(layout, name, **(typography(role, color) | options))

    def save(self):
        for path, root in self.layouts.items():
            ET.indent(root)
            ET.ElementTree(root).write(path, encoding='utf-8', xml_declaration=True)


def styles(res):
    values = ET.Element('resources')
    for name, value in COLORS.items():
        # The enabled text color and the disabled-state selector have separate IDs.
        key = name if name != 'ink' else 'ink_active'
        ET.SubElement(values, 'color', name=f'shell_{key}').text = value
    for weight, slot in [('regular', 'book'), ('bold', 'demi')]:
        ET.SubElement(values, 'item', type='font', name=f'shell_{weight}').text = f'@font/tasty_gothic_{slot}'
    for role in TEXT:
        style = ET.SubElement(values, 'style', name='Shell_' + role)
        for key, value in typography(role).items():
            ET.SubElement(style, 'item', name='android:' + key).text = value
    ET.indent(values)
    ET.ElementTree(values).write(res / 'values/shell.xml', encoding='utf-8', xml_declaration=True)

    selector(res, 'shell_add', [('!enabled', '@color/shell_disabled'), ('', GOLD)])
    selector(res, 'shell_remove', [('!enabled', '@color/shell_disabled'), ('', WHITE)])
    selector(res, 'shell_ink', [('!enabled', '@color/shell_disabled_text'), ('', INK)])
    selector(res, 'shell_tabs', [('!enabled', '@color/shell_disabled_text'),
                                ('checked', INK), ('selected', INK), ('', MUTED)])
    shape(res, 'shell_action', '@color/shell_add', 8, True)
    shape(res, 'shell_field', CANVAS, 10)
    shape(res, 'shell_touch', '@android:color/transparent', 8, True)
    shape(res, 'shell_soft_card', CANVAS, 12, True)
    shape(res, 'shell_gold_card', GOLD, 12, True)
    shape(res, 'shell_card', WHITE, 12, True, '@color/shell_line')
    shape(res, 'shell_border', WHITE, 12, False, '@color/shell_line')
    shape(res, 'shell_paper', WHITE, 12, True)
    shape(res, 'shell_tint', '@color/shell_cream', 12, True)
    shape(res, 'shell_chip', CANVAS, 20, True)
    shape(res, 'shell_pill', WHITE, 24, True)
    shape(res, 'shell_count', INK, 20)
    shape(res, 'appbar_background', WHITE, 0)
    shape(res, 'bottom_nav_view_background', WHITE, 0)

    for key, value in {
        'text_accent': INK, 'text_tertiary': INK, 'text_primary': INK,
        'text_secondary': MUTED, 'bg_secondary': CANVAS, 'bg_tertiary': INK,
        'colorPrimary': INK, 'primary_yellow': GOLD, 'primary_yellow_light': GOLD,
        'primary_yellow_40': '#66ffbc0d', 'primary_yellow_dark': '#ff825800',
        'ic_launcher_background_mcdapp': WHITE, 'ic_launcher_background_monopoly': WHITE,
    }.items():
        resource(res, 'color', key, value)
    # Leave bank and payment provider styles alone. Pair the shared primary button
    # tint with its label and icon states, including disabled states.
    selector(res, 'btn_primary_bg_color_selector',
             [('!enabled', '@color/shell_disabled'), ('', GOLD)])
    path = res / 'values/styles.xml'
    def tune(m):
        s = m[0]
        if '@color/btn_primary_bg_color_selector' not in s:
            return s
        for key, value in {
            'android:textColor': '@color/shell_ink', 'cornerRadius': '8dip',
            'iconTint': '@color/shell_ink', 'android:fontFamily': BOLD,
            'android:textAllCaps': 'false',
        }.items():
            item = f'<item name="{key}">{value}</item>'
            s, n = re.subn(rf'<item name="{key}">[^<]+</item>', item, s)
            if not n:
                s = s.replace('</style>', item + '</style>')
        return s
    path.write_text(re.sub(r'<style [^>]*?(?<!/)>(?:(?!<style ).)*?</style>', tune,
                           path.read_text(), flags=re.S))
