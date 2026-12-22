from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from pathlib import Path
import re
r=Path('work/res')
for weight,slot in [('regular','book'),('bold','demi')]:
 f=TTFont('latest-mcd-global/res/font/speedeeapp_'+weight+'.ttf')
 old=TTFont('old-mcd-rus/res/font/aktivgrotesk_'+weight+'.otf')
 original=TTFont('latest-mcd-rus/res/font/tasty_gothic_'+slot+'.otf')
 initial=set(f.getBestCmap())
 for source in [old,original]:
  scale=f['OS/2'].sCapHeight/source['OS/2'].sCapHeight
  gs=source.getGlyphSet()
  for cp,name in source.getBestCmap().items():
   if cp in f.getBestCmap() or cp>65534 or cp<32:continue
   target='fallback%04X'%cp
   pen=TTGlyphPen(None)
   recording=DecomposingRecordingPen(gs);gs[name].draw(recording)
   recording.replay(TransformPen(Cu2QuPen(pen,1,reverse_direction=True),(scale,0,0,scale,0,0)))
   f['glyf'][target]=pen.glyph()
   f['hmtx'][target]=tuple(round(x*scale) for x in source['hmtx'][name])
   for table in f['cmap'].tables:
    if table.isUnicode() and table.format in (4,12):table.cmap[cp]=target
 p=r/f'font/tasty_gothic_{slot}.otf'
 f.save(p)
 c=TTFont(p).getBestCmap()
 assert initial.issubset(c) and set(original.getBestCmap()).issubset(c)
 print(weight,len(initial),len(c),c[ord('₽')])
p=r/'font/tasty_gothic.xml'
p.write_text(Path('old-mcd-rus/res/font/mcdonalds.xml').read_text().replace('aktivgrotesk_regular','tasty_gothic_book').replace('aktivgrotesk_bold','tasty_gothic_demi'))
for p in (r/'layout').glob('*.xml'):
 s=p.read_text()
 if 'appbar_background' not in s:continue
 t=re.sub('<ImageView [^>]*?actionBarItemBackground[^>]*>',lambda m:m[0].replace('tint="@color/white"','tint="@color/text_primary"'),s)
 if s!=t:p.write_text(t)
