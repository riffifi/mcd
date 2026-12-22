from PIL import Image,ImageDraw
from pathlib import Path
import re
files={p.stem:p for p in sorted(Path('latest-mcd-rus/res').glob('*/*')) if p.suffix in ('.webp','.png','.jpg') and not p.stem.startswith(('abc','ym_','spay','common_google','notification','hms'))}
lst=list(files.values())
out=Image.new('RGB',(900,80*((len(lst)+11)//12)),'#bbbbbb')
for i,p in enumerate(lst):
 a=Image.open(p).convert('RGBA');a.thumbnail((74,61));x=i%12*75;y=i//12*80;out.paste(a,(x,y),a);ImageDraw.Draw(out).text((x,y+60),str(i),fill='black')
out.save('sheet.jpg');open('names','w').write('\n'.join(map(str,lst)));print(len(lst))
