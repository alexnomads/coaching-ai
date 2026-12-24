import os,sys,math,json,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageOps
import numpy as np
from scipy.ndimage import label, binary_dilation
p=Path(__file__).parent
sys.path.insert(0,str(p.parent))
from render import font,txt,rect,line,wrap,fit,ease,spring,cream,ink,lime,green,gray,yellow,white,muted,F,FI,S,SB,M
W,H=720,1280; FPS=24
timings=json.loads((p.parent/'timings.json').read_text());TOTAL=timings[-1]['end']+1.6
def clamp(x):return max(0,min(1,x))
def smooth(x):x=clamp(x);return x*x*(3-2*x)
def easeout(x):return 1-(1-clamp(x))**3
def bouncy(x):x=clamp(x);return 1-math.exp(-7*x)*math.cos(x*10)
sheet=Image.open(p/'story.png').convert('RGB');w,h=sheet.size
scenes=[sheet.crop((0,0,w//2,h//2)),sheet.crop((w//2,0,w,h//2)),sheet.crop((0,h//2,w//2,h)),sheet.crop((w//2,h//2,w,h))]
client=Image.open(p/'clients.png').convert('RGB');w,h=client.size
scenes+=[client.crop((0,0,w//2,h)),client.crop((w//2,0,w,h))]
poses=Image.open(p/'poses.png').convert('RGBA');w,h=poses.size
sprites=[]
for j in range(4):
 x=j%2*w//2;y=j//2*h//2; sp=poses.crop((x,y,x+w//2,y+h//2))
 a=np.array(sp.getchannel('A')); lab,count=label(a>28); sizes=np.bincount(lab.ravel()); sizes[0]=0; keep=binary_dilation(lab==sizes.argmax(),iterations=2); a=np.where(keep,a,0).astype(np.uint8); sp.putalpha(Image.fromarray(a)); bbox=sp.getchannel('A').getbbox();sprites.append(sp.crop(bbox))
repo=[Image.open(p/f'{s}.png').convert('RGB') for s in ['marketingskills','open-seo','n8n']]
hero=Image.open(p.parent/'hero.webp').convert('RGB')
mark=Image.open(p.parent/'mark.png').convert('RGBA')
# cinematic grading + vignette caches
Y,X=np.ogrid[:H,:W]
vign=np.clip(1-0.18*((X-W/2)/(W/2))**2-0.12*((Y-H/2)/(H/2))**2,.62,1).astype(np.float32)
grad=np.zeros((H,W,4),dtype=np.uint8)
for y in range(H):
 grad[y,:,0:3]=[8,14,7];grad[y,:,3]=int(120*max(0,(y-720)/560)**1.2+40*max(0,(160-y)/160))
shade=Image.fromarray(grad,'RGBA')
def shot(idx,u,zoom=0.11,anchor=(.5,.4),drive=1):
 src=scenes[idx]; w,h=src.size
 # 2.5D dolly: different crops as the narration advances, composed to faces
 z=1+zoom*easeout(u) if drive>0 else 1+zoom*(1-easeout(u))
 cw=min(w,h*W/H)/z;ch=cw*H/W
 cx=w/2+(anchor[0]-.5)*(w-cw)*2
 cy=h/2+(anchor[1]-.5)*(h-ch)*2
 cx=max(cw/2,min(w-cw/2,cx));cy=max(ch/2,min(h-ch/2,cy))
 im=src.crop((int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))).resize((W,H),Image.Resampling.LANCZOS)
 im=Image.fromarray((np.asarray(im).astype(np.float32)*vign[:,:,None]).astype('uint8'),'RGB')
 im=im.convert('RGBA');im.alpha_composite(shade);return im
def base(dark=True):
 im=Image.new('RGBA',(W,H),ink if dark else cream);d=ImageDraw.Draw(im)
 # art-directed radial comic halftone and angular green beams
 for j in range(14):
  x=21+51*j
  for k in range(27):
   y=16+k*47
   rad=2+int(2*((j+k)%3)/2)
   d.ellipse((x-rad,y-rad,x+rad,y+rad),fill='#24341c' if dark else '#e5e2d4')
 return im
bgdark=base(True);bglight=base(False)
def sprite(im,idx,cx,by,height,angle=0):
 sp=sprites[idx];sw=int(height*sp.width/sp.height);sp=sp.resize((sw,int(height)),Image.Resampling.LANCZOS)
 if abs(angle)>.2:sp=sp.rotate(angle,Image.Resampling.BICUBIC,expand=True)
 px=int(cx-sp.width/2);py=int(by-sp.height)
 im.alpha_composite(sp,(px,py))
def shadow_card(im,x,y,w,h,fill=cream,stroke=green,r=15):
 d=ImageDraw.Draw(im)
 rect(d,(x+7,y+9,x+w+7,y+h+9),(0,0,0,125),r=r)
 rect(d,(x,y,x+w,y+h),fill,stroke,3,r=r)
 return ImageDraw.Draw(im)
def text_outline(d,xy,s,n,fill=cream,typ=F,anchor='mt',stroke_width=3,stroke_fill=ink):
 d.text(xy,s,font=font(n,typ),fill=fill,anchor=anchor,stroke_width=stroke_width,stroke_fill=stroke_fill)
def header(im,t):
 d=ImageDraw.Draw(im)
 rect(d,(38,45,208,85),ink,lime,2,r=7);txt(d,51,65,'AI COACH ALEX',17,lime,M,'lm')
 # label for reel
 rect(d,(396,45,681,85),ink,lime,1,r=7);txt(d,665,65,'GITHUB FOR MARKETERS',15,cream,M,'rm')
 # progress bar top
 rect(d,(38,98,681,103),'#253020',r=2);rect(d,(38,98,38+643*t/TOTAL,103),lime,r=2)
def caption(im,t,cue):
 d=ImageDraw.Draw(im); cap=cue['caption']; n=32; ls=wrap(cap,608,n,SB)
 # centered captions in protected bottom band, well clear of platform chrome
 h=18+len(ls)*39; top=1060-h
 rect(d,(38,top,682,1063),ink,lime,1,r=11)
 for j,s in enumerate(ls):
  txt(d,360,top+9+j*39,s,n,cream,SB,'mt')
def paper_particle(im,t,cx,cy,phase):
 # layered moving illustrated paper travelling along an eased ballistic path
 if phase<0 or phase>1:return
 x=cx+225*math.sin(phase*math.pi*.7);y=cy-150*math.sin(phase*math.pi)+120*phase
 pg=Image.new('RGBA',(104,71));d=ImageDraw.Draw(pg)
 rect(d,(7,7,92,62),cream,ink,2,r=3);rect(d,(16,16,75,22),green)
 for j in range(3):rect(d,(16,30+j*8,72-j*9,33+j*8),gray)
 pg=pg.rotate(-40+110*phase,Image.Resampling.BICUBIC,expand=True)
 im.alpha_composite(pg,(int(x-pg.width/2),int(y-pg.height/2)))
def panelcard(im,ty,title,items,cta,u):
 y=int(ty+95*(1-bouncy(u/.42)));x=45
 d=shadow_card(im,x,y,630,197,cream,green,12)
 txt(d,x+17,y+14,'WORKING PROTOTYPE  /  SAMPLE DATA',15,green,M)
 txt(d,x+17,y+42,title,34,ink,F)
 txt(d,x+17,y+90,items,23,gray,S)
 rect(d,(x+17,y+132,x+613,y+178),lime,green,1,r=7)
 txt(d,x+315,y+155,cta,24,green,SB,'mm')
def sparks(im,t,x,y,count=12):
 d=ImageDraw.Draw(im)
 for i in range(count):
  ph=(t*.8+i/count)%1
  an=i*2.399
  xx=x+math.cos(an)*ph*240;yy=y+math.sin(an)*ph*190
  r=max(1,int(5*(1-ph)))
  d.polygon([(xx-r*2,yy),(xx,yy-r*2),(xx+r*2,yy),(xx,yy+r*2)],fill=lime if i%2 else yellow)
def repo_card(im,i,dt):
 d=ImageDraw.Draw(im)
 name=['Marketing Skills','OpenSEO','n8n'][i]; use=['CAMPAIGN SUPERPOWERS','SEARCH INTELLIGENCE','WORKFLOW AUTOMATION'][i]
 txt(d,360,143,'POWER-UP / 0'+str(i+1),22,lime,M,'mt')
 txt(d,360,196,name,62,cream,F,'mt')
 txt(d,360,278,use,20,lime,SB,'mt')
 # authentic GitHub Open Graph repo card; fly in then settle, selected card lifted
 progress=bouncy(dt/.40);x=int(43+95*(1-progress));y=int(350+130*(1-progress))
 card=repo[i].resize((634,317),Image.Resampling.LANCZOS).convert('RGBA')
 if dt<.27:card=card.rotate(8*(1-clamp(dt/.27)),Image.Resampling.BICUBIC,expand=True)
 d=ImageDraw.Draw(im);rect(d,(x+8,y+12,x+640,y+329),'#294e19',r=12)
 im.alpha_composite(card,(x,y))
 d=ImageDraw.Draw(im);rect(d,(x,y,x+634,y+317),None,lime,3,r=7)
 # control card and character pop in, both operate on separate layers
 sprite(im,3,226-60*(1-easeout(dt/.48)),985,286+10*math.sin(dt*4),-2+2*math.sin(dt*3))
 d=ImageDraw.Draw(im);rect(d,(387,757,674,884),green,lime,2,r=13);txt(d,530,793,'START HERE',22,lime,M,'mt');txt(d,530,837,'Open README',25,cream,SB,'mt')
 sparks(im,dt,558,711,10)
def frame(t):
 cue=next((x for x in timings if x['start']<=t<x['end']),timings[-1]); sc=cue['scene']; st=cue['start'];u=clamp((t-st)/(cue['end']-st)); dt=t-st
 if t<0.975:
  im=bglight.copy();d=ImageDraw.Draw(im)
  # first motion beat: directional manga speed lines and charging silhouette
  for j in range(16):
   y=j*71;line(d,[(0,y),(int(90+100*math.sin(j)),y-45)],green,4)
  txt(d,360,150,'HEY,',76,ink,F,'mt');txt(d,360,240,'MARKETERS!',75,green,FI,'mt')
  sprite(im,0,360-240*(1-easeout(t/.5)),1013,665+30*math.sin(t*7))
 elif t<4.393:
  u=(t-.975)/3.418;im=shot(0,u,.16,(.49,.31))
  d=ImageDraw.Draw(im)
  # comic deck fly-in, without hiding faces
  paper_particle(im,t,40,733,clamp((t-1.42)/.92));paper_particle(im,t,240,672,clamp((t-1.96)/.92))
  if t>2:
   y=758+70*(1-easeout((t-2)/.4)); d=shadow_card(im,50,y,620,113,cream,green,9)
   txt(d,360,y+12,'47 SLIDES.',43,ink,F,'mt')
   txt(d,360,y+63,'ZERO WORKING DEMOS.',28,green,SB,'mt')
 elif t<6.08:
  im=bgdark.copy();d=ImageDraw.Draw(im)
  # a single high-impact smash cut, then hold
  for j in range(14):
   a=j*math.tau/14
   line(d,[(360+math.cos(a)*480,640+math.sin(a)*640),(360+math.cos(a)*270,640+math.sin(a)*340)],'#315421',6)
  txt(d,360,151,'WAKE UP!',90,lime,F,'mt')
  txt(d,360,261,'IT’S 2027.',66,cream,FI,'mt')
  sprite(im,1,360,1011,665*(.90+.10*bouncy((t-4.393)/.45)),angle=-3*(1-easeout((t-4.393)/.4)))
 elif t<10.878:
  u=(t-6.08)/4.8;im=shot(1,u,.12,(.53,.39));d=ImageDraw.Draw(im)
  # glowing portal treasure, staggered AI token cards
  text_outline(d,(360,157),'UNLOCK GITHUB',47,lime,F)
  for j,name in enumerate(['CLAUDE','CHATGPT','MUSE','GROK']):
   v=(t-6.7-j*.25)/.50
   if v>0:
    pr=bouncy(v); x=42+(j%2)*325; y=754+(j//2)*70+int(55*(1-pr))
    rect(d,(x,y,x+307,y+53),cream,green,3,r=9);txt(d,x+153,y+27,name,22,ink,SB,'mm')
  sparks(im,t-6.08,354,633,18)
 elif t<13.077:
  im=bglight.copy();d=ImageDraw.Draw(im)
  fit(d,"NO CODING",360,150,650,75,ink,F,True)
  fit(d,"BACKGROUND?",360,239,650,67,green,FI,True)
  d=shadow_card(im,54,340,612,146,green,lime);txt(d,76,377,'1. COPY THE REPO LINK',23,lime,M);txt(d,76,430,'2. ASK YOUR AI TO EXPLAIN IT',20,cream,SB)
  sprite(im,1,350+75*(1-easeout(dt/.4)),986,490+12*math.sin(dt*5),angle=1.5*math.sin(dt*4))
 elif sc in (2,3,4):
  idx={2:2,3:4,4:5}[sc]
  im=shot(idx,u,.09,(.50,.24 if idx>=4 else .36),drive=-1 if sc==3 else 1);d=ImageDraw.Draw(im)
  title=['RENOVATION CALCULATOR','MEMBERSHIP QUIZ','INTERACTIVE MENU'][sc-2]
  # high-fidelity mini product interaction, floating in foreground rather than fake phone
  data=[('Renovation estimate','85 m² · mid-range finishes','€38,000–€46,000'),
        ('Find your membership','Goal: get stronger · 3 days/week','Flex plan / book a trial'),
        ('Build your event menu','24 guests · seasonal menu','€45/person · request booking')][sc-2]
  d=ImageDraw.Draw(im);rect(d,(40,132,680,191),ink,lime,2,r=8);txt(d,360,161,title,29,lime,SB,'mm')
  if u>.08:panelcard(im,734,data[0],data[1],data[2],min(1,u*2.2))
 elif sc in (5,6,7):
  im=bgdark.copy();repo_card(im,sc-5,dt)
 elif sc==8:
  im=bglight.copy();d=ImageDraw.Draw(im)
  txt(d,360,156,'BUILD THE DEMO.',53,green,F,'mt')
  # Card-stack recipe: spring arrival, short offsets, count from problem to action
  for j,(num,label,detail) in enumerate([('01','FIND THE REPO','Start with the client problem'),('02','CHECK IT','Licence · upkeep · permissions'),('03','BUILD A DEMO','AI + small sample dataset')]):
   kick=dt-j*.27
   if kick>=0:
    slide=int(450*(1-bouncy(kick/.46))); y=275+j*156
    d=shadow_card(im,44+slide,y,632,132,cream,green,12)
    rect(d,(57+slide,y+14,139+slide,y+118),green,r=9);txt(d,98+slide,y+65,num,35,lime,M,'mm')
    txt(d,153+slide,y+18,label,31,ink,SB);txt(d,154+slide,y+70,detail,20,gray,S)
  sprite(im,3,469,985,215+7*math.sin(dt*4),-2)
 elif sc==9:
  im=shot(3,u,.14,(.42,.25));d=ImageDraw.Draw(im)
  rect(d,(37,132,683,259),ink,lime,3,r=12);txt(d,360,146,'MARKETERS',42,cream,F,'mt');txt(d,360,200,'WHO BUILD WIN.',44,lime,FI,'mt')
  sparks(im,dt,410,660,17)
 else:
  if t<33.7:
   im=shot(3,(t-31.12)/2.58,.08,(.43,.2));d=ImageDraw.Draw(im)
   rect(d,(38,137,683,231),ink,lime,2,r=9);txt(d,360,146,'8 REPOS.',52,cream,F,'mt')
   txt(d,360,202,'YOUR NEXT CLIENT.',24,lime,SB,'mt')
  else:
   im=bgdark.copy();d=ImageDraw.Draw(im)
   txt(d,360,153,'8 REPOS.',78,cream,F,'mt')
   txt(d,360,244,'YOUR NEXT CLIENT.',53,lime,FI,'mt')
   # actual article cover, stable hold for mobile readability
   im.alpha_composite(hero.resize((640,360),Image.Resampling.LANCZOS).convert('RGBA'),(40,332))
   d=ImageDraw.Draw(im);rect(d,(40,332,680,692),None,lime,3,r=7)
   sprite(im,2,236,990,280+5*math.sin(t*3))
   d=ImageDraw.Draw(im);rect(d,(359,744,682,910),cream,lime,2,r=12);txt(d,521,764,'BUILD WITH ME',24,green,SB,'mt')
   txt(d,521,807,'1:1 AI COACHING',20,green,M,'mt');rect(d,(383,853,658,891),lime,r=6);txt(d,521,873,'LINK IN DESCRIPTION',16,green,SB,'mm')
   if t>=39.195:
    # distinct brand sting, one clear second
    im=bgdark.copy();logo=mark.resize((370,370),Image.Resampling.LANCZOS);im.alpha_composite(logo,(175,315))
    d=ImageDraw.Draw(im);txt(d,360,754,'aicoachalex.com',42,lime,SB,'mt');txt(d,360,824,'BUILD. SHOW. WIN.',27,cream,M,'mt')
 if t<39.195:header(im,t);caption(im,t,cue)
 return im.convert('RGB')
if __name__=='__main__':
 # inspect representative frames before committing to export
 ts=[.45,2.7,5.1,8.5,12.15,15.2,17.5,19.1,20.9,22.9,24.3,26.8,29.3,32.4,36.8,40.0]
 sheet=Image.new('RGB',(800,1440),cream)
 for i,t in enumerate(ts):
  f=frame(t);f.thumbnail((200,360));sheet.paste(f,((i%4)*200,(i//4)*360))
 sheet.save(p/'qa.png')
 if os.getenv('PREVIEW_ONLY'):exit()
 proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',str(p/'anime-silent.mp4')],stdin=subprocess.PIPE)
 for i in range(math.ceil(TOTAL*FPS)):
  proc.stdin.write(frame(i/FPS).tobytes())
  if i%120==0:print('frame',i,flush=True)
 proc.stdin.close();assert proc.wait()==0
