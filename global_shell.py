"""Main window, shared header and five-tab navigation for the global-shell fork."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from fonts import extend
import shell_art
from shell_theme import (Layouts, attr, set_attrs, styles, resource, INK, MUTED, WHITE,
                         typography)


def white_bars(res):
    path = res / 'values/styles.xml'
    s = path.read_text()
    for key in ('colorPrimary', 'colorPrimaryDark'):
        s = s.replace(f'name="{key}">@color/text_accent', f'name="{key}">{WHITE}')
    updates = {
        'Widget.CommonTheme.Toolbar.Button.Navigation': {'tint': INK},
        'AppTheme.V21': {'android:windowBackground': WHITE},
        'AppTheme.V23': {'android:windowLightStatusBar': 'true'},
        'SplashTheme': {'windowSplashScreenBackground': WHITE},
    }
    for style, values in updates.items():
        for key, value in values.items():
            expr = rf'(<style name="{re.escape(style)}".*?<item name="{key}">)[^<]+'
            s, n = re.subn(expr, lambda m: m[1] + value, s, count=1, flags=re.S)
            assert n == 1, (style, key)
    path.write_text(s)


def chrome(ui):
    white_bars(ui.res)
    resource(ui.res, 'string', 'app_name', 'Global RU · Неофициальная')
    resource(ui.res, 'string', 'common_ui_start', 'Главная')
    ui.find('design_bottom_navigation_item', 'navigation_bar_item_icon_view').tag = 'prototype.TabIcon'
    main = 'activity_main'
    ui.field(main, 'rootContainer', background=WHITE)
    ui.field(main, 'coordinator', app_statusBarBackground=WHITE)
    ui.field(main, 'bottomNavView', app_itemIconSize='30dip', app_itemIconTint='@null',
             app_itemTextColor='@color/shell_tabs', app_itemPaddingTop='8dip',
             app_itemPaddingBottom='8dip', app_itemActiveIndicatorStyle='@null',
             app_itemTextAppearanceActive='@style/Shell_tab',
             app_itemTextAppearanceInactive='@style/Shell_caption',
             app_itemRippleColor='@color/shell_press', minHeight='64dip', elevation='4dip')
    splash = ui.field(main, 'startAnimationViewContainer', background=WHITE,
                      app_statusBarBackground=WHITE)
    ui.field(main, 'startAnimationView', app_lottie_fileName=None, app_lottie_rawRes='@raw/shell_arch',
             app_lottie_speed='1.45', scaleType='fitCenter', layout_height='match_parent',
             importantForAccessibility='no')
    caption = ET.SubElement(splash, 'TextView')
    set_attrs(caption, **typography('detail', MUTED), layout_gravity='bottom|center_horizontal',
              gravity='center', paddingHorizontal='16dip', layout_marginBottom='40dip',
              layout_height='wrap_content', layout_width='match_parent',
              text='Global RU · Неофициальная сборка')
    for path in (ui.res / 'layout').glob('*.xml'):
        s = path.read_text()
        if not any(key in s for key in ['@drawable/appbar_background"', '@drawable/common_ic_appbar_logo']):
            continue
        root = ui.root(path.stem)
        for element in root.iter():
            if element.tag.endswith('.Toolbar') and element.get(attr('background')) == '@drawable/appbar_background':
                set_attrs(element, titleTextColor=INK)
                if element.get(attr('navigationIcon')) == '@drawable/common_ic_arrow_left':
                    set_attrs(element, navigationIcon='@drawable/shell_back')
                for child in element.iter():
                    if child.tag.endswith('TextView') and child.get(attr('id')) == '@id/toolbar_title':
                        set_attrs(child, **typography('heading'), maxLines='1', ellipsize='end')
                    elif child.get(attr('textColor')) in ('@color/white', '?android:textColorPrimaryInverse'):
                        set_attrs(child, textColor=INK)
            if element.get(attr('srcCompat'), '').startswith('@drawable/common_ic_appbar_logo'):
                set_attrs(element, scaleType='centerInside', importantForAccessibility='no')
            if element.get(attr('id')) in ('@id/ivSearch', '@id/ivSearchBw') and element.tag == 'ImageView':
                set_attrs(element, tint=INK, srcCompat='@drawable/shell_search',
                          layout_width='48dip', scaleType='centerInside', padding='0dip',
                          contentDescription='Поиск по меню')
            if element.get(attr('id')) == '@id/viewCart':
                set_attrs(element, minWidth='48dip', contentDescription='Корзина')
    # The feed can start immediately below the app bar. No extra imitation
    # dashboard, nested click targets or repeated navigation.
    for layout in ('feature_start_fragment_start2', 'feature_offers_fragment_offer_sections'):
        ui.field(layout, 'appBarLayout', layout_height='?actionBarSize', background=WHITE)
        ui.field(layout, 'flAppBar', layout_height='?actionBarSize')
        ui.field(layout, 'swipeRefreshLayout', layout_marginTop='0dip')
    for key, value in [('toolbar_height', '52dip')]:
        resource(ui.res, 'dimen', key, value)
    cart = 'feature_ordering_catalog_cart'
    ui.field(cart, 'ivCart', layout_width='28dip', layout_height='28dip',
             layout_marginHorizontal='12dip', layout_marginBottom='12dip')
    ui.field(cart, 'tvCartCounter', textColor=WHITE, background='@drawable/shell_count',
             fontFamily='@font/shell_bold', textSize='11sp', minWidth='18dip',
             layout_height='18dip', paddingTop='0dip')
    ui.field(cart, 'counterSpace', layout_marginEnd='2dip', layout_marginTop='3dip')


def apply(root, work):
    res = work / 'res'
    extend(root, res)
    styles(res)
    shell_art.apply(root, res)
    ui = Layouts(res)
    chrome(ui)
    return ui
