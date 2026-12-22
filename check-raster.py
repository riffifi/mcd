from PIL import Image
from pathlib import Path
from collections import Counter
c=Counter()
for p in Path('work/res').glob('drawable*/*'):
 if p.suffix not in ['.png','.jpg','.webp','.gif'] or p.name.startswith(('abc_','ym_','spay_','common_google')):continue
 im=Image.open(p).convert('RGBA');im.thumbnail((200,200))
 n=sum(q for q,(r,g,b,a) in im.getcolors(50000) if a>140 and 32<g<120 and g>r*1.42 and g>b*1.19)
 if n>5:c[p.name]=max(c[p.name],n)
print(c.most_common(35))
