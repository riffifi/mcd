from PIL import Image,ImageChops
from pathlib import Path
from art import render
out=Path('inspection')
def mask(im):
 r,g,b=im.convert('RGB').split()
 return ImageChops.subtract(r,b).point(lambda x:255 if x>120 else 0)
def normalize(m):
 return m.crop(m.getbbox()).resize((280,245)).point(lambda x:255 if x>127 else 0)
def last(path):
 a=Image.open(path)
 frames=[a.crop((x,y,x+180,y+180)) for y in range(0,a.height,180) for x in range(0,a.width,180)]
 frame=max(frames,key=lambda f:mask(f).histogram()[255])
 return frame
ref=normalize(render(Path('latest-mcd-global/res/drawable/im_mcd_golden_arches.xml'),280,245).getchannel('A'))
sheet=Image.new('RGB',(360,180))
for i,name in enumerate(('phone-launch-before.png','phone-launch.png')):
 f=last(out/name);sheet.paste(f,(180*i,0))
 m=normalize(mask(f))
 diff=ImageChops.difference(m,ref).histogram()[255]
 print(name,'silhouette difference as share of reference area',round(100*diff/ref.histogram()[255],2),'%')
sheet.save(out/'launch-comparison.png')
