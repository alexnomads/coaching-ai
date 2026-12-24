import os,sys,wave, json, numpy as np
from kokoro_onnx import Kokoro
from pathlib import Path
p=Path(__file__).parent
k=Kokoro(str(p/'kokoro.onnx'),str(p/'voices.bin'))
lines=[
("Hey, marketers!","Hey, marketers!",0),
("Still trying to win clients with a 47-slide PowerPoint?","Still trying to win clients with a forty-seven slide PowerPoint?",0),
("Wake up! It's 2027!","Wake up! It's twenty twenty-seven!",0),
("Your competitors are using GitHub and AI to build actual tools for their prospects.","Your competitors are using GitHub and A I to build actual tools for their prospects.",1),
("And guess what? You don't need to be a developer.","And guess what? You don't need to be a developer.",1),
("Pitching a construction company? Build them a renovation calculator.","Pitching a construction company? Build them a renovation calculator.",2),
("A gym? A membership quiz.","A gym? A membership quiz.",3),
("A restaurant? An interactive menu.","A restaurant? An interactive menu.",4),
("Marketing Skills for campaigns,","Marketing Skills for campaigns,",5),
("OpenSEO for search research,","Open S E O for search research,",6),
("n8n for automation.","N eight N for automation.",7),
("Find a repo, check it with AI, and build your first demo!","Find a repo, check it with A I, and build your first demo!",8),
("Marketers who build will outpitch marketers who only talk.","Marketers who build will outpitch marketers who only talk.",9),
("I'm AI Coach Alex. I've picked eight GitHub repositories to get you started.","I'm A I Coach Alex. I've picked eight GitHub repositories to get you started.",10),
("Want to build something your next client can't ignore? Let's do it together.","Want to build something your next client can't ignore? Let's do it together.",10)]
voice="am_puck"
sr=24000; full=[]; timings=[]; pos=0
for i,(caption,words,scene) in enumerate(lines):
    sam,rate=k.create(words,voice=voice,speed=1.10,lang="en-us")
    idx=np.where(abs(sam)>.008)[0]
    if len(idx): sam=sam[max(0,idx[0]-400):min(len(sam),idx[-1]+1300)]
    gap=.11 if i not in (2,4,7,10,11,12) else .19
    sam=np.concatenate([sam,np.zeros(int(sr*gap))])
    dur=len(sam)/sr
    timings.append(dict(start=pos,end=pos+dur,caption=caption,scene=scene));pos+=dur
    full.append(sam);print(i,round(dur,2),flush=True)
full.append(np.zeros(int(sr*1.6)))
all_sam=np.concatenate(full)
with wave.open(str(p/'voice.wav'),'wb') as w:
    w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes((np.clip(all_sam,-1,1)*32767).astype('<i2').tobytes())
(p/'timings.json').write_text(json.dumps(timings))
print('duration',len(all_sam)/sr)
