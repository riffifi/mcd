from pathlib import Path
import re
r=Path('work/res'); d=r/'drawable'; g=Path('latest-mcd-global/res/drawable')
def write(name,s):
 p=d/(name+'.xml')
 old=(Path('latest-mcd-rus/res/drawable')/p.name).read_text()
 def size(t,k):return float(re.search('android:'+k+'="([0-9.]+)',t)[1])
 w,h=[size(old,k) for k in ('width','height')]
 W,H=[size(s,k) for k in ('viewportWidth','viewportHeight')]
 x,y=max(W,H*w/h),max(H,W*h/w)
 for k,val in [('height',str(h)+'dip'),('width',str(w)+'dip'),('viewportWidth',str(x)),('viewportHeight',str(y))]:
  s=re.sub('android:'+k+'="[^"]+"','android:'+k+'="'+val+'"',s,count=1)
 j=s.index('>',s.index('<vector'))+1
 s=s[:j]+f'<group android:translateX="{(x-W)/2}" android:translateY="{(y-H)/2}">'+s[j:].replace('</vector>','</group></vector>')
 if 'disable' in name:
  def fade(m):
   l=round(100+sum(bytes.fromhex(m[2]))/5)
   return m[1]+('%02x'%l)*3
  s=re.sub(r'(fillColor="#ff)([a-f0-9]{6})',fade,s)
 assert '@drawable' not in s
 p.write_text(s)
def use(src,*targets):
 for n in targets:write(n,(g/(src+'.xml')).read_text())
use('illustrations_table_with_food','mop_image','feature_restaurants_filters_table','ic_pickup_restaurant_dinning_table')
use('illustrations_table_with_number','feature_ordering_ic_order_card_table','feature_ordering_ic_order_snippet_table','feature_ordering_history_ic_order_item_table')
use('illustrations_counter','feature_restaurants_pick_up_icon_counter','feature_ordering_ic_order_snippet_counter_bag')
use('illustrations_walk_up','feature_restaurants_filters_express')
use('illustrations_hashbrown_and_coffee_large','feature_restaurants_filters_breakfast')
use('ic_mccafe_color_filled_32','feature_restaurants_filters_cafe')
write('feature_restaurants_filters_birthdays',(g/'monotone_icons_birthday_cake.xml').read_text().replace('#ff000000','#ffdb0007'))
use('illustrations_car_drive_thru_head_on',*[p.stem for p in d.glob('feature_ordering*curbside_in_car*.xml')])
use('illustrations_curbside_sign',*[p.stem for p in d.glob('feature_ordering*curbside_on_place*.xml')])
use('illustrations_hands_with_phone','feature_ordering_ic_order_not_paid','feature_ordering_ic_order_snippet_not_paid')
for item,icon in [('burger','single_item_hamburger'),('awards','favorite'),('offer','deals')]:
 for state,variant,color in [('selected','filled','292929'),('unselected','default','606060')]:
  t=(g/f'ic_{icon}_{variant}_32.xml').read_text()
  write(f'feature_ordering_menu_items_{item}_ic_{state}',re.sub('fillColor="#ff[0-9a-f]{6}"',f'fillColor="#ff{color}"',t))
# A takeaway bag inside a pickup compartment. The night window uses a moon and sill.
arch=re.search('<path android:fillColor="[^"]+" android:pathData="([^"]+)"',(g/'im_mcd_golden_arches.xml').read_text())[1]
def path(c,pts):return f'<path android:fillColor="#ff{c}" android:pathData="{pts}"/>'
def compartment(night):
 t='<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="120dip" android:height="100dip" android:viewportWidth="120" android:viewportHeight="100">'
 t+=path('e7e7e7','M6 88a54 4 0 1 0 108 0a54 4 0 1 0 -108 0')
 t+=path('ffbc0d','M16 10H104Q112 10 112 18V80Q112 88 104 88H16Q8 88 8 80V18Q8 10 16 10Z')
 t+=path('292929','M16 18H104V80H16Z')
 if night:
  t+=path('ffffff','M84 24C76 39 86 45 97 42C85 55 66 36 84 24M40 24l2 5 5 2-5 2-2 5-2-5-5-2 5-2zM26 40l1 3 3 1-3 1-1 3-1-3-3-1 3-1z')
  t+=path('d9dbdc','M4 76H116V84H4Z')
 else:
  t+=path('606060','M16 18L30 30V70L16 80ZM104 18L90 30V70L104 80Z')
  t+=path('ffffff','M35 21H85V24H35Z')
 t+=path('c79258','M40 42L44 45L48 42L52 45L56 42L60 45L64 42L68 45L72 42L76 45L80 42V78H40Z')
 t+=path('db0007','M40 48H80V78H40Z')
 t+=f'<group android:scaleX="0.2" android:scaleY="0.2" android:translateX="46" android:translateY="50">{path("ffbc0d",arch)}</group>'
 return t+'</vector>'
for n in ['feature_ordering_ic_order_card_locker','feature_ordering_ic_order_card_locker_disabled','feature_restaurants_pick_up_icon_locker']:write(n,compartment(False))
for p in d.glob('*night_window*.xml'):
 if p.stem.startswith(('feature_restaurants_pick_up','feature_ordering_ic_order','feature_ordering_history_ic_order')):write(p.stem,compartment(True))
write('feature_ordering_pick_up_ic_night',compartment(True))
p=r/'values/strings.xml';p.write_text(p.read_text().replace('>Экспресс Окно<','>МакЭкспресс<'))
