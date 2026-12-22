import re,io,xml.etree.ElementTree as ET
from pathlib import Path
import cairosvg
from PIL import Image,ImageDraw
def render(p,w,h,white=False):
 e=ET.parse(p).getroot()
 def attr(a,k,d=''):return a.get('{http://schemas.android.com/apk/res/android}'+k,d)
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {attr(e,"viewportWidth")} {attr(e,"viewportHeight")}">'
 for a in e.iter('path'):
  c=attr(a,'fillColor')
  if not c.startswith('#'):continue
  c='white' if white else '#'+c[-6:]
  svg+=f'<path fill="{c}" fill-rule="{"evenodd" if attr(a,"fillType")=="evenOdd" else "nonzero"}" opacity="{attr(a,"fillAlpha","1")}" d="{attr(a,"pathData")}"/>'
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
