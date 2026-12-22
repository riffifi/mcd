from pathlib import Path
import re,json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
r=Path('work/res');d=r/'drawable';names=Path('vn').read_text().splitlines()
font=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
gs=font.getGlyphSet()
for i in [7,8,153]:
 p=d/(names[i]+'.xml');s=p.read_text()
 pen=SVGPathPen(gs);x=0
 for ch in 'Макдоналдс':
  g=gs[font.getBestCmap()[ord(ch)]]
  g.draw(TransformPen(pen,(.045,0,0,-.045,168+x,92)));x+=g.width*.045
 s=s.replace('viewportWidth="140.0"',f'viewportWidth="{x+170}"').replace('</vector>',f'<path android:fillColor="#ffffffff" android:pathData="{pen.getCommands()}"/></vector>')
 p.write_text(s)
for p in d.glob('*.xml'):
 src=Path('latest-mcd-rus/res/drawable')/p.name
 if not src.exists() or 'launcher' in p.name:continue
 s=p.read_text()
 if not '<vector ' in s or 'android:viewportWidth' not in s or s==src.read_text():continue
 try:w,h,v,b=[float(re.search('android:'+k+'="([.0-9]+)',s)[1]) for k in ('width','height','viewportWidth','viewportHeight')]
 except:continue
 if abs(w/h*b/v-1)<.04:continue
 W=max(v,b*w/h);H=max(b,v*h/w)
 s=re.sub('viewportWidth="[^"]+"',f'viewportWidth="{W}"',s)
 s=re.sub('viewportHeight="[^"]+"',f'viewportHeight="{H}"',s)
 j=s.index('>',s.index('<vector'))+1
 p.write_text(s[:j]+f'<group android:translateX="{(W-v)/2}" android:translateY="{(H-b)/2}">'+s[j:].replace('</vector>','</group></vector>'))
p=r/'values/colors.xml';p.write_text(p.read_text().replace('name="primary_yellow">@color/text_tertiary','name="primary_yellow">#ffffbc0d'))
p=r.parent/'assets/start_animation.json'
a=json.loads(p.read_text())
def fixed(x):return {'a':0,'k':x}
v=[[100.63,8.75],[122.5,122.5],[140,122.5],[100.63,0],[70,42.26],[39.38,0],[0,122.5],[17.5,122.5],[39.38,8.75],[61.25,113.75],[78.75,113.75]]
shape={'c':True,'v':v,'i':[[-12,0],[0,-63],[0,0],[22,0],[7,-26],[12,0],[0,-68],[0,0],[-12,0],[0,-58],[0,0]],'o':[[12,0],[0,0],[0,-68],[-12,0],[-7,-26],[-22,0],[0,0],[0,-63],[12,0],[0,0],[0,-58]]}
frames=[{'t':t,'s':[s,s,100],'i':{'x':[.4],'y':[1]},'o':{'x':[.3],'y':[0]}} for t,s in [(0,60),(38,445),(56,400),(105,400)]]
a['layers']=[{'ty':4,'ind':1,'nm':'Golden Arches','ip':0,'op':105,'st':0,'sr':1,'ks':{'p':fixed([640,640,0]),'a':fixed([70,61,0]),'r':fixed(0),'s':{'a':1,'k':frames},'o':fixed(100)},'shapes':[{'ty':'sh','ks':fixed(shape)},{'ty':'fl','c':fixed([1,.737,.051,1]),'o':fixed(100),'r':1}]}]
p.write_text(json.dumps(a))
p=r/'drawable-anydpi/ic_notification_icon.xml'
p.write_text((d/'common_ic_mcdonalds.xml').read_text().replace('#ffffbc0d','#ffffffff').replace('123.0dip','24.0dip').replace('140.0dip','24.0dip'))
