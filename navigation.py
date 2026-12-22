from pathlib import Path
import shutil,re
from PIL import Image,ImageDraw,ImageFont
r=Path('work/res');d=r/'drawable';g=Path('latest-mcd-global/res/drawable')
for state in ['progress','success']:
 f=Path('drawable-nodpi')/f'feature_offers_qr_{state}.gif'
 shutil.copy(Path('old-mcd-rus/res')/f,r/f)
for tab,key in [('start','arches'),('offers','deals'),('menu','fries'),('map','location'),('more','profile')]:
 refs=re.findall('android:drawable="@drawable/([^"]+)"',(d/f'ic_{tab}_selector.xml').read_text())
 assert len(refs)==2
 for i,ref in enumerate(refs):
  src=('multicolored_icons_arches_'+['active','inactive'][i] if key=='arches' else 'ic_'+key+'_'+['filled','default'][i]+'_32')+'.xml'
  shutil.copy(g/src,d/(ref+'.xml'))
p=r/'layout/feature_start_include_section_loyalty_authorized.xml'
t=(Path('latest-mcd-rus/res/layout')/p.name).read_text()
def logo(m):
 return m[0].replace('96.0dip','0.0dip').replace('50.0dip','60.0dip').replace('@dimen/offset_20','12.0dip').replace('@dimen/offset_14','10.0dip').replace('app:srcCompat="@drawable/feature_loyalty_my_bonus"','android:layout_marginEnd="4.0dip" app:layout_constraintEnd_toStartOf="@id/ivLoyaltyInfo" app:srcCompat="@drawable/mc_bonus_card"')
t=re.sub('<ImageView android:id="@id/ivLoyaltyLogo"[^>]+>',logo,t)
t=t.replace('android:layout_marginStart="@dimen/offset_16" app:layout_constraintStart_toEndOf="@id/ivLoyaltyLogo"','android:layout_marginEnd="6.0dip" app:layout_constraintEnd_toEndOf="parent"')
p.write_text(t)
a=Image.new('RGBA',(780,370));draw=ImageDraw.Draw(a)
for txt,pt,x,y in [('Макдоналдс',119,8,0),('Бонус',148,52,168)]:
 f=ImageFont.truetype(str(r/'font/tasty_gothic_demi.otf'),pt)
 l,u,b,v=draw.textbbox((0,0),txt,font=f)
 if txt=='Бонус':draw.rounded_rectangle((4,160,b+96,361),100,fill='#ffbc0d')
 draw.text((x-l,(260 if txt=='Бонус' else 78)-(u+v)/2),txt,font=f,fill='#292929')
 print(txt,b-l)
a.save(r/'drawable-nodpi/mc_bonus_card.png')
