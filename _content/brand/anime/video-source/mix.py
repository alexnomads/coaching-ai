import numpy as np,wave,json
from pathlib import Path
p=Path(__file__).parent
with wave.open(str(p/'voice.wav'),'rb') as f:
 sr=f.getframerate();speech=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype(float)/32768
rng=np.random.default_rng(2027);out=np.zeros_like(speech)
def effect(sec,dur,type,vol):
 n=int(sr*dur);t=np.arange(n)/sr; w=rng.normal(0,1,n);env=np.sin(np.pi*t/dur)**1.4
 if type=='whoosh':
  # paper-like high frequency rush with gentle low end, not a musical cue
  w=np.concatenate(([0],np.diff(w))); sig=w*env*.45
 elif type=='thud':
  sig=(np.sin(2*np.pi*(75*t-30*t*t))+0.27*w)*np.exp(-22*t)
 elif type=='click':
  sig=(w*.23+np.sin(2*np.pi*(600*t+300*t*t))*.55)*np.exp(-45*t)
 elif type=='pop':
  sig=np.sin(2*np.pi*(360*t+1400*t*t))*np.exp(-12*t)*.65
 else:
  sig=w*np.exp(-30*t)*.48
 a=int(sec*sr);b=min(len(out),a+n)
 if b>a:out[a:b]+=sig[:b-a]*vol
for s,d,k,v in [(0.01,.26,'whoosh',.08),(1.2,.2,'thud',.12),(2.6,.24,'paper',.14),(2.91,.2,'paper',.10),(4.38,.22,'thud',.15),(6.08,.27,'whoosh',.09),(6.39,.24,'thud',.12),(6.9,.13,'pop',.11),(7.2,.13,'pop',.11),(7.5,.13,'pop',.11),(7.8,.13,'pop',.11),(13.07,.2,'whoosh',.06),(15.65,.12,'click',.13),(16.66,.15,'click',.08),(17.65,.12,'click',.12),(18.1,.14,'whoosh',.07),(19.52,.12,'click',.12),(20.02,.16,'pop',.14),(21.61,.16,'pop',.14),(23.51,.16,'pop',.14),(24.92,.17,'whoosh',.08),(25.2,.1,'click',.09),(25.55,.1,'click',.09),(25.85,.1,'click',.09),(28.0,.2,'paper',.1),(29.7,.15,'click',.12),(30.0,.2,'pop',.11),(31.12,.28,'whoosh',.07),(39.2,.2,'pop',.1)]:
 if k!='whoosh': effect(s,d,k,v)  # no whoosh sounds: Alessandro's standing rule
mix=.78*speech+out
mix=np.tanh(1.15*mix)*.94
stereo=np.column_stack([mix,mix])
with wave.open(str(p/'mix.wav'),'wb') as f:
 f.setparams((2,2,sr,0,'NONE','not compressed'));f.writeframes((stereo*32767).astype('<i2').tobytes())
