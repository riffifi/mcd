from art import *
d=Path('work/res/drawable')
fs=[p for p in sorted(d.glob('*.xml')) if re.search(r'^(mop_image|dff_image|ic_pickup|feature_restaurants_(filters|pick_up|pbo)|feature_ordering_history_pickup|feature_ordering_pick_up_ic|feature_ordering_menu_items_.*ic_selected)',p.name)]
out=Image.new('RGB',(900,145*((len(fs)+5)//6)),'#f4f4f4')
for i,p in enumerate(fs):
 try:im=render(p,144,122,preview=True)
 except:continue
 x=i%6*150;y=i//6*145;out.paste(im,(x,y),im);ImageDraw.Draw(out).text((x,y+120),str(i)+' '+p.stem[-17:],fill='#292929')
out.save('inspection/services.png')
