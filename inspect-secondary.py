from secondary import *
items=[n for group in mapping.values() for n in group.split()]
sheet=Image.new('RGB',(600,100*((len(items)+4)//5)),'white')
for i,name in enumerate(items):
 im=render(r/'drawable'/(name+'.xml'),112,90)
 sheet.paste(im,(i%5*120,i//5*100),im)
sheet.save('inspection/secondary.png')
