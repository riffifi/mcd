from pathlib import Path
import hashlib,re,subprocess,sys,zipfile
from fontTools.ttLib import TTFont
from io import BytesIO
base=Path(sys.argv[1])/'latest-mcd-rus.apk'
new=Path(sys.argv[2])
aapt=Path.home()/'Android/Sdk/build-tools/36.0.0/aapt'
def dump(path,*args):
 return subprocess.check_output([aapt,'dump',*args[:1],path,*args[1:]]).decode()
def ids(path):
 return set(re.findall(r'spec resource (0x\w+) ([^ ]+): flags=',dump(path,'resources')))
missing=ids(base)-ids(new)
assert not missing,list(missing)[:4]
assert dump(base,'permissions')==dump(new,'permissions')
with zipfile.ZipFile(base) as a,zipfile.ZipFile(new) as b:
 def files(z):
  return {n for n in z.namelist() if n.endswith(('.dex','.so')) or n.startswith('assets/')}
 assert files(a)|{'classes5.dex'}==files(b)
 assert b.read('classes5.dex')==Path('.dashboard/classes.dex').read_bytes()
 for name in ['Dashboard','NavSkin','CalendarHeader','SavedPlaces','PlaceLabel']:
  assert f'Lprototype/{name};'.encode() in b.read('classes5.dex')
 for f in files(a):assert a.read(f)==b.read(f),f
 print(len(files(a)),'unchanged code, library and asset files')
 assert b.testzip() is None
 for weight in ['bold','regular']:
  font=TTFont(BytesIO(b.read('res/font/shell_'+weight+'.ttf')))
  assert all(ord(c) in font.getBestCmap() for c in 'Ёё₽'+''.join(map(chr,range(1040,1104))))
 for name in ['start','offers','menu','map','more']:
  for state in ['default','color_filled']:
   assert 'E: vector' in dump(new,'xmltree',f'res/drawable/shell_{name}_{state}.xml')
 import journey
 for name in journey.icons:
  path=f'res/drawable/feature_restaurants_{name}.xml'
  assert 'E: vector' in dump(new,'xmltree',path),path
  assert a.read(path)!=b.read(path),path
 source=base.parent/'latest-mcd-rus/res/layout'
 layouts=[p.stem for p in Path('.global-shell-v2/res/layout').glob('*.xml')
          if (source/p.name).read_bytes()!=p.read_bytes()]
 assert {'feature_cart_fragment','feature_ordering_checkout_fragment','feature_start_include_section_loyalty_authorized',
         'feature_restaurants_map_restaurant_header','feature_loyalty_item_transaction'}<=set(layouts)
 print('Checking',len(layouts),'modified layouts and',len(journey.icons),'service vectors')
 for layout in layouts:
  path='res/layout/'+layout+'.xml'
  def structure(apk):
   return [l.split(' (line=')[0] for l in dump(apk,'xmltree',path).splitlines() if 'E: ' in l or 'android:id(' in l]
  if layout.startswith(('feature_cart_', 'feature_ordering_checkout_', 'feature_loyalty_')):
   def actions(apk):
    return [l.strip() for l in dump(apk,'xmltree',path).splitlines()
            if re.search(r'android:(enabled|clickable|onClick|visibility|text|checked|focusable)\(',l)]
   assert actions(base)==actions(new),layout
  actual=structure(new)
  extra={'fragment_restaurants_map':'SavedPlaces','feature_restaurants_map_restaurant_header':'SavedPlaces','activity_main':'NavSkin','feature_start_fragment_start2':'Dashboard'}.get(layout)
  if extra:
   matches=[l for l in actual if l.strip()=='E: prototype.'+extra]
   assert len(matches)==1
   actual.remove(matches[0])
  if layout=='item_advent_calendar_header':
   assert len(actual)==1 and actual[0].strip()=='E: prototype.CalendarHeader'
   actual=[actual[0].replace('prototype.CalendarHeader','ImageView')]
  assert structure(base)==actual,layout
print('IDs, permissions, layout structure, Cyrillic, ruble, 10 navigation vectors passed')
print(hashlib.sha256(new.read_bytes()).hexdigest())
for name in ['shell_add','shell_remove','shell_ink']:
 xml=dump(new,'xmltree','res/color/'+name+'.xml')
 assert xml.count('E: item')==2 and 'android:state_enabled' in xml,name
for name,flag in [('feature_ordering_product_size_bg','state_selected'),('feature_ordering_check_box_button','state_checked')]:
 path='res/drawable/'+name+'.xml'
 def states(apk):
  return [line.strip() for line in dump(apk,'xmltree',path).splitlines() if 'android:state_' in line or 'android:drawable(' in line]
 assert states(base)==states(new) and flag in str(states(new)),name
print('Preserved choice states and disabled cart controls')
