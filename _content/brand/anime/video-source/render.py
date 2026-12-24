import os, math, json, random, subprocess, wave, numpy as np
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path(__file__).parent
W,H=720,1280; FPS=24
cream='#f8f6f1'; ink='#0d0c0a'; lime='#9fe870'; green='#163300'; gray='#7a7670'; yellow='#fbd75a'; white='#ffffff'; muted='#d0cdc3'
F=str(p/'fonts/fraunces/Fraunces_700Bold.ttf'); FI=str(p/'fonts/fraunces/Fraunces_700Bold_Italic.ttf'); S=str(p/'fonts/ibm-plex-sans/IBMPlexSans_400Regular.ttf'); SB=str(p/'fonts/ibm-plex-sans/IBMPlexSans_700Bold.ttf'); M=str(p/'fonts/dejavu/DejaVuSansMono.ttf')
fonts={}
def font(n,typ=S):
 key=(n,typ)
 if key not in fonts:fonts[key]=ImageFont.truetype(typ,n)
 return fonts[key]
def txt(d,x,y,s,n=40,fill=ink,typ=S,anchor=None):d.text((int(x),int(y)),s,fill=fill,font=font(n,typ),anchor=anchor)
def rect(d,xy,fill,outline=None,w=1,r=0):
 xy=tuple(map(int,xy))
 if r:d.rounded_rectangle(xy,radius=r,fill=fill,outline=outline,width=w)
 else:d.rectangle(xy,fill=fill,outline=outline,width=w)
def line(d,xy,fill,width=3):d.line([(int(x),int(y)) for x,y in xy],fill=fill,width=width)
def wrap(s,width,n,typ=SB):
 out=[];cur=''
 for v in s.split():
  a=(cur+' '+v).strip()
  if font(n,typ).getlength(a)>width and cur:out.append(cur);cur=v
  else:cur=a
 if cur:out.append(cur)
 return out
def fit(d,s,x,y,width,n=44,fill=ink,typ=F,center=False):
 for i,st in enumerate(wrap(s,width,n,typ)):
  txt(d,x,y+i*(n+4),st,n,fill,typ,'mt' if center else 'lt')
def ease(v):v=max(0,min(1,v));return 1-(1-v)**3
def spring(v):v=max(0,min(1,v));return 1-(1-v)**2*math.cos(v*math.pi*2.7)
def shadow(d,x,y,w):d.ellipse((int(x-w/2),int(y-12),int(x+w/2),int(y+12)),fill='#c9c7bc')
# Original-brand pixel avatar: brown hair, expressive eyes, black tee, blue trousers.
def person(im,x,y,scale,t,kind='alex',pose='idle',face=1,talk=False):
 s=Image.new('RGBA',(36,46));d=ImageDraw.Draw(s)
 skin,hair,shirt,trousers,shade=('#df9b6a','#493126','#171814','#31556c','#bc7448') if kind=='alex' else (('#e4ad85','#3b281a','#507455','#283641','#bc7c55') if kind=='owner' else ('#9a6548','#282323','#e4dfc9','#364762','#744933'))
 edge='#0d0c0a'; step=int(round(3*math.sin(t*12))) if pose=='run' else 0
 # articulated limbs, torso and shoes
 for dx,off in [(11,step),(20,-step)]:
  rect(d,(dx,32,dx+6,42+off),edge);rect(d,(dx+1,33,dx+5,40+off),trousers);rect(d,(dx-1,41+off,dx+7,44+off),cream,edge)
 rect(d,(9,20,27,34),edge);rect(d,(11,21,25,32),shirt);rect(d,(12,22,14,24),'#343b32' if kind=='alex' else '#84907d')
 if pose=='point':
  rect(d,(26,21,31,24),edge);rect(d,(29,17,34,22),skin,edge);rect(d,(32,14,34,17),skin)
  rect(d,(4,22,10,31),skin,edge)
 elif pose=='celebrate':
  rect(d,(3,15,10,24),skin,edge);rect(d,(26,14,33,24),skin,edge);rect(d,(3,13,7,17),skin);rect(d,(30,11,34,15),skin)
 elif pose=='run':
  rect(d,(5,21+(step//2),10,30+(step//2)),skin,edge);rect(d,(26,20-(step//2),31,28-(step//2)),skin,edge)
 else:
  rect(d,(5,22,10,31),skin,edge);rect(d,(26,22,31,31),skin,edge)
 # head silhouette
 rect(d,(8,6,27,20),edge);rect(d,(9,7,26,19),skin);rect(d,(6,10,9,15),skin,edge);rect(d,(26,10,29,15),skin,edge)
 rect(d,(9,3,26,7),hair);rect(d,(11,2,23,4),hair);rect(d,(8,6,12,11),hair);rect(d,(23,5,27,11),hair);rect(d,(12,5,23,6),'#76503a' if kind=='alex' else hair)
 if (t%3.7)<.12 and t>.15:
  rect(d,(13,11,15,11),edge);rect(d,(21,11,23,11),edge)
 else:
  rect(d,(13,10,15,13),edge);rect(d,(21,10,23,13),edge);rect(d,(13,10,13,10),cream);rect(d,(21,10,21,10),cream)
 rect(d,(17,14,19,15),shade)
 if talk and (int(t*11)%4!=0):
  rect(d,(13,16,23,19),'#6b2823');rect(d,(14,16,22,17),cream)
 else:rect(d,(13,16,23,17),cream)
 if face<0:s=s.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 s=s.resize((int(36*scale),int(46*scale)),Image.Resampling.NEAREST); im.paste(s,(int(x-s.width/2),int(y-s.height)),s)
def corny(im,x,y,scale,t,run=False,flip=False):
 s=Image.new('RGBA',(42,34));d=ImageDraw.Draw(s);edge='#18180c';j=int(2*math.sin(t*14)) if run else 0
 # unicorn with star-yellow hide, green mane and cream horn
 for xx,off in [(9,j),(15,-j),(26,-j),(32,j)]:
  rect(d,(xx,23,xx+4,30+off),edge);rect(d,(xx+1,24,xx+3,28+off),yellow);rect(d,(xx,29+off,xx+4,31+off),edge)
 rect(d,(7,14,34,26),edge);rect(d,(8,15,33,24),yellow);rect(d,(7,17,9,24),'#e7ab3d');rect(d,(4,12,7,20),green);rect(d,(1,10,5,15),lime)
 rect(d,(25,6,36,19),edge);rect(d,(26,7,35,18),yellow);rect(d,(34,13,40,18),edge);rect(d,(35,14,39,17),'#ffe9ac');rect(d,(29,4,32,8),yellow,edge)
 rect(d,(26,5,28,12),green);rect(d,(24,9,27,16),lime);rect(d,(34,2,36,7),cream,edge);rect(d,(35,0,36,2),cream)
 rect(d,(32,10,34,12),ink);rect(d,(32,10,32,10),white);rect(d,(38,15,39,15),ink)
 if flip:s=s.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 s=s.resize((int(42*scale),int(34*scale)),Image.Resampling.NEAREST);im.paste(s,(int(x-s.width/2),int(y-s.height)),s)
def rays(d,cx,cy,t,color=lime):
 for j in range(12):
  a=j*math.tau/12+t*.3; r=125+16*math.sin(t*9+j)
  line(d,[(cx+math.cos(a)*r,cy+math.sin(a)*r),(cx+math.cos(a)*(r+32),cy+math.sin(a)*(r+32))],color,5)
def header(d,scene,t,dark):
 color=lime if dark else green
 rect(d,(45,62,222,100),lime if dark else green,r=6)
 txt(d,56,81,"AI COACH ALEX",17,ink if dark else cream,M,'lm')
 txt(d,665,80,"GITHUB FOR MARKETERS",17,color,M,'rm')
 # progress
 rect(d,(45,112,675,118),'#30382d' if dark else '#dedbd0',r=3)
 rect(d,(45,112,45+630*t/TOTAL,118),lime if dark else green,r=3)
def paper(d,x,y,a=1,heading='PITCH DECK'):
 rect(d,(x,y,x+170*a,y+116*a),white,ink,3,r=3)
 txt(d,x+12*a,y+13*a,heading,max(10,int(14*a)),green,SB)
 for k in range(3):rect(d,(x+12*a,y+(41+k*11)*a,x+(134-k*18)*a,y+(44+k*11)*a),'#aaa99d')
 rect(d,(x+12*a,y+85*a,x+65*a,y+102*a),lime)
def phone(d,x,y,w,h,title,sub,items,cta,u):
 rect(d,(x+9,y+10,x+w+9,y+h+10),'#c4c1b4',r=23)
 rect(d,(x,y,x+w,y+h),ink,r=26)
 rect(d,(x+9,y+10,x+w-9,y+h-10),cream,r=20)
 rect(d,(x+w*.37,y+15,x+w*.63,y+22),ink,r=3)
 txt(d,x+22,y+35,"CLIENT DEMO",14,green,M)
 fit(d,title,x+22,y+65,w-44,32,ink,F)
 txt(d,x+22,y+145,sub,16,gray,S)
 for i,(k,v) in enumerate(items):
  yp=y+185+i*48
  rect(d,(x+20,yp,x+w-20,yp+39),lime if .15+i*.13<u<.35+i*.13 else white,'#d7d4ca',1,r=5)
  txt(d,x+30,yp+20,k,16,ink,S,'lm')
  txt(d,x+w-28,yp+20,v,17,green,SB,'rm')
 if u>.38:
  p=ease((u-.38)/.3); yy=y+h-122
  rect(d,(x+20,yy,x+w-20,yy+40),lime,r=6)
  txt(d,x+w/2,yy+20,cta,18,ink,SB,'mm')
  if u>.72:
   d.ellipse((x+w-48,yy+20,x+w-21,yy+47),fill=yellow,outline=ink,width=2)
 txt(d,x+w/2,y+h-36,"PROTOTYPE · SAMPLE DATA",12,gray,M,'mm')
def repocard(d,slug,name,desc,accent,u):
 y=int(305+95*(1-ease(u*2)))
 rect(d,(44+8,y+12,664+8,y+290+12),'#263a1c',r=20)
 rect(d,(44,y,664,y+290),cream,green,3,r=20)
 rect(d,(44,y,664,y+53),ink,r=15)
 txt(d,66,y+27,"●  GITHUB  /  PUBLIC REPOSITORY",17,lime,M,'lm')
 txt(d,66,y+75,slug,23,green,M)
 txt(d,66,y+119,name,45,ink,F)
 fit(d,desc,67,y+185,554,26,ink,S)
 rect(d,(65,y+245,260,y+275),lime,r=4)
 txt(d,77,y+260,"READ THE README",13,green,M,'lm')
 # floating icon
 xx=550; yy=y+225;d.ellipse((xx,yy,xx+74,yy+74),fill=accent,outline=green,width=3)
 txt(d,xx+37,yy+37,"✓",38,ink,SB,'mm')
def caption(d,l,active,dark):
 #  captions above app chrome, readable at a glance
 n=31
 ls=wrap(l,596,n,SB)
 h=18+len(ls)*39; top=1060-h
 rect(d,(43,top,677,1068),ink if not dark else '#050805',r=12)
 for j,st in enumerate(ls):txt(d,360,top+13+j*39,st,n,cream,SB,'mt')
 # small audio pulse
 for j in range(5):
  hh=5+int(abs(math.sin(active*12+j))*16)
  rect(d,(56+j*7,top-23-hh/2,60+j*7,top-23+hh/2),lime if dark else green,r=2)
timings=json.loads((p/'timings.json').read_text())
TOTAL=timings[-1]['end']+1.6
scene_bounds={}
for a in timings:
 sc=a['scene'];scene_bounds.setdefault(sc,[a['start'],a['end']]);scene_bounds[sc][1]=a['end']
scene_bounds[10][1]=TOTAL
def frame(t):
 cue=next((x for x in timings if x['start']<=t<x['end']),timings[-1])
 sc=cue['scene']; st,en=scene_bounds[sc];u=max(0,min(1,(t-st)/(en-st))); tt=t-st
 dark=sc in (1,5,6,7,8,10)
 im=Image.new('RGB',(W,H),ink if dark else cream);d=ImageDraw.Draw(im)
 # sparse pixel map grid
 for row in range(14):
  for col in range(10):
   x=19+col*72;y=154+row*75
   if (row+col+sc)%3==0:
    c='#1a2513' if dark else '#ece9e0'
    rect(d,(x,y,x+23,y+23),c,r=4)
 header(d,sc,t,dark)
 if sc==0:
  fit(d,"STILL SELLING",45,152,620,64,ink,F)
  fit(d,"SLIDE DECKS?",45,220,620,64,green,FI)
  # agency meeting scene
  rect(d,(55,350,665,760),'#e8e4d7',green,2,r=14)
  rect(d,(83,373,378,564),white,ink,3,r=8)
  txt(d,105,391,"Q4 STRATEGY",27,green,SB)
  for j in range(5):
   rect(d,(105,447+j*15,315-(j%2)*37,453+j*15),'#c0c2b9')
  txt(d,106,541,"47 SLIDES  /  0 DEMOS",14,gray,M)
  person(im,515,730,4.0,tt,'owner',talk=False);person(im,392,720,3.8,tt,'staff')
  d=ImageDraw.Draw(im);rect(d,(99,698,623,750),'#725342',ink,3,r=13);rect(d,(119,750,142,843),'#725342');rect(d,(583,750,606,843),'#725342')
  for j in range(3):paper(d,120+j*43,645-j*6,.75,'STRATEGY')
  # Alex charges across foreground, mascot scatters paper
  px=-140+390*ease(tt/1.1); py=918-65*math.sin(min(1,tt/1.1)*math.pi)
  shadow(d,px,914,160);person(im,px,py-5*math.sin(tt*10),5.5,tt,pose='run' if tt<1.3 else 'celebrate' if 4.1<tt<5.4 else 'point',talk=True)
  cxx=int(900-350*ease((tt-1.6)/1.2)); cy=int(910-45*abs(math.sin(tt*5)))
  corny(im,cxx,cy,4.2,tt,run=True,flip=True)
  if tt>2.6:
   for j in range(7):
    phase=min(1,(tt-2.6)/.7);x=435+j*19+(j-3)*45*phase;y=675-155*math.sin(phase*math.pi/2)-j*12
    rect(d,(x,y,x+34,y+19),white,ink,1)
  if tt>4:
   jolt=spring((tt-4)/.55); yy=305+30*(1-jolt)
   rect(d,(73,yy,647,yy+60),lime,ink,3,r=9);txt(d,360,yy+30,"WAKE UP. IT'S 2027!",35,ink,SB,'mm')
   if tt<5.2:rays(d,360,640,tt,green)
 elif sc==1:
  fit(d,"GITHUB IS YOUR",360,151,650,55,cream,F,True)
  fit(d,"TREASURE CHEST.",360,217,650,54,lime,FI,True)
  # treasure chest and light beams
  cx,cy=360,620;op=ease(tt/.8)
  for j in range(9):
   a=-math.pi+.22+j*.33
   d.polygon([(cx-34,cy),(cx+math.cos(a)*310,cy+math.sin(a)*310),(cx+math.cos(a+.12)*305,cy+math.sin(a+.12)*305)],fill='#243b13')
  rect(d,(190,596,530,767),'#725334',cream,3,r=14);rect(d,(190,596,530,622),yellow)
  rect(d,(210,638,510,752),'#8e6537',r=10);rect(d,(257,626,280,766),yellow);rect(d,(440,626,463,766),yellow)
  yy=596-130*op;rect(d,(190,yy,530,yy+70),'#98723b',cream,3,r=14);rect(d,(190,yy+47,530,yy+69),yellow)
  rect(d,(324,610,396,684),yellow,ink,4,r=7);txt(d,360,650,"GH",26,green,SB,'mm')
  for j,name in enumerate(["CLAUDE","CHATGPT","MUSE","GROK"]):
   bx=[95,415,130,403][j]; by=[333,333,425,425][j]
   k=ease((tt-.35-j*.18)/.7);bx=360+(bx-360)*k;by=612+(by-612)*k+5*math.sin(tt*4+j)
   rect(d,(bx-5,by,bx+186,by+59),cream,lime,3,r=8);txt(d,bx+90,by+30,name,22,green,SB,'mm')
  person(im,114,957,5.5,tt,pose='point',talk=True);corny(im,575,955,4.4,tt,run=True)
  txt(d,360,837,"NO CODING BACKGROUND?",24,cream,SB,'mm')
  txt(d,360,873,"START WITH AI.",27,lime,SB,'mm')
 elif sc in (2,3,4):
  title,subtitle,data,cta,scene_name=[
   ("Renovation estimate","Barcelona construction",[("Size","85 m²"),("Finish","Mid-range"),("Budget","€38k–€46k")],"Request a quote","CONSTRUCTION"),
   ("Find your membership","Fitness studio",[("Goal","Get stronger"),("Visits","3 per week"),("Match","Flex plan")],"Book a trial","GYM"),
   ("Build your event menu","Local restaurant",[("Guests","24"),("Menu","Seasonal"),("Estimate","€45/person")],"Request a table","RESTAURANT")
  ][sc-2]
  txt(d,46,153,scene_name,18,green,M)
  fit(d,["A calculator, not a deck.","A quiz, not a deck.","A menu, not a deck."][sc-2],46,194,640,56,ink,F)
  # client environment icons at left
  if sc==2:
   rect(d,(50,410,222,670),'#dddfcc',green,3,r=6)
   d.polygon([(28,421),(137,314),(244,421)],fill=green)
   for y0 in (452,515):
    for x0 in (68,139):rect(d,(x0,y0,x0+54,y0+43),lime,green,2)
   rect(d,(112,582,167,670),ink);rect(d,(30,670,240,681),green)
  elif sc==3:
   rect(d,(42,420,239,644),'#e1e4d8',green,3,r=10);txt(d,140,455,"TRAIN",25,green,SB,'mm')
   for j in range(2):rect(d,(66+j*106,506,105+j*106,584),green,r=6)
   rect(d,(96,527,185,550),green,r=5)
  else:
   rect(d,(45,408,241,645),'#e0e0cb',green,3,r=7);rect(d,(45,408,241,449),green)
   for j in range(5):rect(d,(48+j*39,410,83+j*39,448),lime if j%2==0 else cream)
   txt(d,143,484,"MENU",23,green,SB,'mm');d.ellipse((94,526,192,624),fill=white,outline=green,width=3);d.ellipse((118,550,167,599),fill=yellow)
  phone(d,277+40*(1-ease(tt/.35)),342,374,480,title,subtitle,data,cta,u)
  ownerx=169-100*(1-ease(tt/.4));person(im,ownerx,887-6*math.sin(tt*8),4.9,tt,'owner',pose='run' if tt<.4 else 'point',talk=False)
  person(im,493+30*math.sin(tt*3),964-22*abs(math.sin(tt*5)),3.7,tt,pose='celebrate' if u>.7 else 'point',talk=True,face=-1)
  corny(im,81+65*ease(u),962,2.7,tt,True)
  if u>.72:
   rect(d,(40,284,250,316),lime,r=4);txt(d,145,300,"CLIENT CAN TRY IT",14,green,M,'mm')
 elif sc in (5,6,7):
  slug,name,desc,acc=[
   ("coreyhaines31/marketingskills","Marketing Skills","Campaigns, copywriting and conversion optimization.",lime),
   ("every-app/open-seo","OpenSEO","Keyword and search visibility research.",yellow),
   ("n8n-io/n8n","n8n","Connect apps and automate repetitive work.",lime)
  ][sc-5]
  txt(d,46,155,"GITHUB  /  POWER-UP %02d"%(sc-4),19,lime,M)
  fit(d,["Better campaigns.","Smarter research.","Less busywork."][sc-5],46,197,640,62,cream,F)
  repocard(d,slug,name,desc,acc,u)
  person(im,137+220*ease(u*.85),949,5.6,tt,pose='run' if u<.7 else 'celebrate',talk=True)
  corny(im,586,933,4.1,tt,True,True)
  # pixel collectible burst
  for j in range(8):
   xx=350+math.cos(j*math.pi/4)*100*ease(u);yy=701+math.sin(j*math.pi/4)*80*ease(u)
   rect(d,(xx,yy,xx+10,yy+10),lime if j%2 else yellow)
 elif sc==8:
  fit(d,"THE 3-STEP PLAY",360,155,650,56,cream,F,True)
  for j,(k,v,detail) in enumerate([("01","FIND","A repo for a real client problem"),("02","CHECK","Licence · access · running cost"),("03","BUILD","A small demo with sample data")]):
   show=ease((tt-j*.30)/.45); y=285+j*156
   x=58+225*(1-show)
   rect(d,(x,y,x+604,y+126),cream,lime,3,r=10)
   rect(d,(x+15,y+15,x+103,y+109),lime,r=6);txt(d,x+59,y+62,k,38,green,M,'mm')
   txt(d,x+121,y+21,v,37,green,SB);txt(d,x+122,y+77,detail,22,ink,S)
  person(im,156,983,4.4,tt,pose='point',talk=True);corny(im,560,963,4,tt,True)
 elif sc==9:
  fit(d,"BUILDERS WIN.",360,151,660,67,green,F,True)
  txt(d,360,236,"SHOW THEM SOMETHING THEY CAN CLICK.",19,ink,M,'mt')
  # client selects phone rather than pitch
  rect(d,(55,340,665,795),'#e3e1d4',green,2,r=16)
  person(im,360+35*ease(u),754-8*math.sin(tt*7),6.1,tt,'owner',pose='point',face=1)
  person(im,151,757,4.2,tt,'staff')
  phone(d,453,385,175,270,"Quote tool","Demo",[("Area","85m²")],"Try it",.8) if False else None
  rect(d,(445,438,630,686),ink,r=21);rect(d,(454,448,621,674),cream,r=14)
  txt(d,537,475,"QUOTE TOOL",16,green,SB,'mm');txt(d,537,529,"85 m²",24,ink,F,'mm');txt(d,537,568,"€38k–46k",20,green,SB,'mm')
  rect(d,(471,606,604,644),lime,r=6);txt(d,537,625,"TRY IT",17,green,SB,'mm')
  # deck slides off screen as client taps
  paper(d,130-190*ease(tt/.8),569,1.22)
  person(im,174,965,5.4,tt,pose='celebrate',talk=True)
  corny(im,535,965,4.8,tt,True,True)
  if u>.5:txt(d,359,822,"THE CLIENT: “YES, PLEASE!”",26,green,SB,'mm')
 else:
  fit(d,"8 REPOS.",360,152,650,85,cream,F,True)
  fit(d,"YOUR NEXT CLIENT.",360,249,650,60,lime,FI,True)
  # terminal-inspired article panel
  rect(d,(48,365,672,642),cream,lime,3,r=13)
  rect(d,(48,365,672,417),green,r=10)
  txt(d,69,391,"AICOACHALEX.COM  /  BLOG",20,lime,M,'lm')
  txt(d,70,444,"GitHub for marketers",35,ink,F)
  txt(d,70,504,"8 repositories · 10 client ideas",24,green,SB)
  txt(d,70,542,"A practical guide to your first demo.",23,ink,S)
  rect(d,(70,585,648,625),lime,r=8);txt(d,359,606,"READ THE GUIDE  ·  LINK IN DESCRIPTION",18,green,SB,'mm')
  person(im,204+10*math.sin(tt*3),931-14*abs(math.sin(tt*3.5)),6.0,tt,pose='celebrate' if u>.55 else 'point',talk=True)
  corny(im,525,930,4.8,tt,True,True)
  if t>=timings[-1]['end']:
   rect(d,(69,942,651,1008),lime,r=10)
   txt(d,360,975,"BOOK A 1:1 • BUILD WITH ME",25,green,SB,'mm')
 if t<timings[-1]['end']:
  caption(d,cue['caption'],t,dark)
 else:
  rect(d,(55,1021,665,1073),green,lime,2,r=10);txt(d,360,1047,"aicoachalex.com",29,lime,SB,'mm')
 return im
if __name__=='__main__':
 # snapshots across all scenes for visual validation
 from PIL import ImageOps
 sheet=Image.new('RGB',(720,1280),'white')
 for i,(sc,(st,en)) in enumerate(scene_bounds.items()):
  f=frame((st+en)/2);f.thumbnail((180,320));sheet.paste(f,((i%4)*180,(i//4)*320))
 sheet.save(p/'contact.png')
 # test only if requested
 if os.environ.get('PREVIEW_ONLY'):exit()
 proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',str(p/'silent.mp4')],stdin=subprocess.PIPE)
 for i in range(math.ceil(TOTAL*FPS)):
  proc.stdin.write(frame(i/FPS).tobytes())
  if i%120==0:print('frame',i,flush=True)
 proc.stdin.close();assert proc.wait()==0
