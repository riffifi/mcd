"""Draw two filled paths without Android's clipping of stroked mask bounds."""
import json,math
from pathlib import Path
def lerp(a,b,t):return [x+(y-x)*t for x,y in zip(a,b)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def split(c,t):
 a,b,d,e=c
 ab,bd,de=lerp(a,b,t),lerp(b,d,t),lerp(d,e,t)
 p,q=lerp(ab,bd,t),lerp(bd,de,t)
 m=lerp(p,q,t)
 return [a,ab,p,m],[m,q,de,e]
def mirror(c):return [[140-x,y] for x,y in reversed(c)]
# Paired outline segments use the global icon's cubic control points.
outer=[[[0,122.497],[0,54.849],[17.633,0],[39.378,0]],
 [[39.378,0],[51.747,0],[62.785,16.482],[70.05,42.26]],
 [[70.05,42.26],[75.44,61.4],[78.756,86.1],[78.756,113.75]]]
inner=[[[17.503,122.497],[17.503,59.683],[27.299,8.747],[39.378,8.747]],
 *split([[39.378,8.747],[51.457,8.747],[61.254,55.78],[61.254,113.75]],.53)]
def outline(progress,right):
 o,i=outer,inner
 cuts=[0,.524,.73,1]
 if right:
  o,i=([mirror(c) for c in reversed(row)] for row in (inner,outer))
  cuts=[1-x for x in reversed(cuts)]
 def prefix(curves):
  result=[]
  for c,l,h in zip(curves,cuts,cuts[1:]):
   if progress<l and result:result.append([result[-1][-1]]*4)
   else:result.append(split(c,max(0,min(1,(progress-l)/(h-l))))[0])
  return result
 a,b=prefix(o),prefix(i)
 end,start=a[-1][-1],b[-1][-1]
 segs=a+[[end,end,start,start]]+[c[::-1] for c in reversed(b)]+[[b[0][0]]*2+[a[0][0]]*2]
 return {'c':True,'v':[s[0] for s in segs],'i':[sub(s[2],s[3]) for s in segs[-1:]+segs[:-1]],'o':[sub(s[1],s[0]) for s in segs]}
def fixed(v):return {'a':0,'k':v}
def build(source, output):
 anim=json.loads(source.read_text())
 anim['layers']=[]
 anim['op']=67
 # Ease into the first arch, slow briefly at the turn, then settle on the right.
 for side in (0,1):
  for j in range(27):
   t=26*side+j
   k=j/26
   u=k*k*(3-2*k)*.72+k*.28
   anim['layers'].append({'ty':4,'ind':len(anim['layers'])+1,'nm':['Left arch','Right arch'][side],'ip':t,'op':67 if j==26 else t+1,'st':0,'sr':1,
    'ks':{'p':fixed([640,640,0]),'a':fixed([70,61.25,0]),'r':fixed(0),'s':fixed([340,340,100]),'o':fixed(100)},
    'shapes':[{'ty':'sh','nm':'Outline','ks':fixed(outline(u,side))},{'ty':'fl','c':fixed([1,188/255,13/255,1]),'o':fixed(100),'r':1}]})
 output.write_text(json.dumps(anim,separators=(',',':')))

if __name__=='__main__':
 p=Path('work/assets/start_animation.json')
 build(p,p)
