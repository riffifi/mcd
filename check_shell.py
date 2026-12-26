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
 for name in ['Dashboard','NavSkin']:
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
 for layout in ['activity_main','feature_ordering_catalog_fragment','feature_ordering_catalog_item_product','feature_start_fragment_start2','feature_ordering_product_item_description','feature_ordering_product_item_header','feature_ordering_product_fragment','feature_ordering_search_fragment','feature_last_order_address_modal_default','feature_profile_more_fragment','feature_offers_item_offer','feature_offers_item_detail_header','feature_offers_item_section_header']:
  path='res/layout/'+layout+'.xml'
  def structure(apk):
   return [l.split(' (line=')[0] for l in dump(apk,'xmltree',path).splitlines() if 'E: ' in l or 'android:id(' in l]
  actual=structure(new)
  extra={'activity_main':'NavSkin','feature_start_fragment_start2':'Dashboard'}.get(layout)
  if extra:
   matches=[l for l in actual if l.strip()=='E: prototype.'+extra]
   assert len(matches)==1
   actual.remove(matches[0])
  assert structure(base)==actual,layout
print('IDs, permissions, layout structure, Cyrillic, ruble, 10 navigation vectors passed')
print(hashlib.sha256(new.read_bytes()).hexdigest())
