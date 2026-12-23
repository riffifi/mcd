from zipfile import ZipFile
from pathlib import Path
import re,subprocess
aapt=str(Path.home()/'Android/Sdk/build-tools/36.0.0/aapt')
original='latest-mcd-rus.apk'
out='McDonalds-RU-15.2.0-test.apk'
def ids(f):
 data=subprocess.check_output([aapt,'dump','resources',f])
 return set(re.findall(rb'spec resource (0x\w+) ([^ ]+): flags=',data))
a,b=ids(original),ids(out)
print('resource IDs',len(a),'missing or changed',len(a-b),'added',len(b-a),list(a-b)[:3])
assert not a-b
with ZipFile(original) as old, ZipFile(out) as new:
 assert new.testzip() is None
 keys=[k for k in old.namelist() if k.endswith(('.so','.dex'))]
 assert [k for k in keys if old.read(k)!=new.read(k)]==['classes3.dex']
 assert new.read('classes3.dex')==Path('.ui/referral.dex').read_bytes()
 assert new.read('classes5.dex')==Path('.ui/dex/classes.dex').read_bytes()
 assert b'Lru/local/mcd/Referral;' in new.read('classes3.dex')
 assert b'Lru/local/mcd/Greeting;' in new.read('classes5.dex')
 print("Confirmed referral UI and greeting code in final APK")
 print('Identical DEX and native libraries',len(keys)-1)
 for k in ['resources.arsc']+[k for k in keys if k.endswith('.dex')]:
  data=new.read(k)
  for codec in ['utf8','utf-16le']:
   count=len(re.findall('вкусно[\\s–—-]+и\\s+точка',data.decode(codec,'ignore'),re.I))
   if count:print(k,codec,'original brand literals',count)
   if k=='resources.arsc':assert not count
 print('changed assets',sum(old.read(k)!=new.read(k) for k in old.namelist() if k.startswith('assets/') and k in new.namelist()))
import json
from collections import Counter
from menu_rules import brand
from catalog import titles
def compare(x,y,field=None):
 if isinstance(y,str) and brand.search(y):
  assert field in {'legal','info_legal','partner_name'},field
 if type(x)!=type(y):raise ValueError(field)
 if isinstance(x,dict):
  assert x.keys()==y.keys()
  for k in x:compare(x[k],y[k],k)
 elif isinstance(x,list):
  assert len(x)==len(y)
  for u,v in zip(x,y):compare(u,v,field)
 elif x!=y:
  assert field in {'name','title','description','snippetDescription','heading','info_name','info_description'} and isinstance(x,str) and 'http' not in x
  assert not re.search('МакМак|Макдоналдс Макдоналдс',y)
  counts[field]+=1
with ZipFile(original) as old,ZipFile(out) as new:
 counts=Counter()
 for layout,field in titles.items():
  path='res/layout/feature_'+layout+'.xml'
  raw=new.read(path)
  import xml.etree.ElementTree as ET
  nodes=list(ET.fromstring(Path('work',path).read_text()).iter('ru.local.mcd.CatalogTitle'))
  assert len(nodes)==1 and nodes[0].get('{http://schemas.android.com/apk/res/android}id')==('@id/'+field if field else None),layout
  assert 'ru.local.mcd.CatalogTitle'.encode('utf-16le') in raw or b'ru.local.mcd.CatalogTitle' in raw
 assert b'Lru/local/mcd/CatalogNames;' in new.read('classes5.dex')
 for f in ['products','catalog','monopoly']:
  path=f'res/raw/{f}.json'
  compare(json.loads(old.read(path)),json.loads(new.read(path)))
 print('Only these bundled menu and promotion fields changed:',counts)
 assert counts['name']+counts['title']==1114
 products=json.loads(new.read('res/raw/products.json'))
 def product_names(obj):
  if isinstance(obj,dict):
   if isinstance(obj.get('name'),str):yield obj['name']
   for v in obj.values():yield from product_names(v)
  elif isinstance(obj,list):
   for v in obj:yield from product_names(v)
 names=set(product_names(products))
 assert not any(re.search("Приправа [—–-] и точка",n,re.I) for n in names)
 for expected in ('МакТост с сыром','Биг Брекфаст Ролл','Большой Завтрак','Маффин фисташковый с малиной','МакМаффин с яйцом и сыром'):
  assert expected in names,expected
 assert not any(re.search(r'МакМаффин (фисташковый|апельсиновый|шоколадный)|Утренний Ролл',n) for n in names)
 print('Breakfast and pastry names verified')
from fontTools.ttLib import TTFont
from io import BytesIO
with ZipFile(out) as apk:
 for weight,slot in [('regular','book'),('bold','demi')]:
  face=TTFont(BytesIO(apk.read('res/font/tasty_gothic_'+slot+'.otf')))
  ref=TTFont('latest-mcd-global/res/font/speedeeapp_'+weight+'.ttf')
  for key,g in ref.getBestCmap().items():
   glyph=face.getBestCmap()[key]
   assert face['hmtx'][glyph]==ref['hmtx'][g]
   assert face['glyf'][glyph].getCoordinates(face['glyf'])[0]==ref['glyf'][g].getCoordinates(ref['glyf'])[0]
  assert all(c in face.getBestCmap() for c in list(range(1040,1104))+[1025,1105,8381])
  print(weight,'verified Speedee outlines and widths, Russian alphabet and ruble coverage')
with ZipFile(out) as apk:
 for name in ('referral_home_mc','referral_profile_mc'):
  assert 'res/drawable-nodpi/'+name+'.png' in apk.namelist()
 print('Both local referral banners packaged')
from PIL import Image
with ZipFile(out) as apk, ZipFile('old-mcd-rus.apk') as old:
 for state in ('progress','success'):
  tail=f'/feature_offers_qr_{state}.gif'
  data=apk.read(next(n for n in apk.namelist() if n.endswith(tail)))
  assert data==old.read(next(n for n in old.namelist() if n.endswith(tail)))
  im=Image.open(BytesIO(data))
  for i in range(im.n_frames):im.seek(i);im.load()
  print(state,im.n_frames,'GIF frames, byte-identical to original McDonald’s animation')
 assert 'res/drawable-nodpi/mc_bonus_card.png' in apk.namelist()
with ZipFile(out) as apk:
 launch=apk.read('assets/start_animation.json')
 assert launch==Path('work/assets/start_animation.json').read_bytes()
 animation=json.loads(launch)
 layer=animation['layers'][0]
 assert layer['ks']['s']['k']==[340,340,100] and len(animation['layers'])==54 and animation['op']==67 and all('masksProperties' not in l for l in animation['layers'])
 print('Launch animation verified in package')
# Confirm that the store's former UI greens are absent from packaged color values.
import struct
with ZipFile(out) as apk:
 for k in ('resources.arsc', 'res/drawable/feature_ordering_search_bar_background.xml','res/drawable/feature_ordering_menu_items_burger_ic_selected.xml','res/drawable/feature_ordering_menu_items_loyalty_ic_selected.xml'):
  raw=apk.read(k)
  for c in ('264f35','264f36','163421','173222','2f6344','23512f','204e33'):
   assert struct.pack('<HBBI',8,0,28,int('ff'+c,16)) not in raw,(k,c)
 print('Legacy green check passed on the compiled color table, search bar and selected menu icons')

# Check the packaged path data, since different vector sizes can hide reused artwork.
import xml.etree.ElementTree as ET
with ZipFile(out) as apk:
 for service, source in [('breakfast','illustrations_hashbrown_and_coffee_large'), ('cafe','ic_mccafe_color_filled_32'), ('birthdays','monotone_icons_birthday_cake')]:
  root=ET.parse(f'latest-mcd-global/res/drawable/{source}.xml')
  paths=[p.attrib['{http://schemas.android.com/apk/res/android}pathData'] for p in root.iter('path')]
  data=apk.read(f'res/drawable/feature_restaurants_filters_{service}.xml')
  assert paths and all(p.encode() in data or p.encode('utf-16le') in data for p in paths),service
  print(service, 'verified against', source)

with ZipFile(out) as apk:
 assert b'Lru/local/mcd/CoffeeOffer;' in apk.read('classes5.dex')
 offer=apk.read('res/layout/feature_offers_item_offer.xml')
 assert any('ru.local.mcd.CoffeeOffer'.encode(enc) in offer for enc in ('utf8','utf-16le'))
 assert ET.parse('work/res/values/public.xml').find("public[@name='common_ic_appbar_logo']").get('id')=='0x7f080125'
 print('Coffee offer image view and arches resource verified')

def manifest_lines(apk_path):
 data=subprocess.check_output([aapt,'dump','xmltree',apk_path,'AndroidManifest.xml']).decode()
 lines=re.sub(r' \(line=\d+\)','',data).splitlines()
 for i,line in enumerate(lines):
  # The build tools can inline the default scheme string.
  if line.endswith('android:scheme(0x01010027)=@0x7f140ce0'):
   resources=subprocess.check_output([aapt,'dump','--values','resources',apk_path]).decode()
   assert re.search(r'resource 0x7f140ce0 [^\n]*string/ym_app_scheme:[^\n]*\n\s*\(string8\) "mcdapp"',resources)
   lines[i]=line.replace('@0x7f140ce0','"mcdapp" (Raw: "mcdapp")')
  # Apktool labels this reference as resource. The attribute ID and value are identical.
  if i and '"com.android.vending.splits"' in lines[i-1]:
   lines[i]=line.replace('android:resource(0x01010025)','android:value(0x01010025)')
 return lines
before,after=manifest_lines(original),manifest_lines(out)
main=next(i for i,l in enumerate(before) if 'activities.main.MainActivity"' in l)
start=before.index("        E: intent-filter",main)
intent=before[start:start+5]
assert 'action.MAIN' in intent[2] and 'category.LAUNCHER' in intent[4]
del before[start:start+5]
for variant in ('Classic','Night','Cream'):
 start=after.index('      E: activity-alias')
 end=next(i for i in range(start+1,len(after)) if not after[i].startswith('        '))
 alias=after[start+1:end]
 assert alias[-5:]==intent and len(alias)==11,alias
 attributes={l.strip().split('(')[0].split(':')[-1]:l.split('=',1)[1] for l in alias[:-5]}
 assert set(attributes)=={'icon','roundIcon','name','targetActivity','enabled','exported'}
 assert '".Launcher'+variant+'"' in attributes['name']
 assert '"com.apegroup.mcdonaldsrussia.activities.main.MainActivity"' in attributes['targetActivity']
 assert attributes['exported'].endswith('0xffffffff')
 assert attributes['enabled'].endswith('0xffffffff' if variant=='Classic' else '0x0')
 assert attributes['icon']==attributes['roundIcon'] and attributes['icon'].startswith('@0x7f11')
 del after[start:end]
assert before==after
print('Manifest comparison passed, including permissions, activities, providers and intent filters')

def compiled_layout(name):
 return subprocess.check_output([aapt,'dump','xmltree',out,'res/layout/'+name+'.xml']).decode()
hosts=0
for p in Path('work/res/layout').glob('*.xml'):
 if 'VpnBannerFragment' not in p.read_text():continue
 host=compiled_layout(p.stem).split('VpnBannerFragment"',1)[1].split('E: ')[0]
 assert 'android:visibility(0x010100dc)=(type 0x10)0x2' in host or 'android:visibility(0x010100dc)=(type 0x11)0x2' in host,p
 hosts+=1
assert hosts==8
assert 'ru.local.mcd.RewardNavigation' in compiled_layout('feature_offers_fragment_awards')
with ZipFile(out) as apk:
 assert b'Lru/local/mcd/DevMenu;' in apk.read('classes5.dex')
print('Developer menu, awards toolbar and eight hidden VPN banner hosts verified')

with ZipFile(out) as apk:
 for dex in ('classes3.dex','classes5.dex'):
  assert b'Lru/local/mcd/PlatformFix;' in apk.read(dex)
 assert b'Landroid/location/LocationManager;' in apk.read('classes5.dex')
 print('Location adapter present in repository and UI bytecode')
assert 'ru.local.mcd.ProductDescription' in compiled_layout('feature_ordering_product_item_description')
with ZipFile(out) as apk:
 assert b'Lru/local/mcd/ProductCopy;' in apk.read('classes5.dex')
for layout in ('common_product_image','feature_ordering_product_item_choice_card'):
 assert 'ru.local.mcd.CartonImage' in compiled_layout(layout)
print('Product image and combo choice artwork verified in packaged layouts')

def tree(path):
 return subprocess.check_output([aapt,'dump','xmltree',out,'res/'+path+'.xml']).decode()

resources=subprocess.check_output([aapt,'dump','--values','resources',out]).decode()
assert 'color/ic_launcher_background_mcdapp: t=0x1c d=0xffffffff' in resources
assert 'android:fillColor(0x01010404)=(type 0x1c)0xffffbc0d' in tree('drawable/ic_launcher_foreground_ny_mcdapp')
assert "application: label='Макдоналдс'" in subprocess.check_output([aapt,'dump','badging',out]).decode()
assert 'E: ru.local.mcd.CalendarHeader' in tree('layout/item_advent_calendar_header')
assert 'E: ru.local.mcd.SearchBar' in tree('layout/feature_ordering_search_fragment')
with ZipFile(out) as apk:
 assert b'Lru/local/mcd/SearchBar;' in apk.read('classes3.dex')
 assert b'Lru/local/mcd/PlayMenu;' in apk.read('classes5.dex')
print('Verified launcher name, white background, gold arches, calendar header, search and preview')
assert tree('layout/feature_ordering_catalog_item_product').count('E: ru.local.mcd.MenuPrice')==2
cart=tree('layout/feature_cart_fragment')
for control in ('0x7f0b04ee','0x7f0b0236'):  # pickup and delivery
 node=cart.split('android:id(0x010100d0)=@'+control)
 assert len(node)==2 and node[0].rsplit('E: ',1)[-1].startswith('LinearLayout '),control
for layout,kind,count in [('ordering_checkout_fragment','Payment',1),('ordering_checkout_cart_total_fragment','Payment',1),('ordering_payment_retry_fragment','Payment',1)]:
 xml=tree('layout/feature_'+layout)
 assert len([l for l in xml.splitlines() if 'ru.local.mcd.PriceMode$'+kind in l])==count
with ZipFile(out) as apk:
 dex=apk.read('classes5.dex')
 assert b'Lru/local/mcd/PriceMode$Proceed;' not in dex and b'Lru/local/mcd/PriceMode$Payment;' in dex
 assert b'Lru/local/mcd/MenuPreview;' not in dex and b'Lru/local/mcd/TrialCart;' not in dex
print('Original cart layouts, both proceed controls, payment and retry verified. No custom cart.')
for layout,count in {'ordering_checkout_fragment':2,'ordering_checkout_cart_total_fragment':2,
 'cart_fragment':4,'cart_item_product':2,'cart_item_product_test':1,
 'cart_item_total':2,'cart_item_totals':2,'ordering_product_fragment':1,
 'cart_recommended_item':1,'ordering_product_item_size_button':1,
 'ordering_product_item_addition':1,'ordering_product_item_choice_card':1,
 'cart_product_item_choice_card':1,'catalog_item_product_header':1,
 'catalog_item_product':1,'cart_catalog_item_product':2,'pick_product_item_product':1}.items():
 assert tree('layout/feature_'+layout).count('E: ru.local.mcd.MenuPrice')==count,layout
assert tree('layout/feature_ordering_catalog_fragment').count('E: ru.local.mcd.MenuMark')==2
with ZipFile(out) as apk:
 assert all(b'observeUnits' in apk.read(k) for k in ('classes3.dex','classes5.dex'))
print('Verified menu header, unit price, product details, cart row and summed quantity bindings')
