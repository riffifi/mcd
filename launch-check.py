from rlottie_python import LottieAnimation
from PIL import Image
from pathlib import Path
anim=LottieAnimation.from_file('work/assets/start_animation.json')
frames=[]
for i in range(67):
 a=anim.render_pillow_frame(i,width=800,height=800)
 bg=Image.new('RGB',a.size,'#292929');bg.paste(a,(0,0),a)
 frames.append(bg.crop((220,220,580,580)))
sheet=Image.new('RGB',(800,400))
for j,i in enumerate([5,13,20,26,33,39,46,62]):
 sheet.paste(frames[i].resize((200,200)),((j%4)*200,j//4*200))
sheet.save('inspection/launch-frames.png')
frames[0].save('launch-preview.gif',save_all=True,append_images=frames[2::2],duration=34,loop=0,disposal=2)
