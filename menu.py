from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import json,re,shutil
r=Path('work/res');s=Path('latest-mcd-rus/res');o=Path('old-mcd-rus/res')
rules={'Кидз Комбо':'Хэппи Мил','Биг Спешиал соус':'Соус Биг Тейсти','Биг Спешиал':'Биг Тейсти','Биг Хит':'Биг Мак','Чикен Хит':'Макчикен','Чикен Фреш Маффин':'Чикен Фреш МакМаффин','Фиш Бургером':'Филе-о-Фиш','Фиш Бургер':'Филе-о-Фиш','Айс Де Люкс':'Макфлурри','Гранд(?! Фри)':'Роял','Комбо':'МакКомбо','Маффин(?! апельсиновый| шоколадный| фисташковый)':'МакМаффин','Маффином':'МакМаффином','Тост':'МакТост','Тостов':'МакТостов','Утренний Ролл':'Биг Брекфаст Ролл','Наггетсы':'Чикен Макнаггетс','МакЗавтрак Макдоналдс':'МакЗавтрак','Бигфест':'МакФест','Бигфеста':'МакФеста','Стикермания':'Монополия в Макдоналдс','Стикермании':'Монополии в Макдоналдс','Вкусный':'Мак'}
def rename(t):
 t=re.sub(r'Вкусный\s+календарь','МакКалендарь',t)
 for a,b in rules.items():
  if a=='Вкусный':continue
  t=re.sub(r'\b'+a+r'\b',b,t,flags=re.I)
 return t
for f in ['products','catalog','monopoly']:
 a=json.loads((s/f'raw/{f}.json').read_text());changes=[]
 def scan(obj):
  if isinstance(obj,list):
   for x in obj:scan(x)
  elif isinstance(obj,dict):
   for k,x in obj.items():
    if k in ['name','title','description','snippetDescription'] and isinstance(x,str) and 'http' not in x:
     z=rename(x)
     if z!=x:changes.append((k,x,z));obj[k]=z
    elif isinstance(x,(list,dict)):scan(x)
 scan(a);print(f,len(changes),sum(k in ('name','title') for k,x,z in changes))
 (r/f'raw/{f}.json').write_text(json.dumps(a,ensure_ascii=False,separators=(',',':')))
 Path(f+'-changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=1))
p=r/'values/strings.xml'
t=p.read_text()
t=re.sub(r'(<string name="([^"]+)">)(.*?)(</string>)',lambda m:m[0] if any(w in m[2] for w in ('agreement','consent','rules','law_','disclaimer')) or 'http' in m[3] else m[1]+rename(m[3])+m[4],t,flags=re.S)
p.write_text(t)
p=r/'values/colors.xml';p.write_text(p.read_text().replace('name="bg_accent">#ffffbc0d','name="bg_accent">#ffdb0007'))
for n in ['common_monopoly_logo','feature_monopoly_bg_street_prize_logo']:
 shutil.copy(o/f'drawable/{n}.xml',r/f'drawable/{n}.xml')
def caption(a,label,box,bg,fg):
 x,y,w,h=[int(t) for t in box]
 draw=ImageDraw.Draw(a);draw.rounded_rectangle((x,y,x+w-1,y+h-1),radius=max(1,h//7),fill=bg)
 for pt in range(max(2,h),0,-1):
  font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',pt)
  l,u,b,v=draw.multiline_textbbox((0,0),label,font=font,spacing=1)
  if b-l<w*.91 and v-u<h*.82:break
 draw.multiline_text((x+(w-b-l)/2,y+(h-v-u)/2),label,font=font,fill=fg,align='center',spacing=1)
for p in s.glob('drawable*/*'):
 if p.suffix not in ['.png','.webp']:continue
 n=p.stem
 if not any(x in n for x in ('bigfest','monopoly','advent')):continue
 a=Image.open(p).convert('RGBA');w,h=a.size
 if 'monopoly_sticker_banner' in n:
  for x,y in {'feature_cart_monopoly_sticker_banner':[(266,67),(397,64)],'feature_cart_monopoly_sticker_banner_dff':[(385,64)],'feature_ordering_monopoly_sticker_banner':[(284,60),(425,56)],'feature_ordering_monopoly_sticker_banner_dff':[(412,56)]}[n]:
   sz=round(27*w/500);x=round(x*w/500);y=round(y*w/500)
   ImageDraw.Draw(a).rectangle((x-sz//2,y-sz//2,x+sz//2,y+sz//2),fill='black')
   icon=Image.open(r/'drawable-xxxhdpi/ic_logo_splash.webp').resize((sz,sz));a.alpha_composite(icon,(x-sz//2,y-sz//2))
 elif n in ('bigfest_banner_image','feature_bigfest_banner'):
  x,y=(.795,.552) if n=='bigfest_banner_image' else (.90,.54)
  z=int(w*(.065 if n=='bigfest_banner_image' else .033))
  ImageDraw.Draw(a).ellipse((int(w*x)-z//2,int(h*y)-z//2,int(w*x)+z//2,int(h*y)+z//2),fill='#db0007')
  a.alpha_composite(Image.open(r/'drawable-xxxhdpi/ic_logo_splash.webp').resize((z,z)),(int(w*x)-z//2,int(h*y)-z//2))
  if n=='feature_bigfest_banner':caption(a,'МакФест с Альфа-Банком\nПредложения дня',(0,h*.12,w*.55,h*.76),'#dff3ff','#292929')
 elif 'bigfest' in n and 'logo' in n:caption(a,'МакФест',(0,0,w,h),'#db0007','#ffbc0d')
 elif n in ('bg_splash_monopoly_logo','feature_start_monopoly_sticker_progress_logo'):caption(a,'МОНОПОЛИЯ',(0,0,w,h),'#db0007','white')
 elif n.startswith('img_feature_advent_thumbnail'):caption(a,'МакКалендарь',(0,0,w,h),'#db0007' if n.endswith('normal') else '#666666','white')
 elif n=='img_feature_advent_calendar_header':caption(a,'МакКалендарь',(w*.03,h*.1,w*.44,h*.8),'#db0007','white')
 else:continue
 a.save(r/p.relative_to(s),lossless=True)
