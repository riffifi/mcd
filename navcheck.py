from art import *
r=Path('work/res');d=r/'drawable'
a=Image.new('RGB',(500,355),'#f7f7f7')
for j,tab in enumerate(['start','offers','menu','map','more']):
 refs=re.findall('android:drawable="@drawable/([^"]+)"',(d/f'ic_{tab}_selector.xml').read_text())
 for i,n in enumerate(refs):
  b=render(d/(n+'.xml'),64,64);a.paste(b,(17+j*100,8+74*i),b)
b=Image.open(r/'drawable-nodpi/mc_bonus_card.png');b.thumbnail((300,150));a.paste(b,(92,177),b);a.save('inspection/navigation.png')
