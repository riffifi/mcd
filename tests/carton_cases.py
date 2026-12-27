import sys,hashlib,json,urllib.request,os
from pathlib import Path
from PIL import Image
samples=json.loads(Path('tests/cartons.json').read_text())
for i,(url,digest) in enumerate(samples):
 p=Path(os.environ.get('CARTON_IMAGES','inspection/fries'))/f'{i}.png'
 if not p.exists():
  assert url.startswith('https://ma-prod.cdn.vkusnoitochka.ru/product/')
  with urllib.request.urlopen(url,timeout=15) as response:
   data=response.read(5000000)
  assert hashlib.sha256(data).hexdigest()==digest
  p.parent.mkdir(parents=True,exist_ok=True)
  p.write_bytes(data)
 assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
 for size in [632,390,210,140]:
  a=Image.open(p).convert('RGBA').resize((size,size)).resize((160,160),Image.Resampling.BILINEAR)
  sys.stdout.buffer.write(bytes([int(p.stem)])+Image.merge('RGBA',[a.getchannel(i) for i in 'ARGB']).tobytes())
