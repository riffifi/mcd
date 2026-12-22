from pathlib import Path
import json
from rlottie_python import LottieAnimation
from PIL import Image
fs=sorted(p for p in Path('work/assets').glob('*.json') if 'layers' in json.loads(p.read_text(encoding="utf-8-sig")))
out=Image.new('RGB',(850,len(fs)*154),'#ddd')
for row,p in enumerate(fs):
 a=json.loads(p.read_text(encoding="utf-8-sig"));print(p.name,a.get('w'),a.get('h'),a['op'],str(a['assets'][:1])[:85])
 anim=LottieAnimation.from_file(str(p))
 for col,t in enumerate((.1,.25,.5,.73,.92)):
  im=anim.render_pillow_frame(int((a['op']-a['ip'])*t),width=155,height=150)
  out.paste(im,(col*170,row*154),im)
out.save('inspection/animations.jpg',quality=95)
