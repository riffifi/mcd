from art import *
from PIL import ImageFont
r=Path('work/res')
g=Path('latest-mcd-global/res/drawable')
mapping={
'illustrations_bag':'common_ic_feature_ban_offers feature_ordering_history_ic_order_snippet_refund feature_ordering_ic_order_snippet_declined feature_ordering_ic_order_declined feature_ordering_ic_order_refund feature_ordering_ic_no_awards',
'illustrations_combo_meal':'feature_cart_offer_placeholder feature_ordering_offer_placeholder common_product_placeholder feature_offers_ic_no_offers feature_ordering_ic_empty_search',
'illustrations_scooter_delivery':'feature_ordering_ic_order_not_delivered',
'illustrations_map_pin_with_logo':'feature_ordering_geo_point_gray feature_ordering_rest_closed',
'illustrations_hashbrown_and_coffee_medium':'feature_subscription_placeholder_cup',
'ic_deals_default_32':'feature_ordering_menu_items_offer_ic_unselected',
'ic_deals_filled_32':'feature_ordering_menu_items_offer_ic_selected',
'im_mcd_golden_arches':'feature_subscription_ic_ways_of_get',
'ic_bag_default_32':'feature_ordering_ic_info_black'}
for asset,names in mapping.items():
 for name in names.split():
  p=r/'drawable'/(name+'.xml')
  old=(Path('latest-mcd-rus/res/drawable')/p.name).read_text()
  t=(g/(asset+'.xml')).read_text()
  assert '@drawable/' not in t
  for k in ('width','height'):
   pat='android:'+k+'="[^"]+"'
   t=re.sub(pat,re.search(pat,old)[0],t,count=1)
  if asset.startswith('illustrations'):
   def gray(m):
    rgb=bytes.fromhex(m[2]);v=round(114+sum(rgb)/6)
    return m[1]+('%02x'%v)*3
   t=re.sub(r'(fillColor="#ff)([a-f0-9]{6})',gray,t)
  elif asset=='im_mcd_golden_arches':t=t.replace('#ffffbc0d','#ffadadad')
  elif asset=='ic_deals_default_32':t=t.replace('#ff292929','#ff606060')
  p.write_text(t)
p=r/'drawable-nodpi/img_feature_widget_loyalty_preview.png'
a=Image.open('latest-mcd-rus/res/drawable-nodpi/'+p.name).convert('RGBA')
draw=ImageDraw.Draw(a)
draw.rectangle((440,35,584,185),fill='white')
logo=render(g/'im_mcd_golden_arches.xml',100,92)
a.alpha_composite(logo,(458,61))
for y in range(a.height):
 for x in range(435):
  red,green,blue,alpha=a.getpixel((x,y))
  if red>green+6 and green>blue+4:
   base=(255,188,13) if x<173 and y<200 or x>240 and y>420 else (41,41,41)
   mix=min(1,(255-blue)/251)
   a.putpixel((x,y),tuple(round(255+(c-255)*mix) for c in base)+(alpha,))
a.save(p)
