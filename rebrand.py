from art import *
import json,shutil
from functools import lru_cache
R=Path('work/res'); O=Path('old-mcd-rus/res'); G=Path('latest-mcd-global/res'); S=Path('latest-mcd-rus/res')
for src in S.rglob('*.xml'):
 p=R/src.relative_to(S)
 s=src.read_text()
 if p.name=='strings.xml':
  s=re.sub('Вкусно[\\s–—-]+и\\s+точка','Макдоналдс',s,flags=re.I)
  s=re.sub(r'во (?=«?Макдоналдс)','в ',s).replace('на vkusnoitochka.ru','на сайте организатора')
  s=re.sub(r'\bАвто\b','МакАвто',s).replace('Кафе','МакКафе').replace('Мой Бонус','Макдоналдс Бонус')
  for key in ['maps_description','maps_title','menu_description','mop_title','delivery_title','loyalty_title','nearest_mcdonalds_title','nearest_mcdonalds_description']:
   name='feature_onboarding_'+key
   old=name.replace('nearest_mcdonalds','maps')
   val=re.search(f'name="{old}">([^<]+)',(O/'values/strings.xml').read_text())
   if val:s=re.sub(f'name="{name}">[^<]+',f'name="{name}">'+val[1].replace('Заказывайте','Заказывай').replace('Смотрите','Смотри'),s)
 if p.name=='colors.xml':
  s=s.replace('name="ic_launcher_background_monopoly">#ff460073','name="ic_launcher_background_monopoly">#ffdb0007').replace('name="text_tertiary">#ffee7203','name="text_tertiary">#ffac1919')
 for a,b in [('264f36','db0007'),('ee7203','ffbc0d'),('fb471f','db0007'),('ff7800','ffbc0d'),('f9d4b3','ffe59c')]:
  s=re.sub(r'(#(?:[a-f0-9]{2})?)'+a+r'\b',r'\g<1>'+b,s,flags=re.I)
 if s!=src.read_text():p.write_text(s)
names=Path('vn').read_text().splitlines()
def put(i,source):
 p=R/'drawable'/(names[i]+'.xml')
 s=source.read_text()
 for k in ['width','height']:
  pat='android:'+k+'="[^"]+"'
  if m:=re.search(pat,(S/p.relative_to(R)).read_text()):s=re.sub(pat,m[0],s,count=1)
 for ref in re.findall(r'@drawable/([^"]+)',s):
  dep=source.parent/(ref+'.xml')
  if dep.exists():
   alias='restored_'+ref.lstrip('$')
   shutil.copy(dep,p.parent/(alias+'.xml'))
   s=s.replace('@drawable/'+ref+'"','@drawable/'+alias+'"')
 p.write_text(s)
for i in [43,49,50,51,52,53,54,55,57,67,68,83,84,85,86,87,88,89,103,124,125,133,140,171,172,183,184,185]:
 src=O/'drawable'/(names[i]+'.xml')
 if src.exists():put(i,src)
for key,ids in {
 'im_mcd_golden_arches':[7,8,11,153,194],
 'ic_launcher_foreground':[196,197,198],
 'illustrations_scooter_delivery':[15,20,28,39,91,104,105,110,118,120,126,127,137,167,190],
 'illustrations_envelope_with_logo':[29],'illustrations_tag_with_logo':[63,155],
 'illustrations_combo_meal':[64,75,152,164,215],'illustrations_restaurant':[74,147],
 'illustrations_restaurant_with_pin':[92],'illustrations_counter':[95,108],
 'illustrations_tray_with_food_stacked':[96,109],'illustrations_car_drive_thru':[98,114,162,202],
 'illustrations_bag':[102,121,122,130,186,200],'illustrations_walk_up':[99,134],
 'illustrations_hashbrown_and_coffee_medium':[165],'illustrations_map_pin_with_logo':[163],
 'illustrations_hands_with_phone':[132]}.items():
 for i in ids:put(i,G/'drawable'/(key+'.xml'))
for i in [47,48]:put(i,O/'drawable/feature_loyalty_logo.xml')
@lru_cache(None)
def pic(key,w,h):
 return render(G/'drawable'/(('im_mcd_golden_arches' if key in ['arch','white'] else 'illustrations_'+key)+'.xml'),w,h,key=='white')
mapping={}
for key,idx in {'white':[262],'arch':[88,245,337],'bag':[27,31,37,45,107,134,138],'combo_meal':[25,29,33,41,51,59,106,361,362,364],'fries':[100,132,144],'counter_with_code':[24,28,32,40,52,104,135,139],'hands_with_phone':[26,30,53,55,103,136,140,143],'restaurant':[4,54,74],'scooter_delivery':[56],'hashbrown_and_coffee_medium':[133,137],'tag_with_logo':[35,36,43,44,101,102,111,115,363],'coins':[365]}.items():
 for i in idx:mapping[Path(Path('names').read_text().splitlines()[i]).stem]=key
mapping.pop(Path(Path('names').read_text().splitlines()[74]).stem)
for src in S.glob('*/*'):
 if src.suffix not in ['.png','.webp','.jpg']:continue
 p=R/src.relative_to(S);n=p.stem
 if n in ['bg_splash_slogan','bg_splash_logo'] and (O/p.relative_to(R)).exists():
  shutil.copy(O/p.relative_to(R),p);continue
 if n.startswith('ic_launcher') and 'mipmap' in str(p):
  a=Image.open(G/p.parent.name/'ic_launcher.png').convert('RGBA')
 elif n in mapping:
  w,h=Image.open(src).size;a=pic(mapping[n],w,h)
 else:continue
 a.save(p,lossless=True)
