"""Fail the signed build if the overlay changed client code, IDs, actions or merchant data."""
from io import BytesIO
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile

from fontTools.ttLib import TTFont
from PIL import Image
import shell_art
import shell_catalog
from shell_inputs import digest
from shell_theme import attr

sdk = Path(os.environ.get('ANDROID_SDK_ROOT', os.environ.get('ANDROID_HOME', Path.home()/'Android/Sdk')))
tools = sdk / 'build-tools/36.0.0'


def dump(path, *args):
    return subprocess.check_output([tools / 'aapt', 'dump', args[0], path, *args[1:]]).decode()


def ids(path):
    result = set(re.findall(r'spec resource (0x\w+) ([^ ]+): flags=', dump(path, 'resources')))
    assert len(result) > 10000, 'Cannot read resource table'
    return result


def manifest_lines(apk):
    data = dump(apk, 'xmltree', 'AndroidManifest.xml')
    lines = re.sub(r' \(line=\d+\)', '', data).splitlines()
    for i, line in enumerate(lines):
        # Android build tools can inline the original scheme string.
        if line.endswith('android:scheme(0x01010027)=@0x7f140ce0'):
            table = subprocess.check_output([tools / 'aapt', 'dump', '--values', 'resources', apk]).decode()
            assert re.search(r'resource 0x7f140ce0 [^\n]*string/ym_app_scheme:[^\n]*\n\s*\(string8\) "mcdapp"', table)
            lines[i] = line.replace('@0x7f140ce0', '"mcdapp" (Raw: "mcdapp")')
        # aapt prints two labels for the same attribute ID in the splits metadata.
        if i and '"com.android.vending.splits"' in lines[i-1]:
            lines[i] = line.replace('android:resource(0x01010025)', 'android:value(0x01010025)')
    return lines


def verify_files(base, new, work):
    with zipfile.ZipFile(base) as a, zipfile.ZipFile(new) as b:
        def protected(z):
            return {n for n in z.namelist() if n.endswith(('.dex', '.so')) or n.startswith('assets/')}
        assert protected(a) | {'classes5.dex'} == protected(b)
        dex = b.read('classes5.dex')
        assert dex == (work / 'classes5.dex').read_bytes()
        for source in Path('src/prototype').glob('*.java'):
            assert f'Lprototype/{source.stem};'.encode() in dex, source
        for name in ['CartonImage', 'CartonPatterns', 'CoffeeOffer']:
            assert f'Lru/local/mcd/{name};'.encode() in dex, name
        for name in ['Referral', 'PriceMode', 'DevMenu', 'MenuPrice', 'ProductCopy', 'PlatformFix']:
            assert f'Lru/local/mcd/{name};'.encode() not in dex, name
        for name in protected(a):
            assert a.read(name) == b.read(name), name
        assert b.testzip() is None
        raw = {n for n in a.namelist() if n.startswith('res/raw/')}
        for name in raw:
            assert a.read(name) == b.read(name), name
        assert {n for n in b.namelist() if n.startswith('res/raw/')} == raw | {'res/raw/shell_arch.json'}
        print(len(protected(a)), 'original DEX, native and assets entries preserved with',
              len(raw), 'original raw files')
        for weight in ['book', 'demi']:
            font = TTFont(BytesIO(b.read(f'res/font/tasty_gothic_{weight}.otf')))
            assert all(ord(c) in font.getBestCmap() for c in 'Ёё₽'+''.join(map(chr, range(1040, 1104))))
        slots = set()
        for group in shell_catalog.INVENTORIES:
            for icon, names in group.items():
                for name in names:
                    assert name not in slots, name
                    slots.add(name)
        artwork = [p for p in a.namelist() if p.startswith('res/drawable') and Path(p).stem in slots]
        assert {Path(p).stem for p in artwork} == slots
        for p in artwork:
            # apktool omits redundant platform suffixes below the app's minSdk.
            compiled = p if p in b.namelist() else re.sub(r'-v(?:4|24)/', '/', p)
            assert a.read(p) != b.read(compiled), p
            if p.endswith(('.webp', '.png')):
                with Image.open(BytesIO(b.read(compiled))) as image:
                    assert image.getbbox() and image.size == Image.open(BytesIO(a.read(p))).size, p
        for key in ['progress', 'success']:
            name = f'res/drawable-nodpi/feature_offers_qr_{key}.gif'
            assert b.read(name) == (base.parent / 'old-mcd-rus' / name).read_bytes()
        print(len(slots), 'artwork names checked across', len(artwork), 'files and both original McDonald’s QR GIFs')


def structure(xml):
    # aapt adds one indent level per XML namespace, even for the root.
    # Compare the relative depth of each view and ID within the root.
    lines = [line.split(' (line=')[0] for line in xml.splitlines()
             if line.lstrip().startswith(('E: ', 'A: android:id('))]
    assert lines and lines[0].lstrip().startswith('E: ')
    offset = len(lines[0]) - len(lines[0].lstrip())
    return [line[offset:] for line in lines]


def layout_safety(layout, old, new):
    previous, actual = structure(old), structure(new)
    if layout.startswith(('feature_cart_', 'feature_ordering_checkout_', 'feature_loyalty_')):
        def actions(xml):
            return [l.strip() for l in xml.splitlines()
                    if re.search(r'android:(enabled|clickable|onClick|visibility|text|checked|focusable)\(', l)]
        assert actions(old) == actions(new), layout
    if layout in ['fragment_restaurants_map', 'feature_restaurants_map_restaurant_header']:
        extra = next(l for l in actual if l.strip() == 'E: prototype.SavedPlaces')
        actual.remove(extra)
    if layout in ['feature_profile_more_fragment', 'feature_start_referral_view']:
        actual.remove(next(line for line in actual if line.strip() == 'E: prototype.ReferralArt'))
    if layout in ['feature_profile_more_fragment', 'activity_main']:
        # The only new view in each of these layouts is the unofficial notice.
        assert 'Неофициальная сборка' in new, layout
        pos = next(i for i, (first, second) in enumerate(zip(previous, actual)) if first != second)
        assert actual.pop(pos).strip() == 'E: TextView', layout
    if layout in ['item_advent_calendar_header', 'fragment_advent_calendar']:
        kind = ('ImageView' if layout.startswith('item_') else
                'com.google.android.material.imageview.ShapeableImageView')
        actual = [l.replace('prototype.CalendarHeader', kind) for l in actual]
    if layout == 'feature_ordering_search_fragment':
        actual.remove(next(line for line in actual if line.strip() == 'E: prototype.MenuSuggestions'))
    if layout == 'feature_ordering_catalog_view_sections':
        assert sum('prototype.SectionLabel' in line for line in actual) == 4
        actual = [line.replace('prototype.SectionLabel', 'TextView') for line in actual]
    if layout == 'design_bottom_navigation_item':
        actual = [line.replace('prototype.TabIcon', 'ImageView') for line in actual]
    for name, layouts in [('CartonImage', ('common_product_image', 'feature_ordering_product_item_choice_card',
                                           'feature_cart_item_product', 'feature_cart_item_product_test')),
                          ('CoffeeOffer', ('feature_offers_item_offer',))]:
        if layout in layouts:
            assert sum('ru.local.mcd.' + name in line for line in actual) == 1
            actual = [line.replace('ru.local.mcd.' + name, 'ImageView') for line in actual]
    assert previous == actual, layout


def verify_ui(base, new, work):
    source = base.parent / 'latest-mcd-rus/res'
    res = work / 'res'
    def strings(folder):
        return {s.attrib['name']: ET.tostring(s) for s in ET.parse(folder / 'values/strings.xml').getroot()}
    before, after = strings(source), strings(res)
    allowed = {'app_name', 'common_ui_start', 'feature_advent_calendar_title',
               'feature_advent_teaser_title', 'feature_advent_ongoing_title',
               'feature_advent_day_offer_title', 'feature_advent_ongoing_calendar_btn',
               'feature_advent_ongoing_daily_offer_label'}
    assert before.keys() == after.keys()
    assert {k for k in before if before[k] != after[k]} <= allowed
    layouts = [p.stem for p in (res / 'layout').glob('*.xml')
               if (source / 'layout' / p.name).is_file() and (source/'layout'/p.name).read_bytes() != p.read_bytes()]
    assert {'feature_cart_fragment', 'feature_ordering_checkout_fragment',
            'feature_start_include_section_loyalty_authorized', 'feature_restaurants_map_restaurant_header',
            'feature_loyalty_item_transaction', 'feature_ordering_catalog_view_sections'} <= set(layouts)
    for layout in sorted(layouts):
        path = 'res/layout/' + layout + '.xml'
        layout_safety(layout, dump(base, 'xmltree', path), dump(new, 'xmltree', path))
    for name, key in shell_art.NAVIGATION.items():
        selector = ET.parse(res / 'drawable' / f'ic_{name}_selector.xml').getroot()
        for i, variant in [(0, 'color_filled'), (-1, 'default')]:
            target = selector[i].get(attr('drawable')).split('/')[1]
            src = base.parent / 'latest-mcd-global/res/drawable' / f'ic_{key}_{variant}_32.xml'
            def paths(file):
                return [p.get(attr('pathData')) for p in ET.parse(file).iter('path')]
            assert paths(res / 'drawable' / (target + '.xml')) == paths(src) != [], target
            assert 'E: vector' in dump(new, 'xmltree', f'res/drawable/{target}.xml')
    for name in ['shell_add', 'shell_remove', 'shell_ink']:
        xml = dump(new, 'xmltree', 'res/color/' + name + '.xml')
        assert xml.count('E: item') == 2 and 'android:state_enabled' in xml, name
    for name, flag in [('feature_ordering_product_size_bg', 'state_selected'),
                       ('feature_ordering_check_box_button', 'state_checked')]:
        path = 'res/drawable/' + name + '.xml'
        def states(apk):
            return [line.strip() for line in dump(apk, 'xmltree', path).splitlines()
                    if 'android:state_' in line or 'android:drawable(' in line]
        assert states(base) == states(new) and flag in str(states(new)), name
    print('Checked', len(layouts), 'modified layout structures, action flags, navigation, font coverage and choice states')


def verify(root, apk, work):
    base = root / 'latest-mcd-rus.apk'
    subprocess.run([tools / 'apksigner', 'verify', apk], check=True)
    original, actual = ids(base), ids(apk)
    assert not original - actual, sorted(original - actual)[:5]
    assert dump(base, 'permissions') == dump(apk, 'permissions')
    assert manifest_lines(base) == manifest_lines(apk)
    print('Manifest, permissions and', len(original), 'original resource IDs match')
    verify_files(base, apk, work)
    verify_ui(base, apk, work)
    print('APK SHA-256', digest(apk))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Verification requires Python assertions.')
    verify(*map(Path, sys.argv[1:]))
