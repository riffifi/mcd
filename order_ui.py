"""Native cart, fulfillment and checkout presentation for the global shell."""
from shell_theme import NS, BOLD, INK, MUTED, REGULAR, attr, set_attrs, shape, typography


def proceed(ui):
    # Cart and delivery replace the XML background at runtime, using these two
    # drawable IDs for the available and unavailable states respectively.
    shape(ui.res, 'orange_active_background', '@color/shell_add', 8, True)
    shape(ui.res, 'orange_passive_background', '@color/shell_disabled', 8)
    for layout, container, prefix in (
        ('feature_cart_fragment', 'mopLayoutProceed', 'tvMop'),
        ('feature_cart_fragment', 'deliveryProceedLayout', 'tvDelivery'),
        ('feature_cart_service_fee_fragment', 'buttonProceed', 'tvDelivery'),
        ('feature_ordering_place_order_delivery_fragment', 'deliveryProceedLayout', 'tvDelivery'),
        ('feature_ordering_shared_place_order_delivery_fragment', 'deliveryProceedLayout', 'tvDelivery'),
    ):
        ui.field(layout, container, background='@drawable/shell_action',
                 minHeight='52dip', gravity='center_vertical')
        ui.text(layout, prefix + 'TotalInfo', 'button', layout_weight='1',
                layout_marginEnd='8dip')
        # Give the exact amount its intrinsic width before measuring the label.
        ui.text(layout, prefix + 'TotalPrice', 'button', layout_width='wrap_content',
                layout_weight='0')

    # The outer ProgressButton forwards app:textColor to its nested button.
    ui.field('feature_cart_menu_action_clear', app_textColor=INK, minHeight='48dip')
    cart = 'feature_cart_fragment'
    ui.text(cart, 'tvTimingMessage', 'label', background='@color/shell_cream',
            paddingHorizontal='16dip', paddingVertical='8dip')
    ui.field(cart, 'tvTotalLimit', fontFamily=REGULAR, textSize='12sp')
    ui.text(cart, 'tvDeliveryInfo', 'detail')
    ui.text(cart, 'tvThresholdDeliveryInfo', 'label')
    ui.text(cart, 'tvSubThresholdDeliveryInfo', 'caption', MUTED)


def items(ui):
    place = 'feature_cart_item_place'
    ui.field(place, background='@drawable/shell_card', paddingVertical='16dip')
    ui.text(place, 'tvTitleAddress', 'detail', MUTED, lineSpacingExtra='0dip')
    ui.text(place, 'tvAddress', 'heading', lineSpacingExtra='1dip',
            layout_marginTop='4dip', layout_marginEnd='8dip')
    ui.text(place, 'tvCity', 'detail', MUTED, layout_marginEnd='8dip')
    ui.text(place, 'tvDistance', 'label', MUTED, layout_marginTop='4dip')
    ui.field(place, 'ivArrow', src='@drawable/shell_chevron', scaleType='centerInside',
             layout_marginEnd='0dip', layout_width='24dip')

    item = 'feature_cart_item_product'
    for layout in (item, item + '_test'):
        ui.field(layout, 'layoutProduct', background='@drawable/shell_soft_card')
        ui.field(layout, 'ivImage', layout_constraintWidth_percent='0.28',
                 layout_constraintWidth_max='104dip', layout_marginTop='8dip')
        ui.text(layout, 'tvTitle', 'button', layout_marginTop='16dip',
                layout_marginStart='8dip', layout_marginEnd='12dip', lineSpacingExtra='1dip')
        for name in ('tvSubtitle', 'tvAddons'):
            ui.text(layout, name, 'caption', MUTED, layout_marginTop='4dip',
                    layout_marginStart='8dip', layout_marginEnd='12dip', lineSpacingExtra='1dip')
        for name in ('tvTuneLabel', 'tvComboLabel'):
            ui.field(layout, name, fontFamily=BOLD, textSize='12sp', minHeight='32dip',
                     layout_marginStart='8dip', layout_marginEnd='12dip', drawablePadding='4dip')
        for name, icon in (('btnRemove', 'minus'), ('btnAdd', 'add')):
            ui.field(layout, name, app_icon='@drawable/shell_' + icon, app_iconSize='24dip',
                     minWidth='48dip', minHeight='48dip')
        ui.field(layout, 'btnRemove', layout_marginTop='12dip', layout_marginStart='4dip')
        ui.text(layout, 'tvCount', 'label', minWidth='28dip', paddingHorizontal='2dip')
        ui.text(layout, 'tvAmount', 'button', layout_width='0dip',
                layout_constraintStart_toEndOf='@id/btnAdd',
                layout_marginEnd='12dip', app_autoSizeTextType='uniform',
                autoSizeMinTextSize='12sp', autoSizeMaxTextSize='16sp')
    ui.text(item, 'tvOldAmount', 'caption', MUTED)
    # Keep the swipe action's existing red background and white tint.
    set_attrs(ui.find(item, 'layoutClear')[0], src='@drawable/shell_delete', scaleType='centerInside')

    ui.text('feature_cart_item_title', None, 'section', paddingHorizontal='16dip', paddingTop='8dip')
    ui.text('feature_cart_item_header', None, 'heading')
    ui.text('feature_cart_item_text', None, 'body', paddingHorizontal='16dip')
    ui.field('feature_cart_item_min_max_delivery', fontFamily=REGULAR, textSize='14sp')
    ui.field('feature_cart_item_total', paddingHorizontal='16dip')

    layout = 'feature_cart_item_thresholds'
    ui.text(layout, 'tvTitle', 'label')
    ui.text(layout, 'tvThresholdsDescription', 'caption', minHeight='32dip')
    # Place the goals below both the 50dp gift and the variable-length conditions.
    ui.field(layout, 'pbThresholds', layout_constraintTop_toBottomOf='@id/tvThresholdsDescription')
    ui.text(layout, 'tvProductSelectedDescription', 'caption', background='@color/shell_canvas',
            paddingVertical='14dip')
    ui.text(layout, 'tvChangeProduct', 'tab', background='@drawable/shell_touch',
            paddingVertical='14dip')


def suggestions(ui):
    # The original state lists still choose each layer according to enabled and
    # activated. Only the decorative layers change, including the disabled face.
    for face, fill, icon in (
        ('add_yellow_back_white_cross', 'gold', 'shell_add'),
        ('add_yellow_unavailable', 'disabled', 'feature_cart_plus_selector'),
        ('add_grey', 'gold', 'shell_add'),
        ('remove_grey', 'surface', 'shell_minus'),
    ):
        path = ui.res / 'drawable' / f'feature_cart_{face}.xml'
        path.write_text(f'''<ripple {NS} android:color="@color/shell_press">
    <item>
        <shape android:shape="oval">
            <size android:width="40dip" android:height="40dip"/>
            <solid android:color="@color/shell_{fill}"/>
        </shape>
    </item>
    <item android:drawable="@drawable/{icon}" android:gravity="center"
        android:width="24dip" android:height="24dip"/>
</ripple>''')
    layout = 'feature_cart_recommended_item'
    ui.field(layout, background='@drawable/shell_soft_card')
    ui.field(layout, 'titleSpace', layout_height='54sp')
    ui.text(layout, 'tvTitle', 'label', layout_marginHorizontal='8dip')
    ui.field(layout, 'tvPriceLarge', fontFamily=BOLD, textColor=INK, layout_marginStart='12dip')
    ui.field(layout, 'btAddYellow', layout_width='44dip', layout_height='44dip', padding='6dip',
             layout_marginEnd='4dip', layout_marginBottom='6dip', layout_marginTop='0dip')

    layout = 'feature_cart_catalog_item_product'
    ui.field(layout, cardCornerRadius='12dip')
    ui.text(layout, 'tvTitle', 'label', layout_marginHorizontal='8dip')
    ui.field(layout, 'titleSpace', layout_height='80sp')
    ui.text(layout, 'tvPriceSmall', 'caption', MUTED, layout_marginHorizontal='8dip')
    ui.text(layout, 'tvSize', 'caption', MUTED)
    ui.field(layout, 'tvPriceLarge', fontFamily=BOLD, textColor=INK)
    ui.text(layout, 'tvCount', 'label', layout_marginStart='8dip', layout_marginEnd='8dip')


def breakdown(ui):
    cart = 'feature_cart_item_totals'
    sheet = 'feature_ordering_checkout_cart_total_fragment'
    ui.field(cart, background='@drawable/shell_border')
    for layout in (cart, sheet):
        for field in ('tvDeliveryPriceTitle', 'tvServiceFeeTitle', 'tvBonusCountTitle',
                      'tvDiscountTitle'):
            ui.text(layout, field, 'detail', MUTED)
        for field in ('tvDeliveryPrice', 'tvServiceFeeCount', 'tvBonusCount', 'tvSubTotal',
                      'tvDiscount'):
            # Preserve the native semantic colors of reductions and points.
            ui.field(layout, field, fontFamily=BOLD, textSize='14sp')
        ui.field(layout, 'tvBonusCount', layout_marginTop='8dip')

    ui.text(cart, 'tvSubTotalName', 'detail', MUTED)
    for name in ('ivInfo', 'ivServiceFee'):
        ui.field(cart, name, srcCompat='@drawable/shell_info', tint=MUTED,
                 layout_width='20dip', layout_height='20dip', layout_marginStart='4dip')
    ui.field(cart, 'tvDiscountTitle', layout_constraintEnd_toEndOf=None,
             layout_constraintEnd_toStartOf='@id/tvDiscount', layout_marginEnd='8dip')

    subtotal, = [e for e in ui.root(sheet).iter('TextView')
                 if e.get(attr('text')) == '@string/feature_ordering_cart_subtotal_title']
    set_attrs(subtotal, **typography('detail', MUTED))
    ui.text(sheet, 'tvOldDeliveryPrice', 'caption', MUTED)
    for name in ('tvRedeemBonusesTitle', 'tvCharityFundTitle'):
        ui.text(sheet, name, 'detail', MUTED)
    for name in ('tvRedeemBonusesCount', 'tvCharityFundAmount'):
        ui.field(sheet, name, fontFamily=BOLD, textSize='14sp')
    ui.field(sheet, 'ivClose', srcCompat='@drawable/shell_clear', tint=INK)
    ui.field(sheet, 'constraintLayoutPinned', paddingHorizontal='16dip')
    ui.text(sheet, 'tvTotal', 'button')
    ui.text(sheet, 'btnProceed', 'button', '@color/shell_ink', minHeight='52dip',
            layout_marginStart='16dip')

    fee = 'feature_cart_service_fee_fragment'
    ui.text(fee, 'tvServiceFeeTitle', 'heading', layout_width='0dip',
            layout_constraintEnd_toStartOf='@id/tvServiceFeeValue')
    ui.text(fee, 'tvServiceFeeValue', 'heading')
    ui.text(fee, 'tvServiceFeeDetail', 'detail', MUTED, lineSpacingExtra='2dip')
    ui.text(fee, 'tvTotal', 'button')
    ui.field(fee, 'buttonProceed', layout_width='0dip', layout_constraintStart_toEndOf=None,
             layout_constraintStart_toStartOf='parent', layout_constraintTop_toBottomOf='@id/tvTotal')
    partner = 'feature_cart_item_delivery_price'
    ui.text(partner, 'tvPartnerTitle', 'button')
    ui.text(partner, 'tvPartnerDetails', 'caption', MUTED, layout_width='0dip',
            layout_constraintEnd_toEndOf='@id/tvPartnerTitle')
    ui.text(partner, 'tvDeliveryPrice', 'button', layout_width='wrap_content')


def fulfillment(ui):
    # Retain the original activated/disabled selector and the data-bound icons.
    # Give long Russian names a second line instead of truncating the method.
    for layout in ('feature_checkout_icon_button_item', 'feature_checkout_ways_of_get_icon_button_item'):
        # The info sheet also uses these tiles in a non-scrolling row.
        ui.field(layout, layout_height='wrap_content', minHeight='92dip')
        ui.field(layout, 'ivIcon', layout_width='40dip', layout_height='40dip',
                 layout_marginTop='8dip')
        ui.field(layout, 'tvName', fontFamily=BOLD, textSize='12sp', gravity='center',
                 layout_width='0dip', layout_marginHorizontal='6dip', maxLines='2',
                 minLines='2', layout_marginBottom='8dip', layout_marginTop='4dip')

    for method in ('counter', 'curbside', 'locker', 'mc_auto', 'night_window', 'table'):
        layout = 'feature_ordering_pick_up_info_view_' + method
        for node in ui.root(layout).iter('TextView'):
            name = node.get(attr('id'))
            if name == '@id/tvInfoTitle':
                set_attrs(node, **typography('heading'))
            elif name:
                set_attrs(node, **typography('detail'), lineSpacingExtra='2dip')
            else:
                # The list markers align to each instruction's baseline.
                set_attrs(node, **typography('label'))
    ui.text('feature_ordering_pick_up_info_fragment', 'btnDone', 'button',
            '@color/shell_ink', minHeight='52dip')


def checkout(ui):
    page = 'feature_ordering_checkout_fragment'
    ui.field(page, 'restaurantBlock', cardCornerRadius='12dip')
    ui.text(page, 'tvContentTitle', 'heading', layout_constraintEnd_toEndOf='parent')
    ui.text(page, 'tvAddress', 'button', layout_marginEnd='8dip')
    ui.text(page, 'tvSubtitle', 'detail', MUTED)
    ui.text(page, 'tvDistance', 'label', MUTED)
    for name in ('ivAddressArrow', 'ivEmail', 'ivTotalArrow'):
        ui.field(page, name, srcCompat='@drawable/shell_chevron', tint=INK)
    for name in ('llPickUp', 'clPickUpDetails', 'redeemBonusesContainer', 'charityContainer'):
        ui.field(page, name, background='@drawable/shell_border')
    ui.field(page, 'llDispatch', background='@drawable/shell_card', minHeight='56dip')
    set_attrs(ui.find(page, 'framePickUpTitle')[0], **typography('heading'))
    ui.text(page, 'tvPickUp', 'body')
    ui.field(page, 'tvPickUpWarning', fontFamily=REGULAR, textSize='14sp',
             layout_height='wrap_content', minHeight='52dip', paddingHorizontal='12dip')
    ui.field(page, 'tvDistanceWarning', fontFamily=REGULAR, textSize='14sp')
    ui.field(page, 'tvPickUpDescriptionBalloon', fontFamily=BOLD, textSize='12sp')
    ui.text(page, 'tvPickUpDescription', 'detail', MUTED)
    ui.text(page, 'tvDispatchTitle', 'button', layout_marginEnd='8dip')
    ui.text(page, 'tvDispatchValue', 'detail', drawableEndCompat='@drawable/shell_chevron')
    ui.text(page, 'tvDispatchSheetTitle', 'section')
    ui.text(page, 'tvDispatchAsap', 'body')
    ui.text(page, 'btnDispatchSelect', 'button', '@color/shell_ink', minHeight='52dip')
    ui.text('feature_ordering_checkout_dispatch_slot_item', 'tvSlotTime', 'body')
    ui.field('feature_ordering_checkout_dispatch_slot_item', minHeight='48dip')

    ui.field(page, 'btnRedeemBonusInfo', srcCompat='@drawable/shell_info', tint=MUTED,
             layout_width='32dip', layout_height='32dip', padding='4dip')
    ui.text(page, 'redeemBonusesLabel', 'detail', layout_width='0dip',
            layout_constraintEnd_toStartOf='@id/redeemBonusesCountView', layout_marginEnd='4dip')
    ui.text(page, 'redeemBonusesCountView', 'label')
    ui.text(page, 'tvEmailTitle', 'heading')
    ui.text(page, 'tvEmail', 'body')
    ui.text(page, 'tvEmailDescription', 'detail', MUTED, paddingStart='0dip', paddingEnd='0dip')
    ui.text(page, 'charityLabel', 'heading')
    ui.text(page, 'charityDescription', 'detail', MUTED)
    ui.text(page, 'charityDonationLabel', 'detail')
    ui.text(page, 'charityDonationAmount', 'label')

    # Keep the exact amount and the payment control in separate columns, even
    # when the app hides the price breakdown chevron or the text grows.
    ui.field(page, 'constraintLayoutPinned', paddingHorizontal='16dip',
             paddingTop='12dip', paddingBottom='16dip')
    ui.text(page, 'tvTotalLabel', 'detail', MUTED, layout_constraintBottom_toBottomOf=None,
            layout_constraintBottom_toTopOf='@id/tvTotalCount', layout_constraintVertical_chainStyle='packed')
    ui.field(page, 'ivTotalArrow', translationY='0dip', layout_marginStart='0dip',
             layout_width='22dip', layout_height='22dip', layout_constraintBottom_toBottomOf='@id/tvTotalLabel')
    ui.text(page, 'tvTotalCount', 'heading', layout_constraintEnd_toStartOf='@id/btnProceed',
            layout_constraintBottom_toBottomOf='parent', layout_marginEnd='8dip')
    ui.field(page, 'btnProceed', layout_constraintStart_toEndOf=None, layout_marginStart=None,
             layout_constraintTop_toTopOf='parent', layout_constraintBottom_toBottomOf='parent',
             layout_constraintWidth_percent='0.56')


def feedback(ui):
    missing = 'feature_cart_fragment_not_availale'  # original resource spelling
    ui.text(missing, 'tvTitle', 'section')
    ui.text(missing, 'tvDescription', 'detail', MUTED, lineSpacingExtra='2dip')
    ui.text(missing, 'btnPositive', 'button', '@color/shell_ink', minHeight='52dip')
    unavailable = 'feature_cart_unavailable_fragment'
    ui.text(unavailable, 'btnProceed', 'button', '@color/shell_ink', minHeight='52dip')
    ui.text(unavailable, 'tvText', 'detail', MUTED)
    product = 'feature_cart_unavailable_item_product'
    ui.field(product, background='@drawable/shell_soft_card')
    ui.text(product, 'tvTitle', 'button')
    for name in ('tvSubtitle', 'tvAddons'):
        ui.text(product, name, 'caption', MUTED)
    ui.text(product, 'btnReplace', 'label', '@color/shell_ink', minHeight='48dip',
            backgroundTint='@color/shell_add', cornerRadius='8dip')
    ui.text('feature_cart_item_replaced', 'tvText', 'detail')
    ui.text('feature_cart_replace_fragment', 'tvTitle', 'section')
    choices = 'feature_cart_replace_choices_fragment'
    ui.text(choices, 'tvTitle', 'section')
    ui.field(choices, 'btnSelect', app_textColor=INK, minHeight='52dip')
    card = 'feature_cart_product_item_choice_card'
    ui.text(card, 'tvSelectedProductTitle', 'button')
    ui.text(card, 'tvAdditionalPrice', 'detail', MUTED)
    ui.text(card, 'tvPriceDisclaimer', 'detail', MUTED)
    ui.field(card, 'ivProductInfo', src='@drawable/shell_info', tint=MUTED)

    notice = 'feature_cart_item_notification'
    ui.field(notice, background='@drawable/shell_tint')
    ui.text(notice, 'tvText', 'detail')
    ui.field(notice, 'tvAction', minHeight='40dip', gravity='center_vertical', fontFamily=BOLD)
    bonus = 'feature_cart_bonus_info_fragment'
    ui.text(bonus, 'tvInfoTitle', 'heading')
    ui.text(bonus, 'tvMessage', 'body')
    for layout in (notice, bonus):
        ui.field(layout, 'ivClose', srcCompat='@drawable/shell_clear', tint=INK,
                 layout_width='48dip', layout_height='48dip', scaleType='centerInside')


def apply(ui):
    proceed(ui)
    items(ui)
    suggestions(ui)
    breakdown(ui)
    fulfillment(ui)
    checkout(ui)
    feedback(ui)
