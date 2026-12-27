"""Rewards, offers, map, profile and order surfaces. Keep action bindings intact."""
import xml.etree.ElementTree as ET
from shell_theme import attr, set_attrs, typography, shape, INK, MUTED, WHITE, BOLD, REGULAR


def rewards(ui):
    for layout in ('card_item_header', 'item_header'):
        ui.text('feature_loyalty_' + layout, 'tvTitle', 'section')
    panel = 'feature_start_include_section_loyalty_authorized'
    for name in ['cardSpend', 'cardCollect', 'cardGet', 'cardLoyaltyInfo']:
        ui.field(panel, name, background='@drawable/shell_' +
                 ('gold_card' if name == 'cardSpend' else 'soft_card'))
    for name in ['tvBonusCount', 'tvBonusLabel', 'tvGetTitle', 'tvCollectTitle']:
        ui.field(panel, name, fontFamily=BOLD, textStyle='normal', textColor=INK)
    ui.text(panel, 'tvBonusLoseLabel', 'caption')
    for name in ['ivQr', 'ivLabel']:
        ui.field(panel, name, layout_width='36dip', layout_height='36dip',
                 tint=INK, scaleType='fitCenter')
    ui.field(panel, 'ivLoyaltyLogo', layout_height='32dip', layout_width='0dip',
             layout_marginTop='18dip', layout_marginBottom='10dip',
             layout_marginStart='10dip', layout_marginEnd='10dip',
             layout_constraintEnd_toEndOf='parent', scaleType='fitCenter',
             contentDescription='Макдоналдс Бонус')
    ui.field(panel, 'ivLoyaltyInfo', layout_constraintStart_toEndOf=None,
             layout_constraintTop_toTopOf='parent', layout_constraintEnd_toEndOf='parent',
             srcCompat='@drawable/shell_info', tint=MUTED, padding='5dip',
             layout_width='30dip', layout_height='30dip', layout_marginStart=None)
    ui.field('feature_start_include_section_loyalty_unauthorized', 'ivLoyaltyLogo',
             layout_width='156dip', scaleType='fitCenter')
    for name in ['tvTitle', 'tvAmount']:
        ui.field('feature_loyalty_item_transaction', name, fontFamily=BOLD)
    ui.field('feature_loyalty_item_transaction', 'tvDescription', fontFamily=REGULAR)
    for layout, name, role in [('section_header', 'tvTitle', 'section'), ('item_offer', 'tvTitle', 'heading'),
                               ('detail_header', 'tvHeader', 'section')]:
        item = layout if layout.startswith('item_') else 'item_' + layout
        ui.text('feature_offers_' + item, name, role)
    for name in ['tvSubtitle', 'tvDate']:
        ui.field('feature_offers_item_offer', name, fontFamily=REGULAR, textColor=MUTED)
    section = 'feature_offers_item_section_header'
    ui.field(section, 'containerOther', background='@drawable/shell_soft_card')
    ui.text(section, 'tvTitle', 'heading')
    ui.text(section, 'tvSubtitle', 'detail', MUTED)
    ui.text(section, 'btnOther', 'label', minHeight='44dip', cornerRadius='8dip', text='Сменить')
    ui.text('feature_offers_item_offer', 'tvDate', 'caption', MUTED)
    ui.field('feature_offers_item_offer', 'mccvOfferViewContent',
             background='@drawable/shell_soft_card', cardCornerRadius='12dip', showShadow='false')


def restaurants(ui):
    search = 'fragment_restaurants_map'
    strip = ui.field(search, 'searchContainer', orientation='horizontal', gravity='center_vertical')
    ui.field(search, 'searchView', layout_width='0dip', layout_height='48dip', layout_weight='1',
             app_queryHint='Найти ресторан', app_searchIcon='@drawable/shell_search',
             app_closeIcon='@drawable/shell_clear', elevation='2dip',
             background='@drawable/shell_paper')
    action = ET.SubElement(strip, 'prototype.SavedPlaces')
    set_attrs(action, tag='saved_list', layout_marginStart='8dip', layout_width='48dip',
              layout_height='48dip', elevation='2dip', background='@drawable/shell_paper')
    header = 'feature_restaurants_map_restaurant_header'
    ui.text(header, 'tvAddress', 'section')
    for name in ['btRoute', 'btMenu', 'btOffers']:
        bg = '@drawable/shell_action' if name == 'btMenu' else '@drawable/shell_soft_card'
        ui.text(header, name, 'label', background=bg, drawablePadding='4dip', minHeight='48dip')
    fave = ET.SubElement(ui.root(header), 'prototype.SavedPlaces')
    set_attrs(fave, layout_height='48dip', layout_width='wrap_content', paddingHorizontal='16dip',
              layout_gravity='center_horizontal', background='@drawable/shell_touch')
    row = 'feature_restaurants_map_list_item'
    ui.text(row, 'tvAddress', 'heading')
    for name in ['tvStateOpenClose', 'tvStateDistance', 'tvCity']:
        ui.field(row, name, fontFamily=REGULAR, textColor=MUTED)
    service = 'feature_restaurants_map_service_icon'
    ui.text(service, 'tvLabel', 'caption', gravity='center')
    ui.field(service, 'ivIcon', layout_width='32dip', layout_height='32dip', scaleType='fitCenter')
    for name in ('llPickUpTypes', 'llServices'):
        block = ui.field('feature_restaurants_map_restaurant_content', name,
                         background='@drawable/shell_group')
        set_attrs(block[0], **typography('heading'))
    for name in ['tvPhone', 'tvWorkingHours', 'tvDistance']:
        ui.field('feature_restaurants_map_restaurant_content', name, fontFamily=BOLD)


def referral(ui):
    # Keep the native image loaders and click targets. The zero-sized helper
    # installs a foreground only for the recognized referral creative.
    for layout, target in [('feature_start_referral_view', 'iv_image'),
                           ('feature_profile_more_fragment', 'referralBannerImage')]:
        image = ui.find(layout, target)
        parent = next(node for node in ui.root(layout).iter() if image in node)
        helper = ET.Element('prototype.ReferralArt')
        set_attrs(helper, tag=target, layout_width='0dip', layout_height='0dip',
                  importantForAccessibility='no', layout_constraintStart_toStartOf='parent',
                  layout_constraintTop_toTopOf='parent')
        parent.insert(list(parent).index(image) + 1, helper)
    ui.text('feature_start_referral_view', 'tv_title', 'section')
    ui.text('feature_start_referral_view', 'tv_about', 'label')
    ui.field('feature_profile_more_fragment', 'btnOnboarding', src='@drawable/shell_info',
             layout_width='36dip', layout_height='36dip', padding='6dip', tint=INK,
             layout_marginTop='8dip', layout_marginEnd='8dip', background='@drawable/shell_info_bg')
    shape(ui.res, 'shell_info_bg', WHITE, 18, True)
    shape(ui.res, 'shell_group', '@color/shell_canvas', 14)


def profile(ui):
    layout = 'feature_profile_more_fragment'
    ui.field(layout, 'submenuContainer', layout_height='116dip', layout_marginTop='12dip')
    for action, icon in [('EnterPromoCode', 'gift'), ('FavouriteProduct', 'saved'), ('MyOrders', 'recent')]:
        tile = ui.field(layout, 'btn' + action, background='@drawable/shell_soft_card',
                        padding='8dip', backgroundTint=None, foreground=None)
        ui.field(layout, 'ic' + action, src='@drawable/shell_profile_' + icon,
                 layout_width='30dip', layout_height='30dip', layout_marginTop='8dip',
                 layout_constraintEnd_toEndOf='parent', layout_constraintStart_toStartOf='parent',
                 importantForAccessibility='no')
        for label in tile:
            if label.tag.endswith('TextView'):
                set_attrs(label, **typography('label'), gravity='center',
                          layout_marginStart='0dip', layout_marginEnd='0dip', layout_marginBottom='0dip',
                          app_autoSizeMinTextSize='12sp', app_autoSizeMaxTextSize='14sp',
                          app_autoSizeStepGranularity='1sp', app_autoSizeTextType='uniform')
    for name in ['btnMyProfile', 'btnVacancies', 'clMonopoly', 'clPush']:
        ui.field(layout, name, background='@drawable/shell_soft_card',
                 layout_marginTop='12dip', paddingHorizontal='16dip')
    ui.field(layout, 'icIconVacancies', src='@drawable/shell_work')
    for name in ['icIconVacancies', 'icIconProfile', 'ivMonopoly', 'ivPush']:
        ui.field(layout, name, layout_width='28dip', layout_height='28dip', tint=INK)
    for name, icon in [('btnCall', 'call'), ('btnSupport', 'chat')]:
        action = ui.field(layout, name, background='@drawable/shell_soft_card',
                          backgroundTint=None, foreground=None, layout_height='52dip')
        set_attrs(action[0], **typography('label'), drawableStart='@drawable/shell_' + icon,
                  drawablePadding='6dip')
    for name in ('btnMyProfile', 'btnVacancies'):
        for node in ui.find(layout, name):
            if node.tag == 'ImageView' and not node.get(attr('id')):
                set_attrs(node, src='@drawable/shell_chevron', tint=MUTED,
                          layout_height='24dip', layout_width='24dip')
    tier = 'loyalty_level_view'
    ui.field(tier, background='@drawable/shell_tint', android_backgroundTint=None, foreground=None)
    ui.text(tier, 'labelBonus', 'label', text='Бонусы')
    ui.text(tier, 'bonusCount', 'title', textSize='30sp')
    ui.text(tier, 'tvLevel', 'detail', drawableEndCompat='@drawable/shell_chevron')
    ui.field(tier, 'loyaltyLevel', padding='8dip', scaleType='fitCenter')
    for name in ['ivMonopolyArrow', 'ivPushArrow']:
        ui.field(layout, name, srcCompat='@drawable/shell_chevron')
    ui.text(layout, 'tvPushTitle', 'button')
    ui.text(layout, 'tvPushDescription', 'detail', MUTED)
    for target in ('fragment_phone_change', 'fragment_email_change'):
        ui.field(target, 'tvConfirmed', textColor=INK)
    ui.field('feature_loyalty_fragment_transactions', 'tvLevelLabel', textColor=INK,
             android_backgroundTint='@color/shell_gold', fontFamily=BOLD)
    ui.field('feature_referral_onboarding_fragment', 'btnNextAlternate',
             android_backgroundTint='@color/shell_gold', tint=INK, src='@drawable/shell_chevron',
             layout_width='44dip', layout_height='44dip', padding='10dip')
    # Always retain the application's legal link and real version label.
    label = ui.find(layout, 'appVersionView')
    content = next(node for node in ui.root(layout).iter() if label in node)
    notice = ET.SubElement(content, 'TextView')
    set_attrs(notice, **typography('caption', MUTED),
              text='Global RU · Неофициальная сборка\\nНе связана с McDonald’s',
              layout_width='0dip', layout_height='wrap_content', gravity='center',
              layout_constraintTop_toBottomOf='@id/appVersionView',
              layout_constraintStart_toStartOf='parent', layout_constraintEnd_toEndOf='parent',
              layout_constraintBottom_toBottomOf='parent', paddingBottom='20dip', paddingTop='8dip')
    for name in ('appVersionView', 'legal_info_view'):
        ui.field(layout, name, layout_constraintBottom_toBottomOf=None, layout_constraintVertical_bias=None)


def checkout(ui):
    for layout in ['feature_cart_item_product', 'feature_cart_item_product_test']:
        for name in ['tvTitle', 'tvAmount', 'tvCount']:
            ui.field(layout, name, fontFamily=BOLD)
        for name in ['tvAddons', 'tvSubtitle']:
            ui.field(layout, name, fontFamily=REGULAR)
        for name, role in [('btnAdd', 'add'), ('btnRemove', 'remove')]:
            ui.field(layout, name, cornerRadius='24dip', minWidth='44dip', minHeight='44dip',
                     iconTint='@color/shell_ink', backgroundTint='@color/shell_' + role)
    ui.field('feature_cart_item_product', 'layoutProduct', background='@drawable/shell_soft_card')
    ui.text('feature_cart_item_place', 'tvAddress', 'heading')
    ui.text('feature_cart_item_place', 'tvTitleAddress', 'detail', MUTED)
    ui.text('feature_cart_item_suggestions', 'tvSuggestionsTitle', 'section')
    for name in ['tvTotalTitle', 'tvTotalAmount']:
        ui.text('feature_cart_item_total', name, 'section')
    for name in ['tvSubTotal', 'tvSubTotalName', 'tvDeliveryPrice', 'tvServiceFeeCount', 'tvDiscount']:
        ui.field('feature_cart_item_totals', name, fontFamily=REGULAR)
    for name in ['mopLayoutProceed', 'deliveryProceedLayout']:
        ui.field('feature_cart_fragment', name, background='@drawable/shell_action', minHeight='52dip')
    for name in ['tvMopTotalInfo', 'tvMopTotalPrice', 'tvDeliveryTotalInfo', 'tvDeliveryTotalPrice']:
        ui.field('feature_cart_fragment', name, fontFamily=BOLD, textColor=INK)
    order = 'feature_ordering_checkout_fragment'
    ui.text(order, 'tvContentPaymentTitle', 'section')
    for name in ['tvTotalCount', 'tvTotalLabel', 'tvEmailTitle', 'tvDispatchTitle']:
        ui.field(order, name, fontFamily=BOLD)
    ui.text(order, 'btnProceed', 'button', '@color/shell_ink', backgroundTint='@color/shell_add',
            cornerRadius='8dip', minHeight='52dip')


def apply(ui):
    rewards(ui)
    restaurants(ui)
    profile(ui)
    referral(ui)
    checkout(ui)
