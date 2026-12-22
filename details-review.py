from art import *
d=Path('work/res/drawable')
fs=[p for p in sorted(d.glob("*.xml")) if re.search("order_card|order_snippet|order_item|tabler|cup|coffee|_night|_pbo_|locker|curbside|pick_up|order_restaurant|_restaurant_|_ic_order_|restaurant_channel|ic_info_black",p.name) and "<vector " in p.read_text() and not p.name.startswith(("ym_","spay_"))]
Path("inspection/detailnames").write_text(chr(10).join(p.stem for p in fs))
out=Image.new('RGB',(900,145*((len(fs)+5)//6)),'#f4f4f4')
for i,p in enumerate(fs):
 try:im=render(p,144,122)
 except:continue
 x=i%6*150;y=i//6*145;out.paste(im,(x,y),im);ImageDraw.Draw(out).text((x,y+120),str(i)+' '+p.stem[-17:],fill='#292929')
out.save('inspection/details.png')