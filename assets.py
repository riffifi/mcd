from art import *
from PIL import ImageFont
r=Path('work/res');g=Path('latest-mcd-global/res/drawable')
icons={'bag':'feature_loyalty_ic_empty feature_ordering_pick_up_ic_at_counter_in_bag','combo_meal':'feature_loyalty_ic_no_offers ic_loyalty_transaction_empty','tag_with_logo':'feature_loyalty_ic_offer','tray_with_food_stacked':'feature_ordering_pick_up_ic_at_counter_on_tray','map_pin_with_logo':'feature_restaurants_map_pin_closed','scooter_delivery':'feature_cart_ic_delivery_disable_32 feature_ordering_history_card_delivery feature_ordering_ic_delivery_24_inactive feature_ordering_ic_delivery_channel_24 feature_ordering_ic_delivery_disable_32 feature_ordering_ic_order_card_delivery_order_canceled feature_ordering_ic_order_card_no_courier feature_ordering_ic_order_snippet_delivery_order_canceled feature_ordering_ic_order_snippet_no_courier feature_restaurants_pbo_delivery'}
for p in (r/'drawable').glob('feature_ordering*disabled.xml'):
 for word,icon in [('counter_bag','bag'),('counter_tray','tray_with_food_stacked'),('mcauto','car_drive_thru')]:
  if word in p.stem:icons[icon]=icons.get(icon,'')+' '+p.stem
for icon,names in icons.items():
 for n in names.split():
  p=r/'drawable'/(n+'.xml')
  t=(g/('illustrations_'+icon+'.xml')).read_text()
  for k in ['width','height']:
   pat='android:'+k+'="[^"]+"'
   if m:=re.search(pat,p.read_text()):t=re.sub(pat,m[0],t,count=1)
  if re.search('empty|closed|disable|inactive|no_offers|canceled|no_courier|history_card|pbo_delivery',n):
   def gray(m):
    rgb=bytes.fromhex(m[2]);v=round(114+sum(rgb)/6)
    return m[1]+('%02x'%v)*3
   t=re.sub(r'(fillColor="#ff)([a-f0-9]{6})',gray,t)
  if 'channel_24' in n:t=re.sub(r'fillColor="#ff[a-f0-9]{6}"','fillColor="#ffffffff"',t)
  p.write_text(t)
# Local referral art avoids repeating time-limited offers or embedding prices.
out=r/'drawable-nodpi';out.mkdir(exist_ok=True)
for profile in (False,True):
 w,h=(1200,504) if profile else (1200,514)
 a=Image.new('RGB',(w,h),'#fff4d5')
 draw=ImageDraw.Draw(a)
 draw.ellipse((740,-130,1390,490),fill='#ffbc0d')
 img=render(g/'illustrations_combo_meal.xml',430 if not profile else 255,390 if not profile else 230)
 a.paste(img,(743 if not profile else 788,55 if not profile else 24),img)
 for y,slot,txt,size in [(43,'demi','Приведи друга' if profile else 'Вместе вкуснее',77),(151,'book','Поделись промокодом',48),(212,'book','и получай бонусы',48)]:
  draw.text((55,y if profile else y+72),txt,font=ImageFont.truetype(str(r/f'font/tasty_gothic_{slot}.otf'),size),fill='#292929')
 name='referral_profile_mc' if profile else 'referral_home_mc'
 if profile:
  a=a.convert('RGBA');mask=Image.new('L',a.size);ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius=56,fill=255);a.putalpha(mask)
 a.save(out/(name+'.png'))
 p=r/'layout'/('feature_profile_more_fragment.xml' if profile else 'feature_start_referral_view.xml')
 key='android:id="@id/'+('referralBannerImage' if profile else 'iv_image')+'"'
 s=p.read_text()
 if name not in s:p.write_text(s.replace(key,key+' android:foreground="@drawable/'+name+'" android:foregroundGravity="fill"'))
p=r/'layout/common_progress_button.xml'
s=p.read_text().replace('android:id="@id/button" android:layout_width','android:id="@id/button" android:textColor="@color/text_primary" android:layout_width')
p.write_text(s)
for p in r.glob('drawable-*/feature_bigfest_onboarding_start.webp'):
 w,h=Image.open(p).size
 a=Image.new('RGBA',(w,h))
 draw=ImageDraw.Draw(a)
 draw.rounded_rectangle((.115*w,.355*h,.885*w,.645*h),radius=.05*h,fill='#ffbc0d')
 draw.text((w/2,h/2),'МакФест',font=ImageFont.truetype(str(r/'font/tasty_gothic_demi.otf'),int(w*.144)),anchor='mm',fill='#292929')
 a.save(p,lossless=True)
