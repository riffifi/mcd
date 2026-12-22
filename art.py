import re,io,xml.etree.ElementTree as ET
from pathlib import Path
import cairosvg
from PIL import Image,ImageDraw
def render(p,w,h,white=False,*,preview=False):
 e=ET.parse(p).getroot()
 def attr(a,k,d=''):return a.get('{http://schemas.android.com/apk/res/android}'+k,d)
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {attr(e,"viewportWidth")} {attr(e,"viewportHeight")}">'
 def draw(parent):
  parts=[]
  clips=0
  for a in parent:
   if a.tag=='group':
    x,y=attr(a,'pivotX','0'),attr(a,'pivotY','0')
    transform=f'translate({attr(a,"translateX","0")} {attr(a,"translateY","0")}) translate({x} {y}) rotate({attr(a,"rotation","0")}) scale({attr(a,"scaleX","1")} {attr(a,"scaleY","1")}) translate({-float(x)} {-float(y)})'
    parts.append(f'<g transform="{transform}">{draw(a)}</g>')
   elif a.tag=='clip-path':
    name=f'clip{id(a)}'
    parts.append(f'<defs><clipPath id="{name}"><path d="{attr(a,"pathData")}"/></clipPath></defs><g clip-path="url(#{name})">')
    clips+=1
   elif a.tag=='path':
    c=attr(a,'fillColor')
    if not c.startswith('#'):continue
    c='white' if white else '#'+c[-6:]
    parts.append(f'<path fill="{c}" fill-rule="{"evenodd" if attr(a,"fillType")=="evenOdd" else "nonzero"}" opacity="{attr(a,"fillAlpha","1")}" d="{attr(a,"pathData")}"/>')
  return ''.join(parts)+'</g>'*clips
 svg+=draw(e if preview else e.iter("path"))
 return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=(svg+'</svg>').encode()))).convert('RGBA')
if __name__=='__main__':
 import sys
 fs=[p for p in sorted(Path(sys.argv[1]+'/res/drawable').glob('*.xml')) if re.search('264f36|ee7203|fb471f|logo|mcdonalds|onboarding|launcher|pin_opened',p.name+p.read_text(),re.I) and not p.name.startswith(('$','ym','spay'))]
 out=Image.new('RGB',(960,78*((len(fs)+11)//12)),'#ddd')
 for i,p in enumerate(fs):
  try:a=render(p,77,60)
  except:continue
  x=i%12*80;y=i//12*78;out.paste(a,(x,y),a);ImageDraw.Draw(out).text((x,y+60),str(i),fill='black')
 out.save('vectors.jpg');open('vn','w').write('\n'.join(p.stem for p in fs))
