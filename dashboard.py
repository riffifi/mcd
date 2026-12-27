"""Native feed and calendar presentation. The original adapter supplies the data."""
from shell_theme import (attr, set_attrs, typography, shape, resource, WHITE, INK,
                         BOLD, REGULAR, MUTED, CANVAS, GOLD)
from shell_art import icon


def calendar(ui, src):
    for key in ('calendar_title', 'ongoing_title', 'teaser_title', 'day_offer_title'):
        resource(ui.res, 'string', 'feature_advent_' + key, 'МакКалендарь')
    resource(ui.res, 'string', 'feature_advent_ongoing_calendar_btn', 'Календарь скидок')
    resource(ui.res, 'string', 'feature_advent_ongoing_daily_offer_label', 'Акция дня')
    resource(ui.res, 'color', 'feature_advent_calendar_date_color_normal', INK)

    # A compact, accessible header. Neither the calendar grid nor the feed
    # uses the baked-in screenshot of Russian text from the original header.
    icon(src / 'im_sq_m_deals.xml', ui.res, 'shell_intro_art', (88, 88))
    (ui.res / 'layout/shell_calendar_intro.xml').write_text("""\
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent" android:layout_height="wrap_content"
    android:background="@drawable/shell_tint" android:gravity="center_vertical"
    android:orientation="horizontal" android:padding="16dip">
    <LinearLayout android:layout_width="0dip" android:layout_height="wrap_content"
        android:layout_weight="1" android:orientation="vertical">
        <TextView android:tag="title" style="@style/Shell_heading"
            android:layout_width="match_parent" android:layout_height="wrap_content"
            android:text="Скидки на месяц"/>
        <TextView android:tag="body" style="@style/Shell_detail" android:lineSpacingExtra="2sp"
            android:layout_width="match_parent" android:layout_height="wrap_content"
            android:layout_marginTop="6dip"
            android:text="Планируй заранее и ищи дни со 100% кэшбэком."/>
    </LinearLayout>
    <ImageView android:src="@drawable/shell_intro_art" android:scaleType="fitCenter"
        android:layout_width="80dip" android:layout_height="80dip"
        android:layout_marginStart="8dip" android:importantForAccessibility="no"/>
</LinearLayout>""")
    for layout in ('item_advent_calendar_header', 'fragment_advent_calendar'):
        targets = [node for node in ui.root(layout).iter()
                   if node.get(attr('src')) == '@drawable/img_feature_advent_calendar_header']
        assert len(targets) == 1
        node = targets[0]
        node.tag = 'prototype.CalendarHeader'
        set_attrs(node, src=None, adjustViewBounds=None, app_shapeAppearanceOverlay=None,
                  layout_marginBottom='12dip')
    ui.text('item_advent_calendar_month_category', None, 'heading', INK)
    ui.text('item_advent_calendar_rules', None, 'detail', MUTED,
            gravity='center_vertical', minHeight='44dip')
    ui.field('item_advent_calendar_day', cardCornerRadius='12dip')
    ui.field('item_advent_calendar_day', 'tvDate', fontFamily=BOLD)
    block = 'feature_start_advent_state_ongoing'
    ui.field(block, background=WHITE, layout_height='wrap_content')
    ui.text(block, 'blockTitle', 'section', gravity='start|center_vertical',
            layout_marginHorizontal='0dip', layout_marginTop='0dip')
    ui.text(block, 'btnAdventCalendar', 'label', background='@drawable/shell_gold_card',
            drawableTopCompat='@drawable/shell_calendar', drawablePadding='8dip',
            layout_constraintWidth_percent='0.42', layout_marginTop='12dip',
            layout_marginBottom='0dip', layout_constraintStart_toStartOf='parent',
            minHeight='104dip', paddingTop='14dip', paddingBottom='14dip',
            paddingHorizontal='8dip', shadowRadius=None)
    ui.text(block, 'btnHowToUse', 'caption', layout_marginTop='8dip', minHeight='44dip',
            background='@drawable/shell_soft_card', layout_marginEnd='0dip',
            layout_constraintEnd_toEndOf='@id/btnAdventCalendar',
            layout_constraintEnd_toStartOf=None, layout_marginBottom='0dip')
    ui.field(block, 'containerDailyOffer', background='@drawable/shell_border',
             layout_marginTop='12dip', layout_marginStart='10dip', layout_marginEnd='0dip')
    ui.field(block, 'cardDailyOffer', background=WHITE, cardCornerRadius='8dip', showShadow='false')
    ui.text(block, 'labelDailyOffer', 'label', drawableRightCompat='@drawable/shell_chevron',
            gravity='center', layout_marginBottom='2dip')
    ad = 'feature_advent_banner_day_offer'
    ui.field(ad, cardCornerRadius='12dip', showShadow='false')
    set_attrs(ui.root(ad)[0], background='@drawable/shell_tint')
    ui.text(ad, 'tvTastyCalendar', 'label')
    ui.text(ad, 'tvExpiringTime', 'caption')
    ui.text(ad, 'tvTakeDayOfferPart1', 'heading')
    ui.text(ad, 'tvTakeDayOfferPart2', 'heading')


def apply(ui, src):
    greeting = 'feature_start_view_active_ordering'
    ui.text(greeting, 'tvTitle', 'title', layout_constraintEnd_toEndOf='parent',
            layout_constraintHorizontal_bias='0', maxLines='2', gravity='start',
            includeFontPadding='false', lineSpacingExtra='2sp')
    for layout, title in [('offers', 'tvTitleOffers'), ('restaurant', 'tvRestTitle'),
                          ('ordering_products', 'tvTitleOrdering')]:
        ui.text('feature_start_view_' + layout, title, 'section')
    for layout, name in [('offers', 'tvMoreOffers'), ('ordering_products', 'tvOrderingViewAll')]:
        ui.text('feature_start_view_' + layout, name, 'label', minHeight='44dip', gravity='center_vertical')
    ui.text('feature_start_view_awards', 'tvTitleAwards', 'section')
    ui.text('feature_start_view_awards', 'tvMoreAwards', 'label', minHeight='44dip')
    # Keep both the user's actual award count and the original navigation.
    awards = 'feature_offers_layout_awards'
    ui.field(awards, 'layoutAwardsClickable', background='@drawable/shell_tint',
             minHeight='56dip', paddingStart='16dip', paddingEnd='80dip',
             paddingVertical='8dip', layout_marginHorizontal='16dip',
             layout_marginBottom='8dip', elevation='0dip')
    ui.text(awards, 'tvAwardsLabel', 'caption')
    ui.text(awards, 'tvAwardsTitle', 'button')
    ui.text(awards, 'tvAwardsCount', 'tab', WHITE, background='@drawable/shell_count',
            layout_marginStart='8dip', layout_marginEnd='4dip')
    ui.field(awards, 'ivAwardsImageOne', srcCompat='@drawable/shell_chevron',
             layout_height='22dip', layout_width='22dip', tint=INK)
    ui.field(awards, 'ivAwardsImageTwo', layout_width='54dip', layout_height='48dip',
             layout_gravity='end|center_vertical', layout_marginEnd='30dip',
             layout_marginBottom='4dip', scaleType='fitCenter', importantForAccessibility='no')
    for layout in ('feature_start_fragment_start2', 'feature_offers_fragment_offer_sections'):
        ui.field(layout, 'recyclerView', paddingBottom='72dip', clipToPadding='false')
    calendar(ui, src)
    order_cards(ui)


def order_cards(ui):
    # The original artwork carried clear space for a label at the top. Give
    # the new illustrations their own area so text never overlays the food.
    for layout in ['feature_start_view_ordering', 'feature_ordering_catalog_view_location']:
        ui.text(layout, 'tvTitleOrdering', 'section')
        for kind, label in [('Ordering', 'В ресторане'), ('Delivery', 'Доставка')]:
            card = ui.field(layout, 'cv' + kind, cardCornerRadius='12dip',
                            background='@drawable/shell_soft_card', showShadow='false',
                            layout_marginTop='12dip', elevation='0dip')
            for child in card:
                if child.tag == 'ImageView':
                    set_attrs(child, scaleType='fitCenter', paddingTop='42dip',
                              paddingBottom='10dip', paddingHorizontal='12dip',
                              importantForAccessibility='no')
                elif child.tag.endswith('ScalableTextView'):
                    set_attrs(child, **typography('button'), text=label, layout_margin='14dip',
                              app_textSizeMax='17dip', app_textSizeMin='12dip')
    ui.field('feature_banners_item_banner', cardCornerRadius='12dip',
             showShadow='false', background=CANVAS)
