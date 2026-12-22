from art import *
seen=set(Path('inspection/asset-index').read_text().splitlines())
fs=[p for p in sorted(Path('work/res').glob('drawable*/*.xml')) if not p.name.startswith(('spay','ym_','$','abc_','m3_','design_','material_','avd_')) and p.stem not in seen and '<vector ' in p.read_text()]
fs.sort(key=lambda p:-p.stat().st_size)
out=Image.new('RGB',(840,54*((len(fs)+14)//15)),'#ddd')
for i,p in enumerate(fs):
 xml=re.sub(r'android:fillColor="[@?][^"]+"','android:fillColor="#ff292929"',p.read_text())
 try:a=render(io.StringIO(xml),54,40)
 except:continue
 x=i%15*56;y=i//15*54;out.paste(a,(x,y),a);ImageDraw.Draw(out).text((x,y+39),str(i),fill='black')
out.save('inspection/extra-vectors.jpg',quality=95);Path('inspection/extra-index').write_text('\n'.join(str(p) for p in fs))
print(len(fs))
