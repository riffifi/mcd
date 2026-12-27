"""Catalog, search, fulfillment and product details using the live Russian bindings."""
import xml.etree.ElementTree as ET
from shell_art import icon
from shell_theme import NS, WHITE, GOLD, CANVAS, INK, MUTED, shape, set_attrs, attr


def tabs(ui, src):
    drawable = ui.res / 'drawable'
    (drawable / 'shell_section.xml').write_text(f"""<selector {NS}>
      <item android:state_selected="true">
        <layer-list>
          <item android:gravity="bottom|fill_horizontal" android:height="3dip">
            <shape><solid android:color="{GOLD}"/><corners android:radius="2dip"/></shape>
          </item>
        </layer-list>
      </item>
      <item android:drawable="@android:color/transparent"/>
    </selector>""")
    sections = 'feature_ordering_catalog_view_sections'
    # These repeated the bottom navigation's pictures and clipped the Russian
    # labels. Let the text define the width and allow scrolling at large scales.
    for name, role, key in [('Menu', 'burger', 'single_item_hamburger'),
                            ('Offers', 'offer', 'deals'), ('Loyalty', 'loyalty', 'arch_card'),
                            ('Awards', 'awards', 'gift_card')]:
        ui.text(sections, 'tv' + name, 'label', color='@color/shell_tabs',
                layout_marginHorizontal='0dip', drawableTopCompat=None, drawablePadding=None,
                minWidth='76dip', minHeight='48dip', paddingHorizontal='8dip',
                layout_constraintBaseline_toBaselineOf=None, layout_constraintTop_toTopOf='parent',
                layout_constraintBottom_toBottomOf='parent', includeFontPadding='false',
                paddingBottom='6dip', paddingTop='6dip', background='@drawable/shell_section')
        ui.find(sections, 'tv' + name).tag = 'prototype.SectionLabel'
        for state, variant in [('selected', 'filled'), ('unselected', 'default')]:
            src_file = src / f'ic_{key}_{variant}_32.xml'
            for piece in ('', 'ic_'):
                icon(src_file, ui.res, 'feature_ordering_menu_items_' + role + '_' + piece + state,
                     (26, 26))
    ui.field(sections, 'tvMenu', layout_constraintHorizontal_chainStyle='spread')
    ui.field(sections, 'tvAwardsCount', background='@drawable/shell_count', textColor=WHITE,
             fontFamily='@font/shell_bold', layout_marginEnd='0dip', layout_marginTop='1dip',
             minWidth='16dip', minHeight='16dip', gravity='center', textSize='10sp',
             translationX='6dip',
             paddingHorizontal='3dip')
    layout = 'feature_ordering_catalog_fragment'
    ui.field(layout, 'viewSectionsLayout', layout_marginTop='4dip')
    ui.field(layout, 'viewSections', layout_marginTop='0dip')
    ui.field(layout, 'categoriesContainer', layout_marginTop='0dip')
    ui.field(layout, 'categories', paddingVertical='6dip', app_stsTabsMarginNew='8dip')
    ui.text(layout, 'tvMenuType', 'label', layout_marginHorizontal='16dip')
    ui.text(layout, 'reorderButtonClickableArea', 'label', background='@drawable/shell_soft_card',
            drawableStartCompat='@drawable/shell_profile_recent', drawablePadding='8dip')
    ui.field(layout, 'reorderButtonContainer', paddingHorizontal='16dip')
    # Native category selector is used again after each scroll / rebind.
    shape(ui.res, 'feature_ordering_item_category_selected', INK, 20)
    shape(ui.res, 'feature_ordering_item_category_unselected', CANVAS, 20)
    ui.text('feature_ordering_catalog_item_tab', None, 'label', minHeight='38dip',
            paddingHorizontal='16dip', gravity='center')
    ui.text('feature_ordering_catalog_item_category_top', 'tvNameTop', 'section',
            layout_marginHorizontal='16dip', layout_marginTop='16dip')
    place = 'feature_ordering_catalog_view_informer'
    ui.field(place, background='@drawable/shell_border')
    ui.field(place, 'clInformerTypes', background='@drawable/shell_field')
    for method, symbol in [('Inside', 'restaurant'), ('Delivery', 'delivery')]:
        icon(src / f'ic_{symbol}_default_32.xml', ui.res, 'shell_' + symbol, (22, 22))
        ui.text(place, 'tvInformer' + method, 'label', minHeight='40dip',
                drawableStartCompat='@drawable/shell_' + symbol, drawablePadding='6dip')
    ui.text(place, 'tvInformerPlace', 'label', drawableEndCompat='@drawable/shell_chevron',
            minHeight='48dip', gravity='center_vertical', paddingEnd='12dip')
    ui.field(place, 'tvInformerInside', text='В ресторане')
    ui.text(place, 'tvInformerNoPlace', 'detail')
    ui.text(place, 'tvInformerNotice', 'caption', MUTED)
    ui.text(place, 'btSelectPlace', 'label', '@color/shell_ink', minHeight='44dip',
            cornerRadius='8dip', backgroundTint='@color/shell_add', textAllCaps='false')


def catalog(ui):
    product = 'feature_ordering_catalog_item_product'
    ui.field(product, background='@drawable/shell_border', cardCornerRadius='12dip',
             paddingTop='4dip', showShadow='false')
    ui.field(product, 'productImage', layout_marginHorizontal='10dip', layout_marginTop='4dip')
    # Give every name two lines, growing to a third if necessary. In quantity
    # mode the existing small price must take its own space below that title.
    ui.field(product, 'titleSpace', layout_height='4dip', layout_constraintTop_toBottomOf='@id/tvPriceSmall')
    ui.text(product, 'tvTitle', 'button', gravity='start', textSize='15sp', maxLines='3',
            layout_marginHorizontal='12dip', minLines='2',
            layout_constraintTop_toTopOf=None, layout_constraintBottom_toTopOf=None,
            layout_constraintTop_toBottomOf='@id/productImage', layout_marginTop='6dip',
            layout_constraintVertical_chainStyle=None)
    ui.text(product, 'tvPriceSmall', 'caption', MUTED, gravity='start',
            layout_constraintBottom_toBottomOf=None, layout_marginHorizontal='12dip')
    ui.text(product, 'tvPriceLarge', 'button', layout_marginStart='12dip',
            autoSizeMinTextSize='12sp', autoSizeMaxTextSize='17sp')
    ui.text(product, 'tvCount', 'button')
    ui.field(product, 'btAddYellow', layout_width='48dip', layout_height='48dip',
             scaleType='center', layout_marginEnd='8dip', layout_marginBottom='8dip',
             layout_marginTop='0dip', contentDescription='Добавить в корзину')
    for name, label in [('btAddGrey', 'Увеличить количество'), ('btRemoveGrey', 'Уменьшить количество')]:
        ui.field(product, name, layout_width='44dip', layout_height='48dip', layout_marginBottom='8dip',
                 scaleType='centerInside', contentDescription=label)
    off = ui.res / 'drawable/feature_ordering_add_yellow_unavailable.xml'
    off.write_text(off.read_text().replace('@dimen/corner_4', '20dip'))
    p = ui.res / 'drawable/feature_ordering_add_yellow_back_white_cross.xml'
    p.write_text(p.read_text().replace('@color/text_tertiary', GOLD)
                .replace('@dimen/corner_8', '20dip').replace('@color/grey_adadad', '@color/shell_press'))


def search(ui):
    layout = 'feature_ordering_search_fragment'
    ui.field(layout, 'appBarLayout', background=WHITE, paddingBottom='6dip')
    ui.text(layout, 'etSearch', 'body', background='@drawable/shell_field',
            layout_height='48dip', paddingStart='12dip', paddingEnd='48dip',
            layout_marginStart='16dip', textColorHint=MUTED, drawablePadding='8dip',
            drawableStartCompat='@drawable/shell_search')
    ui.field(layout, 'ivClear', layout_width='48dip', layout_height='48dip', scaleType='center',
             layout_marginEnd='0dip', srcCompat='@drawable/shell_clear',
             background='@drawable/shell_touch', contentDescription='Очистить поиск')
    ui.text(layout, 'btnCancel', 'label', layout_marginHorizontal='4dip', minWidth='0dip',
            paddingHorizontal='8dip', layout_height='48dip', background='@drawable/shell_touch',
            textAllCaps='false')
    ui.text(layout, 'notFoundText', 'heading')
    quick = ET.SubElement(ui.find(layout, 'appBarLayout'), 'prototype.MenuSuggestions')
    set_attrs(quick, layout_width='match_parent', layout_height='wrap_content')


def method(ui):
    layout = 'feature_last_order_address_modal_default'
    ui.text(layout, 'tv_title', 'section', text='Как получить заказ?',
            layout_constraintEnd_toEndOf='parent', gravity='start')
    for name, image, title in [('mop', 'iv_ordering', 'В ресторане'), ('dff', 'iv_dff', 'Доставка')]:
        ui.field(layout, 'cv_' + name, background='@drawable/shell_border',
                 cardCornerRadius='12dip', showShadow='false')
        ui.field(layout, image, layout_height='96dip', layout_marginTop='12dip',
                 scaleType='fitCenter', importantForAccessibility='no')
        ui.text(layout, 'btn_' + name, 'label', '@color/shell_ink', text=title,
                backgroundTint='@color/shell_add', textAllCaps='false', cornerRadius='8dip',
                minHeight='48dip', layout_marginHorizontal='10dip', layout_marginBottom='10dip',
                layout_marginTop='8dip')
    layout = 'feature_last_order_address_modal_choose'
    ui.field(layout, 'iv_logo', layout_height='80dip', layout_width='112dip',
             layout_marginTop='20dip', scaleType='fitCenter')
    ui.text(layout, 'tv_address', 'section')
    ui.text(layout, 'tv_hint', 'body', MUTED, text='Как получить заказ?')
    ui.text(layout, 'btn_change_address', 'label', backgroundTint=CANVAS, iconTint=INK,
            cornerRadius='8dip', minHeight='44dip', textAllCaps='false')
    for name, role in [('btn_accept', 'add'), ('btn_change', 'remove')]:
        ui.text(layout, name, 'button', '@color/shell_ink', cornerRadius='8dip',
                minHeight='48dip', backgroundTint='@color/shell_' + role, textAllCaps='false',
                text='В ресторане' if name == 'btn_accept' else 'Доставка')


def product(ui):
    head = 'feature_ordering_product_item_header'
    ui.field(head, 'productImage', layout_width='0dip', layout_height='212dip',
             layout_constraintEnd_toEndOf='parent')
    ui.text(head, 'tvProductName', 'title', layout_constraintTop_toTopOf=None,
            layout_constraintTop_toBottomOf='@id/productImage', layout_constraintStart_toEndOf=None,
            layout_constraintStart_toStartOf='parent', layout_marginHorizontal='16dip',
            layout_marginStart=None, layout_marginTop='12dip')
    for name, role in [('tvWeightAndEnergy', 'detail'), ('tvSettings', 'label')]:
        ui.text(head, name, role, MUTED if role == 'detail' else INK, layout_marginEnd='16dip',
                layout_marginTop='8dip')
    ui.text('feature_ordering_product_item_description', 'tvDescription', 'body',
            lineSpacingExtra='4sp')
    footer = 'feature_ordering_product_fragment'
    ui.field(footer, 'btAddToCart', background='@drawable/shell_action',
             layout_height='52dip', layout_marginStart='8dip', paddingHorizontal='10dip')
    for name in ['tvPriceText', 'tvTotalPrice', 'tvQuantity']:
        ui.text(footer, name, 'button')
    for name in ['ivButtonMinus', 'ivButtonPlus']:
        ui.field(footer, name, background='@drawable/shell_touch',
                 layout_height='48dip', layout_width='48dip')
    for section in ['group_header', 'can_adds_header']:
        ui.text('feature_ordering_product_item_' + section, 'tvHeader', 'heading')
    for section in ['composition', 'addition']:
        item = 'feature_ordering_product_item_' + section
        ui.text(item, 'tvTitle', 'button')
        ui.field(item, 'ivProduct', layout_width='64dip', layout_height='64dip')
        ui.field(item, 'mcCardView', background=CANVAS)
    choice = 'feature_ordering_product_item_choice_card'
    for name in ['tvSelectedProductTitle', 'tvSelectProduct']:
        ui.text(choice, name, 'button')
    ui.field(choice, 'ivProductInfo', layout_height='48dip', layout_width='48dip', padding='10dip')
    for layout in [choice, 'feature_ordering_product_item_addition']:
        ui.text(layout, 'tvAdditionalPrice', 'detail', MUTED)
    ui.text('feature_ordering_product_item_size_button', 'tvName', 'label')
    ui.text('feature_ordering_product_item_size_button', 'tvPrice', 'detail', MUTED)
    for key, before, after in [
        ('product_size_bg_selected', '@color/white', '@color/shell_cream'),
        ('product_size_bg_selected', '@color/text_tertiary', GOLD),
        ('check_box_checked_frame', '@color/bg_accent', GOLD),
        ('check_mark', '?primaryOnColor', INK),
    ]:
        p = ui.res / f'drawable/feature_ordering_{key}.xml'
        p.write_text(p.read_text().replace(before, after))


def apply(ui, src):
    tabs(ui, src)
    catalog(ui)
    search(ui)
    method(ui)
    product(ui)
