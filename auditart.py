from art import *
from collections import Counter
fs=[]
for p in sorted(Path('work/res').glob('drawable*/*.xml')):
 if p.name.startswith(('spay','ym_','$','abc_','m3_','design_','material_','avd_')):continue
 s=p.read_text()
 if '<vector ' not in s:continue
 if re.search('173222|da520c|ee7203|264f36|fb471f|ff6[0-9a-f]00|[a-f]f7[0-9a-f]0[0-9]|ffbc0d|db0007|referral|monopoly|bigfest|advent|delivery|courier|logo|coffee|loyalty|banner|map_pin|onboarding',s+p.name,re.I):fs.append(p)
print(len(fs))
out=Image.new('RGB',(900,75*((len(fs)+11)//12)),'#ddd')
for i,p in enumerate(fs):
 try:a=render(p,74,56)
 except:continue
 x=i%12*75;y=i//12*75;out.paste(a,(x,y),a);ImageDraw.Draw(out).text((x,y+56),str(i),fill='black')
out.save('inspection/final-vectors.jpg',quality=92);open('inspection/asset-index','w').write('\n'.join(p.stem for p in fs))
