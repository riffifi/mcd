"""UI artwork only. Keep partner marks, legal text and live catalog media intact."""
from pathlib import Path
import re
import shutil
from PIL import Image

import launch
import shell_catalog
from shell_theme import resource, WHITE, shape
from shell_vectors import vector, raster

NAVIGATION = {
    'start': 'logo', 'offers': 'deals', 'menu': 'food',
    'map': 'location', 'more': 'profile',
}
HEADERS = ('common_ic_appbar_logo', 'common_ic_appbar_logo_new',
           'feature_ordering_search_bar_logo')


def icon(source, res, name, size=None, mode=''):
    vector(source, res / 'drawable' / (name + '.xml'), mode, size)


def catalog(res, src):
    """Apply design-system assets to every density of each reviewed slot."""
    assets = {}
    for folder in res.glob('drawable*'):
        for p in folder.iterdir():
            assets.setdefault(p.stem, []).append(p)
    changed = {}
    for group in shell_catalog.INVENTORIES:
        for expression, names in group.items():
            source, _, mode = expression.partition(':')
            for name in names:
                if name in changed:
                    raise ValueError(f'Duplicate mapping for {name}')
                changed[name] = expression
                for p in assets[name]:
                    original = src / (source + '.xml')
                    if p.suffix == '.xml':
                        vector(original, p, mode)
                    elif p.suffix in ('.png', '.webp'):
                        raster(original, p, mode)
                    else:
                        raise ValueError(p)
    print('Rendered', len(changed), 'asset names across', sum(len(assets[n]) for n in changed), 'files')


def apply(root, res):
    src = root / 'latest-mcd-global/res/drawable'
    old = root / 'old-mcd-rus/res'
    drawable = res / 'drawable'
    catalog(res, src)
    resource(res, 'color', 'feature_widget_loyalty_app_logo_background', WHITE)
    # Keep the Russian wordmark and QR progress/success GIFs from the earlier client.
    for name in ['feature_loyalty_logo', 'feature_loyalty_my_bonus',
                 'feature_loyalty_my_bonus_unauthorized']:
        vector(old / 'drawable/feature_loyalty_logo.xml', drawable / (name + '.xml'), size=(230, 32))
    for state in ('progress', 'success'):
        file = f'drawable-nodpi/feature_offers_qr_{state}.gif'
        shutil.copyfile(old / file, res / file)
    for target in HEADERS:
        icon(src / 'im_mcd_golden_arches.xml', res, target, (38, 33.4))
    for target, asset, size in [
        ('shell_search', 'search', 24), ('shell_clear', 'close', 24),
        ('shell_back', 'arrow_left', 28), ('shell_chevron', 'chevron_right', 22),
        ('shell_calendar', 'calendar', 36), ('shell_favorite', 'favorite', 26),
        ('shell_location', 'location', 24), ('shell_delete', 'trash', 24),
        ('shell_add', 'add', 24), ('shell_minus', 'remove', 24),
        ('shell_profile_recent', 'recents', 28), ('shell_profile_gift', 'gift_card', 28),
        ('shell_profile_saved', 'favorite', 28), ('shell_clock', 'time', 20),
        ('shell_info', 'information', 24), ('shell_work', 'briefcase', 28),
        ('shell_call', 'phone', 24), ('shell_chat', 'chat', 24),
    ]:
        icon(src / f'ic_{asset}_default_32.xml', res, target, (size, size))
    icon(src / 'illustrations_bag_with_coins.xml', res, 'shell_reward_bag')
    icon(src / 'ic_favorite_filled_32.xml', res, 'shell_favorite_selected', (26, 26))
    for name, key in [('burger', 'illustrations_big_mac'), ('combo', 'illustrations_tray'),
                      ('fries', 'illustrations_fries'), ('coffee', 'ic_mccafe_color_filled_32')]:
        icon(src / (key + '.xml'), res, 'shell_find_' + name, (54, 54))
    for name, key in NAVIGATION.items():
        p = drawable / f'ic_{name}_selector.xml'
        refs = re.findall(r'android:drawable="@drawable/([^"]+)"', p.read_text())
        assert len(refs) == 2
        for target, state in zip(refs, ('color_filled', 'default')):
            # Runtime menu refreshes can use either the selector or a direct reference.
            icon(src / f'ic_{key}_{state}_32.xml', res, target, (28, 28))
        p.write_text(p.read_text().replace(
            '<item android:state_selected="true"',
            f'<item android:state_checked="true" android:drawable="@drawable/{refs[0]}" />'
            '<item android:state_selected="true"'))
    # Android 8+ adaptive and pre-adaptive icon variants share the same foreground.
    for p in res.glob('mipmap-*dpi/ic_launcher*.*'):
        if p.suffix not in ('.png', '.webp'):
            continue
        original = src.parent / p.parent.name / 'ic_launcher.png'
        with Image.open(original) as logo:
            logo.save(p, lossless=True)
    # An extra raw resource lets us reuse the mod's outline animation without
    # changing any bytes under assets/, which also contains client configuration.
    # The old, ornamental backdrop supplied an intrinsic minimum height that
    # left a second band of color below a smaller, text-driven calendar.
    for item in res.glob('drawable-*/img_feature_advent_content_background.webp'):
        item.unlink()
    shape(res, 'img_feature_advent_content_background', WHITE, 0)
    launch.build(res.parent / 'assets/start_animation.json', res / 'raw/shell_arch.json')
