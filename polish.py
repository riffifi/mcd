from pathlib import Path
import json,re
from PIL import Image
r=Path('work/res')
def replace(p,rules):
 t=p.read_text()
 for k,v in rules.items():t=t.replace(k,v)
 p.write_text(t)
replace(r/'values/colors.xml',{'#ff2f6344':'#ff65513a','#ff264f36':'#ff007354','#ff668372':'#ff70695c','name="text_secondary">#ffadadad':'name="text_secondary">#ff686868','name="preference_fallback_accent_color">#ff008577':'name="preference_fallback_accent_color">#ffffbc0d','name="feature_advent_calendar_date_color_normal">#ffdb0007':'name="feature_advent_calendar_date_color_normal">#ff292929'})
d=r/'drawable'
replace(d/'feature_ordering_search_bar_background.xml',{'#ff163421':'#ff292929'})
replace(d/'feature_ordering_search_bar_logo.xml',{'#ff292929':'#ffffffff'})
for p in d.glob('feature_referral*.xml'):replace(p,{'#ff173222':'#ff292929','#ffda520c':'#ffc08b00'})
for p in d.glob('feature_ordering_menu_items_*_ic_selected.xml'):
 replace(p,{'#ff264f35':'#ff292929','#ffdb0007':'#ff292929','#ffffbc0d':'#ff292929'})
replace(d/'feature_ordering_menu_items_selected_bg.xml',{'@color/white':'@color/bg_accent'})
for n in ['feature_start_story_preview_10','feature_stories_mop_curbside_0']:
 replace(d/(n+'.xml'),{'#ff23512f':'#ff292929'})
replace(r/'layout/feature_ordering_layout_default_search_bar.xml',{'app:tint="@color/white"':'app:tint="@color/text_primary"'})
p=r/'layout/feature_start_include_section_loyalty_authorized.xml'
replace(p,{'android:textColor="?colorAccent"':'android:textColor="@color/text_primary"','app:tint="?colorAccent"':'app:tint="@color/text_primary"','app:tint="@color/grey_d6d6d6"':'app:tint="@color/text_secondary"'})
replace(d/'feature_start_loyalty_ic_coin_stack.xml',{'#ffdb0007':'#ffffbc0d'})
for p in d.glob('feature_start_ic_label.xml'):replace(p,{'#ffffbc0d':'#ff825800'})
def shade(c):
 if not isinstance(c,list) or len(c)<3 or not all(isinstance(v,(float,int)) for v in c[:3]):return
 rgb=tuple(round(x*255) for x in c[:3])
 for old,new in [((38,79,54),(41,41,41)),((238,114,3),(219,0,7)),((251,185,26),(255,188,13)),((102,70,155),(96,67,41)),((78,51,130),(41,41,41))]:
  if sum(abs(i-j) for i,j in zip(rgb,old))<12:c[:3]=[v/255 for v in new];return
def visit(obj):
 if isinstance(obj,dict):
  if obj.get('ty') in ('st','fl') and 'c' in obj:
   val=obj['c']
   if val.get('a'):
    for f in val['k']:shade(f.get('s'));shade(f.get('e'))
   else:shade(val['k'])
  for x in obj.values():visit(x)
 elif isinstance(obj,list):
  for x in obj:visit(x)
for p in Path('latest-mcd-rus/assets').glob('bigfest*animation.json'):
 a=json.loads(p.read_text());visit(a)
 (r.parent/'assets'/p.name).write_text(json.dumps(a,separators=(',',':')))
# Match the colors in the wheel's static state and parking sign to their vectors.
for p in Path('latest-mcd-rus/res').glob('drawable*/*'):
 if p.stem not in ['feature_bigfest_onboarding_surprise','feature_stories_mop_curbside_2','feature_stories_mop_how_to_7','bigfest_banner_image','feature_bigfest_banner']:continue
 out=r/p.parent.name/p.name
 im=Image.open(out if p.stem in ('bigfest_banner_image','feature_bigfest_banner') else p).convert('RGBA')
 def repl(c):
  red,green,blue,alpha=c
  if 35<green<145 and green>red*1.32 and green>blue*1.18:
   val=round(green*.54);return (val,val,val,alpha)
  return c
 im.putdata([repl(c) for c in im.get_flattened_data()])
 im.save(out,lossless=True)
