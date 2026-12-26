"""Visual adapters, with no access to account, ordering or payment handlers."""
import re
from pathlib import Path

icons={
 'pbo_breakfast':'daypart_breakfast_active','filters_breakfast':'daypart_breakfast_active',
 'pbo_cafe':'mccafe_color_filled_32','filters_cafe':'mccafe_color_filled_32',
 'pbo_auto':'collect_drivethru','filters_auto':'drive_thru_default_32',
 'pbo_table':'collect_tableservice','filters_table':'collect_tableservice',
 'pick_up_icon_counter':'collect_counter','pick_up_icon_parking':'collect_curbside',
 'map_route':'directions_default_32','map_menu':'food_default_32','map_offers':'deals_default_32',
}
headings={
 'start_view_offers':('tvTitleOffers',23),
 'start_view_restaurant':('tvRestTitle',23),
 'start_view_ordering_products':('tvTitleOrdering',23),
 'loyalty_card_item_header':('tvTitle',22),
 'loyalty_item_header':('tvTitle',22),
 'restaurants_map_restaurant_header':('tvAddress',20),
 'restaurants_map_list_item':('tvAddress',16),
 'checkout_fragment':('tvContentPaymentTitle',20),
}
bold='@font/shell_bold'
regular='@font/shell_regular'
ink='#ff242424'

def apply(res,src,field,shape):
 for target,source in icons.items():
  path=res/f'drawable/feature_restaurants_{target}.xml'
  original=path.read_text()
  asset=(src/f'ic_{source}.xml').read_text()
  assert '<vector ' in asset and not re.search(r'[@?]\w+/',asset),source
  for dim in ('height','width'):
   pattern=f'android:{dim}="[^"]+"'
   asset=re.sub(pattern,re.search(pattern,original)[0],asset,count=1)
  path.write_text(asset)
 for layout,(id,size) in headings.items():
  field(layout,id,fontFamily=bold,textSize=f'{size}sp',textColor=ink)
 for layout,id in [('start_view_offers','tvMoreOffers'),('start_view_ordering_products','tvOrderingViewAll')]:
  field(layout,id,fontFamily=bold,textColor=ink,minHeight='44dip',gravity='center_vertical')
 shape('gold_card','#ffffce48',16,True)
 shape('soft_card','#fff6f6f6',16,True)
 panel='start_include_section_loyalty_authorized'
 for id in ['cardSpend','cardCollect','cardGet']:
  field(panel,id,background='@drawable/shell_'+('gold_card' if id=='cardSpend' else 'soft_card'))
 for id in ['tvBonusCount','tvBonusLabel','tvGetTitle','tvCollectTitle']:
  field(panel,id,fontFamily=bold,textColor=ink)
 field(panel,'tvBonusLoseLabel',fontFamily=regular,textColor='#ff473500')
 for id in ['tvTitle','tvAmount']:
  field('loyalty_item_transaction',id,fontFamily=bold)
 field('loyalty_item_transaction','tvDescription',fontFamily=regular)
 for id in ['btRoute','btMenu','btOffers']:
  field('restaurants_map_restaurant_header',id,background='@drawable/shell_'+('gold_card' if id=='btMenu' else 'soft_card'),
        textColor=ink,fontFamily=bold,drawablePadding='5dip')
 field('restaurants_map_service_icon','tvLabel',fontFamily=regular,textColor=ink)
 for id in ['tvPhone','tvWorkingHours','tvDistance']:
  field('restaurants_map_restaurant_content',id,fontFamily=bold)
 for layout in ['cart_item_product','cart_item_product_test']:
  for id in ['tvTitle','tvAmount','tvCount']:
   field(layout,id,fontFamily=bold)
 field('cart_item_product','layoutProduct',background='@drawable/shell_soft_card')
 for id in ['tvTotalTitle','tvTotalAmount']:
  field('cart_item_total',id,fontFamily=bold,textSize='20sp')
 for id in ['tvSubTotal','tvSubTotalName','tvDeliveryPrice','tvServiceFeeCount','tvDiscount']:
  field('cart_item_totals',id,fontFamily=regular)
 for id in ['mopLayoutProceed','deliveryProceedLayout']:
  field('cart_fragment',id,background='@drawable/shell_action',minHeight='52dip')
 for id in ['tvMopTotalInfo','tvMopTotalPrice','tvDeliveryTotalInfo','tvDeliveryTotalPrice']:
  field('cart_fragment',id,fontFamily=bold,textColor=ink)
 for id in ['tvTotalCount','tvTotalLabel','tvEmailTitle','tvDispatchTitle']:
  field('checkout_fragment',id,fontFamily=bold)
 selector=res/'color/shell_proceed.xml'
 selector.write_text('<selector xmlns:android="http://schemas.android.com/apk/res/android"><item android:state_enabled="false" android:color="#ffe5e5e5"/><item android:color="#ffffbc0d"/></selector>')
 field('checkout_fragment','btnProceed',backgroundTint='@color/shell_proceed',fontFamily=bold,textColor=ink,cornerRadius='10dip',minHeight='48dip')
 # Keep the live price image, expiration, offer terms and existing click targets.
 field('advent_banner_day_offer','tvTastyCalendar',fontFamily=bold,textColor=ink,textSize='15sp')
 for part in ['tvTakeDayOfferPart1','tvTakeDayOfferPart2']:
  field('advent_banner_day_offer',part,fontFamily=bold,textColor=ink)
 field('start_advent_state_ongoing','blockTitle',fontFamily=bold,textColor=ink,textSize='22sp')
 for name in ['feature_advent_calendar_title','feature_advent_ongoing_title','feature_advent_teaser_title','feature_advent_day_offer_title']:
  p=res/'values/strings.xml'
  s,n=re.subn(r'(<string name="'+name+'">)[^<]*',r'\1МакКалендарь',p.read_text())
  assert n==1
  p.write_text(s)
 header=res/'layout/item_advent_calendar_header.xml'
 header.write_text(header.read_text().replace('<ImageView ','<prototype.CalendarHeader '))
 import shutil
 for suffix,style in [('', 'default'),('_selected','color_filled')]:
  shutil.copyfile(src/f'ic_favorite_{style}_32.xml',res/f'drawable/shell_star{suffix}.xml')
 header=res/'layout/feature_restaurants_map_restaurant_header.xml'
 s=header.read_text()
 if 'prototype.SavedPlaces' not in s:
  s=s.replace('</merge>','<prototype.SavedPlaces android:layout_width="wrap_content" android:layout_height="48dip" android:layout_gravity="center_horizontal" android:paddingHorizontal="16dip" android:background="@drawable/shell_touch" /></merge>')
  header.write_text(s)
 search=res/'layout/fragment_restaurants_map.xml'
 s=search.read_text()
 if 'prototype.SavedPlaces' not in s:
  s=s.replace('android:orientation="vertical" android:id="@id/searchContainer"','android:orientation="horizontal" android:id="@id/searchContainer"')
  pattern=r'<androidx.appcompat.widget.SearchView android:id="@id/searchView" [^>]*/>'
  s,n=re.subn(pattern,lambda m:m[0].replace('android:layout_width="fill_parent"','android:layout_width="0dip" android:layout_weight="1"')+'<prototype.SavedPlaces android:tag="saved_list" android:layout_marginStart="6dip" android:layout_width="48dip" android:layout_height="48dip" android:background="@drawable/new_design_background_white" />',s)
  assert n==1 and 'horizontal" android:id="@id/searchContainer"' in s
  search.write_text(s)

 # Match global customization rows without altering the original checked state or choice logic.
 for layout in ['product_item_group_header','product_item_can_adds_header']:
  field(layout,'tvHeader',fontFamily=bold,textSize='19sp',textColor=ink)
 for layout in ['product_item_composition','product_item_addition']:
  field(layout,'tvTitle',fontFamily=bold,textSize='16sp',textColor=ink)
  field(layout,'ivProduct',layout_width='64dip',layout_height='64dip')
  field(layout,'mcCardView',background='#fff7f7f7')
 for id in ['tvSelectedProductTitle','tvSelectProduct']:
  field('product_item_choice_card',id,fontFamily=bold,textSize='16sp')
 field('product_item_choice_card','ivProductInfo',layout_height='44dip',layout_width='44dip',padding='8dip')
 for layout in ['product_item_choice_card','product_item_addition']:
  field(layout,'tvAdditionalPrice',fontFamily=regular,textColor='#ff565656')
 field('product_item_size_button','tvName',fontFamily=bold,textColor=ink)
 field('product_item_size_button','tvPrice',fontFamily=regular,textColor='#ff565656')
 for name,before,after in [
  ('feature_ordering_product_size_bg_selected','@color/white','#fffff3cf'),
  ('feature_ordering_product_size_bg_selected','@color/text_tertiary','#ffffbc0d'),
  ('feature_ordering_check_box_checked_frame','@color/bg_accent','#ffffbc0d'),
  ('feature_ordering_check_mark','?primaryOnColor',ink)]:
  p=res/f'drawable/{name}.xml'
  p.write_text(p.read_text().replace(before,after))
 for role,enabled,disabled in [('add','#ffffbc0d','#ffe8e8e8'),('remove','#ffffffff','#ffe8e8e8'),('ink',ink,'#ff878787')]:
  (res/f'color/shell_{role}.xml').write_text(f'<selector xmlns:android="http://schemas.android.com/apk/res/android"><item android:state_enabled="false" android:color="{disabled}"/><item android:color="{enabled}"/></selector>')
 for layout in ['cart_item_product','cart_item_product_test']:
  for id,role in [('btnAdd','add'),('btnRemove','remove')]:
   field(layout,id,cornerRadius='24dip',minWidth='44dip',minHeight='44dip',iconTint='@color/shell_ink',backgroundTint='@color/shell_'+role)
  for id in ['tvAddons','tvSubtitle']:
   field(layout,id,fontFamily=regular)
 field('cart_item_place','tvAddress',fontFamily=bold,textSize='17sp')
 field('cart_item_place','tvTitleAddress',fontFamily=regular)
 field('cart_item_suggestions','tvSuggestionsTitle',fontFamily=bold,textSize='20sp')
